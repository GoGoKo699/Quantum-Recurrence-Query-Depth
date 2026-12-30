"""Check a joint observable against two direct channel calls (NumPy)."""
import numpy as np

rng = np.random.default_rng(436)
for d in (2, 3):
    D = d*d
    phi = np.eye(d).ravel()/np.sqrt(d)
    bell = np.outer(phi,phi)
    s = np.eye(D).reshape(d,d,d,d).transpose(0,1,3,2).ravel()/d
    A = D*np.outer(s,s)
    U = np.linalg.qr(rng.normal(size=(3*d,d))+1j*rng.normal(size=(3*d,d)))[0]
    for family in ([np.eye(d)], list(U.reshape(3,d,d)),
                   [np.outer(np.eye(d)[0],row) for row in np.eye(d)]):
        ops = [np.kron(K,np.eye(d)) for K in family]
        def send(state):
            return sum(L@state@L.conj().T for L in ops)
        rho = send(bell)
        r = phi @ send(rho) @ phi
        triple = np.kron(np.kron(rho,rho),rho)
        first = np.kron(A,np.eye(D))
        last = np.kron(np.eye(D),A)
        mid = first.reshape([D]*6).transpose(0,2,1,3,5,4).reshape(first.shape)
        Z = (first+mid+last)/3
        S = np.eye(D).reshape(d,d,D).transpose(1,0,2).reshape(D,D)
        B = S@rho.T@S
        cov = np.trace(rho@B@B)
        np.testing.assert_allclose([np.trace(Z@triple),np.trace(first@last@triple),
                                    np.trace(Z@Z@triple)],
                                   [r,cov,(D*r+2*cov)/3],atol=1e-11,rtol=0)
        if np.allclose(family[0],np.diag([1]+[0]*(d-1))):
            assert abs(r-1/D)<1e-11
        print(d, 'Kraus rank',len(family),'return',round(r.real,7))
