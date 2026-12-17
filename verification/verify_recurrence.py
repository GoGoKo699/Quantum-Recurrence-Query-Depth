#!/usr/bin/env python3
"""Finite algebra and numerical tests for Quantum Recurrence Query Depth.

The general query theorems rely on the analytical proofs, not these tests.
"""
from fractions import Fraction
from itertools import combinations, product
import math
import os

# These small dense checks do not benefit from oversubscribing threads.
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

ATOL = 2e-10
rng = np.random.default_rng(20261217)
checks = {}
max_error = {}

def near(name, actual, expected, tol=ATOL):
    err = float(np.max(np.abs(np.asarray(actual) - np.asarray(expected))))
    checks[name] = checks.get(name, 0) + 1
    max_error[name] = max(max_error.get(name, 0.0), err)
    if err > tol:
        raise AssertionError(f"{name}: error {err:.4g} > {tol:.4g}")

def ensure(name, condition):
    checks[name] = checks.get(name, 0) + 1
    if not condition:
        raise AssertionError(name)

def unitary(d, hypothesis):
    D = np.array(([1., -1.] if hypothesis == 0 else [1., 1j, -1., -1j])
                 * (d // (2 if hypothesis == 0 else 4)), complex)
    W, _ = np.linalg.qr(rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d)))
    phase = np.exp(1j*rng.uniform(-np.pi,np.pi))
    return phase * (W * D) @ W.conj().T, phase

def bell_pair(q, crossed=False):
    """Normalized two-slot vector, row index followed by column index."""
    if crossed:
        d = math.isqrt(q)
        assert d*d == q
        perm = np.arange(q).reshape(d,d).T.ravel()
    else:
        perm = np.arange(q)
    S = np.zeros((q,q))
    S[np.arange(q), perm] = 1 / math.sqrt(q)
    return S

def embed_pair(q, slots, ij, pair):
    """Isometry from all untouched slots into the range of a pair projector."""
    i,j = ij
    others = [s for s in range(slots) if s not in ij]
    count = q**len(others)
    powers = [q**(slots-1-s) for s in range(slots)]
    columns = np.arange(count)
    offsets = np.zeros(count,dtype=int)
    for t,s in enumerate(others):
        digits = (columns // q**(len(others)-1-t)) % q
        offsets += digits * powers[s]
    E = np.zeros((q**slots, count), dtype=pair.dtype)
    for a,b in zip(*np.nonzero(pair)):
        E[offsets + a*powers[i] + b*powers[j], columns] = pair[a,b]
    return E

def apply_pair(psi, q, slots, ij, pair):
    i,j = ij
    axes = [i,j] + [a for a in range(slots) if a not in ij]
    mat = psi.reshape((q,)*slots).transpose(axes).reshape(q*q,-1)
    s = pair.reshape(-1)
    projected = s[:,None] * (s.conj() @ mat)[None,:]
    return projected.reshape((q,)*slots).transpose(np.argsort(axes)).reshape(-1)

def schur_isometry(d, sign):
    cols=[]
    if sign == 1:
        for i in range(d):
            v=np.zeros(d*d); v[i*d+i]=1.; cols.append(v)
    for i,j in combinations(range(d),2):
        v=np.zeros(d*d); v[i*d+j]=2**(-.5); v[j*d+i]=sign*2**(-.5)
        cols.append(v)
    return np.column_stack(cols)

def pauli_basis(n):
    mats = (np.eye(2),np.array([[0,1],[1,0]]),
            np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))
    for word in product(range(4),repeat=n):
        if not any(word):
            continue
        p=np.ones((1,1))
        for i in word:
            p=np.kron(p,mats[i])
        yield p / math.sqrt(2**n)

def spectra_serial():
    for d in (4,8,16,32):
        phi = np.eye(d).reshape(-1)/math.sqrt(d)
        for h in (0,1):
            for _ in range(3):
                U, phase = unitary(d,h)
                near("unitarity", U.conj().T@U, np.eye(d))
                near("traceless spectra", np.trace(U)/d, 0)
                near("second spectral moment", np.trace(U@U)/d,
                     phase**2 if h==0 else 0)
                near("root identity", np.linalg.matrix_power(U,2 if h==0 else 4),
                     phase**(2 if h==0 else 4)*np.eye(d))
                # Apply twice to the query half of a normalized Choi vector.
                state = (U@(U@phi.reshape(d,d))).reshape(-1)
                near("serial Bell return", abs(np.vdot(phi,state))**2, 1-h)
                # One-query Choi lies in the normalized traceless subspace.
                u=U.reshape(-1)/math.sqrt(d)
                near("single-query traceless overlap", np.vdot(phi,u), 0)
                near("single-query norm", np.vdot(u,u),1)

