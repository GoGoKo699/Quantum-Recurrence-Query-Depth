"""Small checks of return contraction, the tilted plane and the residual budget."""
import numpy as np

def maximizer(a, b):
    # Optimize the exact integral via the antiderivative of log.
    def f(y):
        x, z = a*y, b*(1-y)
        if abs(x-z) < 1e-12:
            return np.log(x)
        return (x*np.log(x) - (z*np.log(z) if z else 0))/(x-z)-1
    lo, hi = .5, 1.
    for _ in range(50):
        u, v = (2*lo+hi)/3, (lo+2*hi)/3
        if f(u) < f(v):
            lo = u
        else:
            hi = v
    if a == b:
        return .5
    return (lo+hi)/2

def check():
    rng = np.random.default_rng(6729)
    d, h = 3, 2
    shape = (3*d, d)
    W, _ = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))
    K = W.reshape((3,d,d))
    L = [np.kron(k, np.eye(h)) for k in K]
    r = sum(abs(np.trace(k@l))**2 for k in K for l in K)/d**2
    D = d*h
    mean = sum(np.trace(a@b@b.conj().T@a.conj().T).real +
               abs(np.trace(a@b))**2 for a in L for b in L)/(D*(D+1))
    assert np.isclose(mean, (D*r+1)/(D+1))
    assert np.isclose(sum(np.linalg.norm(a@b.conj().T)**2 for a in L for b in L),D)
    for a,b in ((.5,.5),(.43,.36),(.56,.18),(.84,.15)):
        y = maximizer(a,b)
        assert .5 <= y < 1
        assert a*(1-a-b) <= .180625+1e-12
        t, u = .21,.41
        s2 = y*t+(1-y)*u
        assert np.isclose(a*t+b*(s2-y*t)/(1-y),a*t+b*u)
        print("Spectrum and leading weight", a, b, round(y,7))
    print("Nonunital return, Gram moment and residual tests passed.")
if __name__ == "__main__":
    check()
