#!/usr/bin/env python3
"""Assemble an evidence-bound individual-game handoff from its private checkpoint.

This local formatter reads observations; it never authenticates them, invents
scientific prose, edits a repository, publishes metadata or deletes a chat.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, urlsplit

_SPEC = importlib.util.spec_from_file_location(
    "game_delivery_completion", Path(__file__).with_name("check_completion.py"))
CHECKER = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(CHECKER)
TOPIC = re.compile(r"[a-z0-9][a-z0-9-]{0,49}\Z")
STAGES = ("integrated", "release", "cleanup")
OBJECTIVE_OUTCOMES = {
    "met": "Met",
    "partially_met": "Partially met",
    "not_established": "Not established",
    "not_met": "Not met",
}


def _text(value, label, errors):
    if (not isinstance(value, str) or not value.strip()
            or any(ord(c) < 32 and c not in "\n\r\t" for c in value)):
        errors.append(f"{label}: supply nonempty authored text without control characters")
        return ""
    return value.strip()


def _tasks(delivery, evidence, completion, errors):
    """Use actual stored work, preserving a recorded blocker's exact action."""
    values = delivery.get("pending_tasks", [])
    if not isinstance(values, list):
        errors.append("delivery.pending_tasks: supply a list of actual unfinished tasks")
        values = []
    tasks = []
    for i, value in enumerate(values):
        label = f"delivery.pending_tasks[{i}]"
        if not isinstance(value, dict):
            errors.append(label + ": required task object")
            continue
        if value.get("stage") not in STAGES:
            errors.append(label + ".stage: use integrated, release or cleanup")
        for key in ("reason", "owner", "next_action"):
            _text(value.get(key), label + "." + key, errors)
        tasks.append({key: value.get(key) for key in ("stage", "reason", "owner", "next_action")})
    blocker = evidence.get("blocker")
    if isinstance(blocker, dict) and blocker.get("stage") in STAGES:
        exact = {key: blocker.get(key) for key in ("stage", "reason", "owner", "next_action")}
        for key in ("reason", "owner", "next_action"):
            _text(exact[key], "completion_evidence.blocker." + key, errors)
        conflicting = [t for t in tasks if t["stage"] == exact["stage"] and t != exact]
        if conflicting and exact not in tasks:
            errors.append("delivery.pending_tasks: retain the exact unresolved blocker and its permitted next action")
        if exact not in tasks:
            tasks.insert(0, exact)
    missing = next((s for s in STAGES if not completion["stages"][s]["ok"]), None)
    if missing is not None and not any(t["stage"] == missing for t in tasks):
        errors.append(f"delivery.pending_tasks: record the concrete unfinished {missing} action, reason and responsible owner")
    for task in tasks:
        stage = task["stage"]
        if stage in STAGES and completion["stages"][stage]["ok"]:
            errors.append(f"delivery.pending_tasks: reconcile completed {stage} evidence with its stale unfinished task before delivery")
    return tasks


def _unfinished(tasks):
    return "\n".join(
        f"- {task['reason']} Owner: {task['owner']}. Next action: {task['next_action']}"
        for task in tasks)


def _source_commits(evidence, completion, main):
    """Reuse only the checker's validated same-tree integration path."""
    allowed = {main.get("commit")}
    if not completion["science_integrated"]:
        return allowed
    revision = evidence["revision"]
    integration = evidence["integration"]
    pr = integration["pull_request"]
    edges = [(edge["from_commit"], edge["to_commit"])
             for edge in integration.get("unchanged_descendants", [])]
    allowed.update(CHECKER.Evidence.path_nodes(revision["commit"], pr["head_sha"], edges))
    allowed.update(CHECKER.Evidence.path_nodes(pr["merge_commit_sha"], main["commit"], edges))
    return allowed