def crossed_pairs():
    for d in (4,8,16):
        D=d*d
        pair=bell_pair(D,crossed=True)
        for h in (0,1):
            U,_=unitary(d,h)
            u=U.reshape(-1)/math.sqrt(d)
            amp=np.vdot(pair.reshape(-1),np.kron(u,u))
            near("crossed amplitude", amp,np.trace(U@U)/(d*d))
            near("crossed probability", abs(amp)**2,(1-h)/D)
    # Full four-copy tensor tests sharing one slot and disjoint pairs.
    d=4; D=d*d; pair=bell_pair(D,crossed=True)
    # Overlapping pair-product norm is the singular value of the overlap
    # between their two range isometries.
    E01=embed_pair(D,3,(0,1),pair); E02=embed_pair(D,3,(0,2),pair)
    near("crossed overlap norm",np.linalg.svd(E01.T@E02,compute_uv=False)[0],1/D)
    E12=embed_pair(D,3,(1,2),pair)
    Eall=np.concatenate((E01,E02,E12),axis=1)
    gram=Eall.T@Eall
    ev,vec=np.linalg.eigh(gram); active=ev>1e-9
    Q=(Eall@vec[:,active])/np.sqrt(ev[active])[None,:]
    near("crossed support orthonormal",Q.T@Q,np.eye(Q.shape[1]))
    for k in (3,4):
        pairs=list(combinations(range(k),2)); M=len(pairs)
        for h in (0,1):
            for _ in range(2):
                U,_=unitary(d,h); u=U.reshape(-1)/math.sqrt(d)
                psi=u
                for __ in range(k-1):
                    psi=np.kron(psi,u)
                projected=[apply_pair(psi,D,k,p,pair) for p in pairs]
                for x in projected:
                    near("crossed pair expectation", np.vdot(x,x), (1-h)/D)
                for a,b in combinations(range(M),2):
                    inner=np.vdot(projected[a],projected[b])
                    if not set(pairs[a]) & set(pairs[b]):
                        near("disjoint crossed products",inner,(1-h)/D**2)
                    else:
                        ensure("overlap moment bound",abs(inner)<=(1-h)/D**2+ATOL)
                first=sum(float(np.vdot(x,x).real) for x in projected)
                Gpsi=sum(projected)
                second=float(np.vdot(Gpsi,Gpsi).real)
                near("first moment",first,(1-h)*M/D)
                ensure("second moment bound",second<= (1-h)*(M/D+M*(M-1)/D**2)+ATOL)
                if k==3:
                    support_prob=float(np.linalg.norm(Q.T@psi)**2)
                    if h==1:
                        near("zero false positive",support_prob,0)
                    else:
                        ensure("support Cauchy bound",support_prob+ATOL>=first**2/second)
                        ensure("support analytic bound",support_prob+ATOL>=M/(D+M-1))

