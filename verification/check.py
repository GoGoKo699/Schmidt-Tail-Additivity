"""Finite tests of the entropy inequality under random unequal local channels."""
import numpy as np

rng = np.random.default_rng(193)


def entropy(rho):
    v = np.linalg.eigvalsh(rho)
    v = v[v > 1e-15]
    return -sum(v*np.log(v))


def iso(d, e, r):
    a = rng.normal(size=(d*e,r)) + 1j*rng.normal(size=(d*e,r))
    return np.linalg.qr(a)[0].reshape(d,e,r)


def out(x, y, z):
    a = np.einsum('ali,bmi,i->ablm', x, y, z).reshape(20,12)
    return a @ a.conj().T


count = 0
for r in range(3,9):
    for _ in range(7):
        x, y = iso(4,4,r), iso(5,3,r)
        for delta in (1e-10, 1e-5, 0.01, 0.1, 1/3):
            u = np.r_[np.sqrt(0.5),np.sqrt(0.5),np.zeros(r-2)]
            w = np.r_[np.zeros(2),np.sqrt(rng.dirichlet(np.ones(r-2)))]
            t = np.sqrt(delta)
            P, Q = out(x,y,u), out(x,y,w)
            rho = out(x,y,np.sqrt(1-delta)*u+t*w)
            assert np.linalg.eigvalsh((1+t)*(P+t*Q)-rho).min() > -1e-12
            assert entropy(rho) >= (1-delta)*entropy(P)+delta*entropy(Q)-15*t-1e-12
            count += 1
print(count, "two-sector entropy and majorant tests passed.")