def _current_status(root, evidence, completion):
    """Derive one view from current evidence, without promoting old prose flags.

    Recorded tasks are not permission or dependency evidence. A blocker keeps
    its exact action and does not turn other tasks into a global pause.
    """
    game = evidence.get("game")
    game = game if isinstance(game, dict) else {}
    integration = evidence.get("integration")
    integration = integration if isinstance(integration, dict) else {}
    main = integration.get("main")
    main = main if isinstance(main, dict) else {}
    delivery = root.get("delivery")
    delivery = delivery if isinstance(delivery, dict) else {}
    errors = []
    for outer, inner in (("repository", "repository"), ("game_id", "id")):
        if outer in delivery and delivery[outer] != game.get(inner):
            errors.append(f"delivery.{outer}: stored task identity disagrees with the current game")
    if "source_tree" in delivery and delivery["source_tree"] != main.get("tree"):
        errors.append("delivery.source_tree: stored tasks need reconciliation with the inspected source tree")
    if ("source_commit" in delivery
            and (not isinstance(delivery["source_commit"], str)
                 or delivery["source_commit"] not in _source_commits(evidence, completion, main))):
        errors.append("delivery.source_commit: stored tasks need reconciliation with the inspected source revision")
    tasks = _tasks(delivery, evidence, completion, errors)
    missing = next((s for s in STAGES if not completion["stages"][s]["ok"]), None)
    status = {None: "complete", "cleanup": "preservation_pending",
              "release": "release_incomplete", "integrated": "integration_incomplete"}[missing]
    next_task = next((task for task in tasks if task["stage"] == missing
                      and all(isinstance(task.get(k), str) and task[k].strip()
                              for k in ("reason", "owner", "next_action"))), None)
    if errors:
        next_task = None
    blocker = evidence.get("blocker")
    return {
        "workflow_status": status,
        "repository": game.get("repository"), "game_id": game.get("id"),
        "inspected_source": {key: main.get(key) for key in ("commit", "tree", "record", "observed_at")},
        "science_integrated": completion["science_integrated"],
        "repository_ready": completion["release_ready"],
        "chat_cleanup_ready": completion["chat_cleanup_ready"],
        "preservation_exit_ready": completion["preservation_ready"],
        "next_stage": missing, "next_action": next_task,
        "remaining_tasks": tasks,
        "blocker": ({key: blocker.get(key) for key in ("stage", "reason", "owner", "next_action")}
                    if isinstance(blocker, dict) else None),
        "reconciliation_errors": errors,
        "evidence_errors": {stage: completion["stages"][stage]["errors"] for stage in STAGES},
        "scope": completion["scope"],
    }


def status_summary(checkpoint, *, now=None, max_age_hours=24, reports=None):
    """Diagnose evidence and remaining work without requiring delivery metadata.

    No evidence is edited and no operation is authorized or executed. Explicit
    stale tasks/blockers remain visible for the coordinator to reconcile.
    """
    completion = CHECKER.evaluate(checkpoint, now=now, max_age_hours=max_age_hours,
                                  reports=reports)
    root = checkpoint if isinstance(checkpoint, dict) else {}
    evidence = root.get("completion_evidence")
    evidence = evidence if isinstance(evidence, dict) else {}
    current = _current_status(root, evidence, completion)
    delivery = root.get("delivery")
    owner_about = isinstance(delivery, dict) and delivery.get("about_handoff") == "owner"
    labels = {
        "complete": ("Source and preservation checks passed. Prepare the release notice and suggested GitHub About changes."
                     if owner_about else
                     "Source and preservation checks passed. Verify GitHub About metadata before the readiness notice."),
        "preservation_pending": "Repository checks passed; preservation remains incomplete.",
        "release_incomplete": "Science is integrated; repository review remains incomplete.",
        "integration_incomplete": "Scientific integration is not yet verified.",
    }
    parts = [labels[current["workflow_status"]]]
    if current["repository"]:
        parts.append(f"Repository: {current['repository']}.")
    source = current["inspected_source"]
    if source["commit"] or source["tree"]:
        parts.append(f"Inspected source: commit {source['commit']}; tree {source['tree']}.")
    if current["remaining_tasks"]:
        parts.append("Recorded remaining work:\n\n" + _unfinished(current["remaining_tasks"]))
    if current["reconciliation_errors"]:
        parts.append("Reconcile the current task record:\n\n" + "\n".join(
            "- " + error for error in current["reconciliation_errors"]))
    return {"ok": completion["chat_cleanup_ready"] and not current["reconciliation_errors"],
            "status": current["workflow_status"], "status_only": True,
            "current_status": current, "completion": completion,
            "errors": current["reconciliation_errors"], "markdown": "\n\n".join(parts) + "\n"}


def _about_observation(delivery, main, errors, *, now, max_age_hours):
    ev = CHECKER.Evidence(now or datetime.now(timezone.utc), max_age_hours)
    about = ev.observation(delivery.get("github_about"), "delivery.github_about", errors)
    for field, expected in (("repository", delivery["repository"]), ("source_commit", main["commit"])):
        if about.get(field) != expected:
            errors.append(f"delivery.github_about.{field}: must match the current repository and source")
    return about