def contractions():
    for d in (4,8):
        k=2; slots=2*k
        pair=bell_pair(d)
        pairs=[(i,k+j) for i in range(k) for j in range(k)]
        E=[embed_pair(d,slots,p,pair) for p in pairs]
        for X in E:
            near("contraction isometry",X.T@X,np.eye(X.shape[1]))
        for a,b in combinations(range(k*k),2):
            overlap=set(pairs[a])&set(pairs[b])
            C=E[a].T@E[b]
            if overlap:
                near("contraction overlap norm",np.linalg.svd(C,compute_uv=False)[0],1/d)
            elif d==4:
                P=E[a]@E[a].T; R=E[b]@E[b].T
                near("disjoint contractions commute",P@R,R@P)
        if d==4:
            # Direct Loewner-order check for overlapping projectors.
            P=E[0]@E[0].T; R=E[1]@E[1].T
            ensure("overlap anticommutator inequality",
                   np.linalg.eigvalsh(P@R+R@P+(P+R)/d).min()>-ATOL)
        X=np.concatenate(E,axis=1)
        gram=X.T@X
        spectrum=np.linalg.eigvalsh(gram)
        positive=spectrum[spectrum>1e-9]
        gap=1-2*(k-1)/d
        ensure("contraction spectral gap",positive.min()>=gap-ATOL)
        ensure("H squared operator inequality",np.min(positive**2-gap*positive)>=-ATOL)
        # Test the isotropic prequery/after-query relation for a general
        # k=2 invariant marginal, rather than just product Bell probes.
        S=schur_isometry(d,+1); A=schur_isometry(d,-1)
        SP=S@S.T; AP=A@A.T
        for alpha in (0.,.21,.5,1.):
            sqrt_rho=math.sqrt(alpha/S.shape[1])*SP+math.sqrt((1-alpha)/A.shape[1])*AP
            psi=sqrt_rho.reshape(-1)
            near("canonical probe norm",np.vdot(psi,psi),1)
            before=[np.linalg.norm(Y.T@psi)**2 for Y in E]
            for h in (0,1):
                U,_=unitary(d,h)
                out=(np.kron(U,U)@sqrt_rho).reshape(-1)
                after=[np.linalg.norm(Y.T@out)**2 for Y in E]
                for b,a in zip(before,after):
                    near("isotropic contraction identity",a,(1-b)/(d*d-1))
                ensure("contraction expectation bound",sum(after)<=k*k/(d*d-1)+ATOL)