def _valid_homepage(homepage):
    if homepage == "":
        return True
    if isinstance(homepage, str) and homepage and not any(c.isspace() or ord(c) < 32 for c in homepage):
        try:
            link = urlsplit(homepage)
            return (link.scheme in ("http", "https") and bool(link.hostname)
                    and link.username is None and link.password is None)
        except ValueError:
            return False
    return False


def _checked_about(delivery, main, description, topics, *, now, max_age_hours):
    errors = []
    about = _about_observation(delivery, main, errors, now=now, max_age_hours=max_age_hours)
    if about.get("description") != description:
        errors.append("delivery.github_about.description: must match the intended description")
    homepage = delivery.get("homepage")
    if not _valid_homepage(homepage):
        errors.append("delivery.homepage: supply the intended HTTP(S) website or an empty string")
    if about.get("homepage") != homepage:
        errors.append("delivery.github_about.homepage: must match the intended website")
    saved_topics = about.get("topics")
    if (not isinstance(saved_topics, list) or any(not isinstance(t, str) for t in saved_topics)
            or sorted(saved_topics) != sorted(topics)):
        errors.append("delivery.github_about.topics: live topics must exactly match the intended set")
    if type(about.get("previously_released")) is not bool:
        errors.append("delivery.github_about.previously_released: supply the observed prior release state")
    CHECKER.Evidence.text(about.get("release_record"), "delivery.github_about.release_record", errors)
    return about, errors


def _release_readback(delivery, main, *, now, max_age_hours):
    """Validate the repository and exact commit of a live stable release observation."""
    errors = []
    ev = CHECKER.Evidence(now or datetime.now(timezone.utc), max_age_hours)
    path = "delivery.github_release"
    release = ev.observation(delivery.get("github_release"), path, errors)
    for key, expected in (("repository", delivery["repository"]), ("source_commit", main["commit"])):
        if release.get(key) != expected:
            errors.append(f"{path}.{key}: must match the current repository and inspected commit")

    for key in ("latest_stable", "matching_stable"):
        if key not in release:
            errors.append(f"{path}.{key}: record the observed release or null")
        elif release[key] is not None:
            item = ev.obj(release[key], f"{path}.{key}", errors)
            tag = item.get("tag")
            if (not isinstance(tag, str) or not tag
                    or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in tag)):
                errors.append(f"{path}.{key}.tag: supply the observed tag without whitespace or control characters")
            ev.sha(item.get("commit"), f"{path}.{key}.commit", errors)
            if item.get("draft") is not False or item.get("prerelease") is not False:
                errors.append(f"{path}.{key}: supply only a published stable release")
    if errors:
        return None, errors

    latest, match = release["latest_stable"], release["matching_stable"]
    if match and (not latest or match["commit"] != main["commit"]
                  or (match["tag"] == latest["tag"] and match["commit"] != latest["commit"])):
        return None, [f"{path}.matching_stable: must agree with the release observation and resolve to the inspected commit"]
    if latest and latest["commit"] == main["commit"]:
        match = latest
    return {"latest_stable": latest, "matching_stable": match}, []


def _release_notice(repository, commit, previously_released, release):
    repo_url = f"https://github.com/{repository}"
    repo_link = f"[{repository}]({repo_url})"

    def commit_link(sha):
        return f"[`{sha[:12]}`]({repo_url}/commit/{sha})"

    def release_link(item):
        label = re.sub(r"([\\\[\]`*_<>])", r"\\\1", item["tag"])
        return f"[{label}]({repo_url}/releases/tag/{quote(item['tag'], safe='')})"

    latest = release["latest_stable"]
    match = release["matching_stable"]
    if match:
        return f"{repo_link} — **Released and verified**. {release_link(match)} points to {commit_link(commit)}.\n"
    label = "Ready to release again" if latest or previously_released else "Ready to release"
    lines = [f"{repo_link} — **{label}** at {commit_link(commit)}."]
    if latest:
        lines.append(f"Latest published release {release_link(latest)} points to {commit_link(latest['commit'])}.")
    return "\n".join(lines) + "\n"


def _eligible_topic_suggestions(delivery, *, first_release):
    context = delivery.get("topic_context")
    if not isinstance(context, dict):
        return False
    record = context.get("record")
    if not isinstance(record, str) or not record.strip():
        return False
    created = context.get("created_for_game")
    if created is True:
        return first_release
    count = context.get("original_topic_count")
    return created is False and type(count) is int and count > 5


def _topic_note(topics):
    return "**Suggested topics**\n\n" + ", ".join(f"`{topic}`" for topic in topics)


def _suggested_topics(delivery, topics, *, published=False):
    about = delivery.get("github_about")
    release_record = about.get("release_record") if isinstance(about, dict) else None
    first_release = (not published and isinstance(about, dict)
                     and about.get("repository") == delivery["repository"]
                     and about.get("previously_released") is False
                     and isinstance(release_record, str) and bool(release_record.strip()))
    return _topic_note(topics) if _eligible_topic_suggestions(delivery, first_release=first_release) else ""


def _owner_about_suggestions(delivery, main, description, topics, release, *, now, max_age_hours):
    errors = []
    live = _about_observation(delivery, main, errors, now=now, max_age_hours=max_age_hours)
    if not isinstance(live.get("description"), str):
        errors.append("delivery.github_about.description: supply the observed description or an empty string")
    if not _valid_homepage(live.get("homepage")):
        errors.append("delivery.github_about.homepage: supply the observed HTTP(S) website or an empty string")
    live_topics = live.get("topics")
    if not isinstance(live_topics, list) or any(not isinstance(topic, str) for topic in live_topics):
        errors.append("delivery.github_about.topics: supply the observed topic list")
    if errors:
        live = {}

    suggestions = []
    if live.get("description") != description:
        suggestions.append(f"**Suggested description**\n\n{description}")
    homepage = delivery["homepage"]
    if homepage != live.get("homepage", ""):
        suggestions.append(f"**Suggested website**\n\n{homepage or 'Clear the website field.'}")
    release_record = live.get("release_record")
    previously_released = (live.get("previously_released") is True
                           and isinstance(release_record, str) and bool(release_record.strip()))
    first_release = release is not None and release["latest_stable"] is None and not previously_released
    if (_eligible_topic_suggestions(delivery, first_release=first_release)
            and (not live or set(live["topics"]) != set(topics))):
        suggestions.append(_topic_note(topics))
    if errors:
        suggestions.insert(0, "Live GitHub About fields were unavailable for comparison.")
    return suggestions, errors, previously_released