def schur_two_query():
    for d in (4,8):
        n=int(math.log2(d))
        for sign in (+1,-1):
            B=schur_isometry(d,sign); D=B.shape[1]
            near("Schur sector dimension",D,d*(d+sign)//2)
            near("Schur sector isometry",B.T@B,np.eye(D))
            I=np.eye(d)
            traceless=list(pauli_basis(n))
            L=[B.T@(np.kron(P,I)+np.kron(I,P))@B for P in traceless]
            flat=np.column_stack([M.reshape(-1) for M in L])
            near("adjoint Gram",flat.conj().T@flat,(d+2*sign)*np.eye(d*d-1))
            near("adjoint tracelessness",np.array([np.trace(M) for M in L]),0)
            if d==4:
                # In the matched Schur block at k=2, test directly that
                # contractions detect precisely the scalar and adjoint span.
                # This is a finite matrix test, not a general irrep proof.
                E=np.concatenate([embed_pair(d,4,(i,2+j),bell_pair(d))
                                  for i in range(2) for j in range(2)],axis=1)
                block=np.kron(B,B)
                contracted=E.T@block
                scalar_vec=np.eye(D).reshape(-1)/math.sqrt(D)
                low_basis=np.column_stack((scalar_vec,flat/math.sqrt(d+2*sign)))
                near("Schur low basis isometry",low_basis.conj().T@low_basis,np.eye(d*d))
                low_map=contracted@low_basis
                near("harmonic kernel complement",contracted,low_map@low_basis.conj().T)
                ensure("Schur low rank",np.linalg.matrix_rank(low_map,tol=1e-9)==d*d)
            for h in (0,1):
                for _ in range(3):
                    U,_=unitary(d,h); U2=U@U
                    T=B.T@np.kron(U,U)@B
                    near("Schur sector unitarity",T.conj().T@T,np.eye(D))
                    near("Schur trace identity",np.trace(T),sign*np.trace(U2)/2)
                    for P,M in zip(traceless,L):
                        near("adjoint overlap identity",np.vdot(M,T),
                             sign*np.trace(P.conj().T@U2))
                    scalar=abs(np.trace(T)/D)**2
                    adjoint=np.linalg.norm(flat.conj().T@T.reshape(-1))**2/((d+2*sign)*D)
                    near("scalar projection mass",scalar,(1-h)/(d+sign)**2)
                    near("adjoint projection mass",adjoint,h*2/((d+sign)*(d+2*sign)))
                    ensure("nonnegative top mass",1-scalar-adjoint>=-ATOL)

def transversality_examples():
    # Finite numerical checks of the common-commutant criterion used in
    # the analytic no-finite-exact-parallel proof. A generic sample alone
    # cannot establish the dimension-count argument or any all-k statement.
    for d in (4,8):
        B=np.diag(np.array([1,1j,-1,-1]*(d//4),complex))
        I=np.eye(d)
        for _ in range(3):
            A,_=unitary(d,0)
            def comm(M):
                # Row-major vectorization: vec(MX-XM).
                return np.kron(M,I)-np.kron(I,M.T)
            C=np.concatenate((comm(A),comm(B)),axis=0)
            rank=np.linalg.matrix_rank(C,tol=1e-9)
            ensure("common commutant dimension",rank==d*d-1)
            near("commutator scalar kernel",C@I.reshape(-1),0)

def constants():
    for n in range(2,13):
        d=2**n
        k=d//4
        tau=Fraction(k*k,d*d-1)/ (1-Fraction(2*(k-1),d))
        ensure("one-layer lower constant",tau<Fraction(1,6))
        k=2*d+1; M=k*(k-1)//2
        ensure("parallel upper constant",Fraction(M,d*d+M-1)>=Fraction(2,3))
        ensure("crossed gap positive",1-Fraction(2*(k-2),d*d)>0)
        # Exact rational tests for the two-query Bayes and minimax laws.
        a0=Fraction(1,(d-1)**2); a1=Fraction(2,(d-1)*(d-2))
        b0=Fraction(1,(d+1)**2); b1=Fraction(2,(d+1)*(d+2))
        ensure("antisymmetric reveal dominance",a0>=b0 and a1>=b1)
        ensure("antisymmetric Bayes formula",(1+a1)/2==Fraction(1,2)+Fraction(1,(d-1)*(d-2)))
        t=(1-a0)/(2-a0-a1)
        value=(1-a0*a1)/(2-a0-a1)
        ensure("minimax equalization",a0+(1-a0)*t==1-(1-a1)*t==value)
        ensure("minimax valid randomization",0<=t<=1)

def approximate_receiver_constants():
    # Exact rational checks of the sufficient approximate-receiver constants.
    # These do not simulate the full controlled powers or prove the norm bounds.
    delta=Fraction(1,16)
    eps=Fraction(1,64)
    one=(1-delta)*Fraction(2,3)-2*eps
    ensure("approximate one-block detection",one==Fraction(19,32))
    ensure("approximate one-block false-positive",2*eps==Fraction(1,32))
    ensure("approximate two-block detection",1-(1-one)**2==Fraction(855,1024)>Fraction(2,3))
    ensure("approximate two-block false-positive",4*eps==Fraction(1,16)<Fraction(1,3))
    for n in range(2,13):
        d=2**n; D=d*d; k=2*d+1; M=k*(k-1)//2
        eta=1-Fraction(2*(k-2),D)
        ensure("approximate receiver gap",eta>=Fraction(1,8))
        ensure("approximate receiver two-block ports",2*k==4*d+2)
        # sqrt(delta)=1/4 exactly. Choose the smallest power of two L.
        threshold=4*Fraction(M+1,eta)
        L=1
        while L<threshold:
            L*=2
        ell=L.bit_length()-1
        ensure("QPE minimum power of two",L//2<threshold<=L and L==2**ell)
        ensure("QPE zero-result bound",Fraction(M+1,L)**2/eta**2<=delta)
        # Sum t_j^2 divided by pi^2, with t_j/pi=2^j/(M+1).
        t2_pi_free=[Fraction(4**j,(M+1)**2) for j in range(ell)]
        total=sum(t2_pi_free)
        ensure("QPE geometric time sum",total==Fraction(L*L-1,3*(M+1)**2))
        ensure("QPE time-sum upper bound",total<=Fraction(4,3)/(eta**2*delta))
        edge_pairs=M*(k-2)
        ensure("overlapping edge-pair count",edge_pairs==3*math.comb(k,3))
        C=Fraction(2*edge_pairs,D)
        ensure("commutator-sum constant",C==8*d-Fraction(2,d)<8*d)
        # Conservative integer product-formula choice using pi^2 < 10.
        # This checks the same error ledger without rounding pi numerically.
        steps=[max(1,math.ceil(C*10*x*ell/(2*eps))) for x in t2_pi_free]
        row_bounds=[C*10*x/(2*r) for x,r in zip(t2_pi_free,steps)]
        ensure("product-formula error per power",all(b<=eps/ell for b in row_bounds))
        ensure("product-formula telescoped budget",sum(row_bounds)<=eps)

if __name__=="__main__":
    spectra_serial()
    crossed_pairs()
    contractions()
    schur_two_query()
    transversality_examples()
    constants()
    approximate_receiver_constants()
    for name,n in checks.items():
        detail=f"; max error={max_error[name]:.3g}" if name in max_error else ""
        print(f"{name}: {n} passed{detail}")
    print(f"PASS: {sum(checks.values())} checks across {len(checks)} categories")