def prepare(checkpoint, *, now=None, max_age_hours=24, reports=None, release_readiness_only=False):
    """Return format errors, unchanged completion verdicts and permitted Markdown.

    An incomplete status can have useful Markdown while ``ok`` remains false.
    The owner handoff uses About readback to compare suggested values.
    """
    completion = CHECKER.evaluate(checkpoint, now=now, max_age_hours=max_age_hours,
                                  reports=reports)
    errors = []
    root = checkpoint if isinstance(checkpoint, dict) else {}
    evidence = root.get("completion_evidence")
    evidence = evidence if isinstance(evidence, dict) else {}
    current = _current_status(root, evidence, completion)
    game = evidence.get("game")
    game = game if isinstance(game, dict) else {}
    delivery = root.get("delivery")
    if not isinstance(delivery, dict):
        return {"ok": False, "status": "invalid", "markdown": "",
                "errors": ["delivery: add the authored, revision-bound delivery fields to the existing checkpoint"],
                "completion": completion, "current_status": current}
    if type(delivery.get("schema_version")) is not int or delivery.get("schema_version") != 1:
        errors.append("delivery.schema_version: must be 1")
    owner_about = delivery.get("about_handoff") == "owner"
    if "about_handoff" in delivery and not owner_about:
        errors.append("delivery.about_handoff: use owner for a manual GitHub About handoff")
    for outer, key in (("repository", "repository"), ("game_id", "id")):
        value = _text(delivery.get(outer), "delivery." + outer, errors)
        if value != game.get(key):
            errors.append(f"delivery.{outer}: must match completion_evidence.game.{key}")
    integration = evidence.get("integration")
    integration = integration if isinstance(integration, dict) else {}
    main = integration.get("main")
    main = main if isinstance(main, dict) else {}
    allowed_commits = _source_commits(evidence, completion, main)
    for name, field in (("source_commit", "commit"), ("source_tree", "tree")):
        matches = (delivery.get(name) in allowed_commits if field == "commit" and isinstance(delivery.get(name), str)
                   else delivery.get(name) == main.get(field))
        if (not isinstance(delivery.get(name), str)
                or not CHECKER.SHA.fullmatch(delivery[name])
                or not matches):
            errors.append(f"delivery.{name}: must match the inspected scientific main or its validated same-tree integration {field}")
    if "claim_synopsis_record" in delivery:
        _text(delivery["claim_synopsis_record"], "delivery.claim_synopsis_record", errors)
    outcome_text = None
    if "objective_outcome" in delivery:
        outcome = delivery["objective_outcome"]
        if not isinstance(outcome, dict):
            errors.append("delivery.objective_outcome: supply an authored status and explanation")
        else:
            label = OBJECTIVE_OUTCOMES.get(outcome.get("status")) if isinstance(outcome.get("status"), str) else None
            if label is None:
                errors.append("delivery.objective_outcome.status: use met, partially_met, not_established or not_met")
            explanation = _text(outcome.get("explanation"), "delivery.objective_outcome.explanation", errors)
            if label and explanation:
                outcome_text = f"**Original objective:** {label}. {explanation}"
    tasks = _tasks(delivery, evidence, completion, errors)
    release_ready = completion["release_ready"]
    if release_ready:
        result = _text(delivery.get("result"), "delivery.result", errors)
        description = _text(delivery.get("description"), "delivery.description", errors)
        if owner_about and not _valid_homepage(delivery.get("homepage")):
            errors.append("delivery.homepage: supply the intended HTTP(S) website or an empty string")
        topics = delivery.get("topics")
        if (not isinstance(topics, list) or not 1 <= len(topics) <= 5
                or any(not isinstance(t, str) or not TOPIC.fullmatch(t) for t in topics)):
            errors.append("delivery.topics: supply one to five lowercase scientific GitHub topic slugs, each at most 50 characters")
            topics = []
        if len(topics) != len(set(topics)):
            errors.append("delivery.topics: remove duplicate topics")
        limits = delivery.get("verification_limits")
        if not isinstance(limits, list):
            errors.append("delivery.verification_limits: supply a list; [] means no additional material limitation")
            limits = []
        for i, limit in enumerate(limits):
            _text(limit, f"delivery.verification_limits[{i}]", errors)
    if errors:
        return {"ok": False, "status": "invalid", "markdown": "",
                "errors": errors, "completion": completion, "current_status": current}
    repository = game["repository"]
    if not release_ready:
        status = ("Science is integrated; the normal game finish remains incomplete."
                  if completion["science_integrated"] else
                  "Scientific integration is not yet verified; the normal game finish remains incomplete.")
        anchor = ("\n\nEducational-anchor selection remains pending."
                  if not isinstance(game.get("anchor"), str) or not game["anchor"].strip() else "")
        markdown = f"{status}\n\nRepository: {repository}.{anchor}\n\nRemaining work:\n\n{_unfinished(tasks)}\n"
        return {"ok": False, "status": "incomplete", "markdown": markdown,
                "errors": [], "completion": completion, "current_status": current}
    cleanup_ready = completion["chat_cleanup_ready"]
    if owner_about:
        release, release_pending = _release_readback(delivery, main, now=now, max_age_hours=max_age_hours)
        about_parts, about_errors, previously_released = _owner_about_suggestions(
            delivery, main, description, topics, release, now=now, max_age_hours=max_age_hours)
        current["github_about_observed"] = not about_errors
        current["github_about_observation_errors"] = about_errors
        if release_readiness_only:
            if release_pending:
                current["workflow_status"] = "release_readback_pending"
                lead = "Repository source checks passed. GitHub release readback is pending."
                details = "\n".join("- " + error for error in release_pending)
                return {"ok": False, "status": "release_readback_pending",
                        "markdown": "\n\n".join([lead, details, *about_parts]) + "\n",
                        "errors": release_pending, "completion": completion, "current_status": current}
            current["github_release"] = release
            parts = [_release_notice(repository, main["commit"], previously_released, release).rstrip(), *about_parts]
            if not cleanup_ready:
                parts += ["Remaining preservation work\n\n" + _unfinished(tasks)]
            return {"ok": True, "status": "complete" if cleanup_ready else "repository_ready",
                    "markdown": "\n\n".join(parts) + "\n", "errors": [],
                    "completion": completion, "current_status": current}
    if release_readiness_only:
        about, pending = _checked_about(delivery, main, description, topics,
                                        now=now, max_age_hours=max_age_hours)
        current["github_about_verified"] = not pending
        release, release_pending = (
            _release_readback(delivery, main, now=now, max_age_hours=max_age_hours)
            if "github_release" in delivery else (None, [])
        )
        published = release is not None and release["latest_stable"] is not None
        matching = release is not None and release["matching_stable"] is not None
        suggestions = "" if release_pending or matching else _suggested_topics(
            delivery, topics, published=published)
        topic_note = f"\n{suggestions}\n" if suggestions else ""
        if pending:
            current["repository_ready"] = False
            current["chat_cleanup_ready"] = False
            current["workflow_status"] = "metadata_pending"
            return {"ok": False, "status": "metadata_pending",
                    "markdown": "Repository source checks passed. GitHub About verification is pending.\n\n"
                                + "\n".join("- " + error for error in pending) + "\n" + topic_note,
                    "errors": pending, "completion": completion, "current_status": current}
        if release_pending:
            current["repository_ready"] = False
            current["chat_cleanup_ready"] = False
            current["workflow_status"] = "release_readback_pending"
            return {"ok": False, "status": "release_readback_pending",
                    "markdown": "Repository source and About checks passed. GitHub release readback is pending.\n\n"
                                + "\n".join("- " + error for error in release_pending) + "\n",
                    "errors": release_pending, "completion": completion, "current_status": current}
        if release is not None:
            current["github_release"] = release
            markdown = _release_notice(repository, main["commit"], about["previously_released"], release) + topic_note
        else:
            label = "ready to release again" if about["previously_released"] else "ready to release"
            markdown = f"[{repository}](https://github.com/{repository}) is {label}.\n" + topic_note
        if not cleanup_ready:
            markdown += "\nRemaining preservation work\n\n" + _unfinished(tasks) + "\n"
        return {"ok": True, "status": "complete" if cleanup_ready else "repository_ready",
                "markdown": markdown, "errors": [], "completion": completion,
                "current_status": current}

    lead = ("Completed." if cleanup_ready else
            "Repository checks passed; the normal game finish remains incomplete.")
    parts = [lead, result]
    if outcome_text:
        parts.append(outcome_text)
    if owner_about:
        parts.extend(about_parts)
    else:
        parts.append(f"**Suggested description**\n\n{description}")
        suggested_topics = _suggested_topics(delivery, topics)
        if suggested_topics:
            parts.append(suggested_topics)
    if limits:
        parts.append("**Verification limits**\n\n" + "\n".join("- " + item.strip() for item in limits))
    if cleanup_ready:
        handoff = evidence["handoff"]
        receipt = handoff["remote_readback"]
        url = ("https://github.com/GoGoKo699/Camelot/tree/" + receipt["commit"] + "/"
               + quote(handoff["path"].rstrip("/"), safe="/"))
        parts.append(f"Verified Camelot handoff: [saved record]({url}).")
        parts.append("You may delete this originating chat and the associated workspace material explicitly covered by that handoff, while retaining the scientific repository.")
    else:
        parts.append("**Remaining preservation work**\n\n" + _unfinished(tasks))
    return {"ok": True, "status": "complete" if cleanup_ready else "repository_ready",
            "markdown": "\n\n".join(parts) + "\n", "errors": [], "completion": completion,
            "current_status": current}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path, help="Existing private checkpoint with completion_evidence and delivery")
    parser.add_argument("--now", help="Timezone-aware ISO timestamp for reproducible checks")
    parser.add_argument("--max-age-hours", type=float, default=24)
    parser.add_argument("--output", type=Path, help="Save the permitted Markdown response locally")
    parser.add_argument("--json", action="store_true", help="Print the verdict and Markdown as JSON")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--status-only", action="store_true",
                      help="Diagnose current evidence and saved work without requiring final delivery metadata")
    mode.add_argument("--release-readiness-only", action="store_true",
                      help="Render a short release notice using the checkpoint's About handoff mode")
    args = parser.parse_args()
    try:
        data = CHECKER.parse_json(args.checkpoint.read_text(encoding="utf-8"))
        reports = CHECKER.load_report_bytes(args.checkpoint, data)
        assemble = status_summary if args.status_only else prepare
        options = {} if args.status_only else {"release_readiness_only": args.release_readiness_only}
        result = assemble(data, now=CHECKER.timestamp(args.now) if args.now else None,
                          max_age_hours=args.max_age_hours, reports=reports, **options)
        if args.output and result["markdown"]:
            # Exclusive creation also refuses existing symlinks, checkpoints,
            # reports and unrelated files without following or overwriting them.
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(result["markdown"])
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError) as exc:
        print(json.dumps({"ok": False, "status": "invalid", "errors": [str(exc)]}))
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif result["markdown"]:
        print(result["markdown"], end="")
    else:
        for error in result["errors"]:
            print(error, file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
