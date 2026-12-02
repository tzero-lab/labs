"""Two equal-mass particles, reduced Lennard-Jones units, isolated system."""
from pathlib import Path
import json
import numpy as np


def potential(r):
    r = np.asarray(r, dtype=float)
    if np.any(r <= 0):
        raise ValueError('Distance must be positive')
    return 4*(r**-12-r**-6)


def forces(x):
    d = x[0] - x[1]
    r = np.linalg.norm(d)
    if r <= 0:
        raise ValueError('Coincident particles')
    f = 24*(2*r**-14-r**-8)*d
    return np.array([f, -f])


def energy(x, v):
    return 0.5*np.sum(v*v)+potential(np.linalg.norm(x[0]-x[1]))


def simulate(dt=0.002, duration=10.0):
    if dt <= 0 or duration <= 0:
        raise ValueError('Positive timestep and duration required')
    n = round(duration/dt)
    x = np.array([[-0.675, 0.0], [0.675, 0.0]])
    v = np.zeros_like(x)
    f = forces(x)
    distances, energies, momenta = [], [], []
    for k in range(n+1):
        distances.append(np.linalg.norm(x[0]-x[1]))
        energies.append(energy(x, v))
        momenta.append(np.linalg.norm(v.sum(axis=0)))
        if k == n:
            break
        x = x+dt*v+0.5*dt*dt*f
        fn = forces(x)
        v = v+0.5*dt*(f+fn)
        f = fn
    return np.arange(n+1)*dt, np.array(distances), np.array(energies), np.array(momenta)


def metrics(dt=0.002):
    _, r, e, p = simulate(dt)
    return {'dt': dt, 'duration': 10.0, 'initial_energy': float(e[0]),
            'max_relative_energy_error': float(np.max(np.abs(e-e[0]))/abs(e[0])),
            'max_total_momentum': float(max(p)), 'min_distance': float(min(r)),
            'max_distance': float(max(r))}


def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    out = Path(__file__).resolve().parent/'results'
    out.mkdir(exist_ok=True)
    t,r,e,p = simulate()
    rr = np.linspace(0.97, 3, 400)
    fig, ax = plt.subplots(3, 1, figsize=(7, 10), layout='constrained')
    ax[0].plot(rr, potential(rr)); ax[0].axvline(2**(1/6), linestyle='--', label='Analytic minimum'); ax[0].set(xlabel='r / sigma', ylabel='U / epsilon', ylim=(-1.2, 1.8)); ax[0].legend()
    ax[1].plot(t,r); ax[1].set(xlabel='Reduced time', ylabel='r / sigma')
    ax[2].plot(t,(e-e[0])/abs(e[0])); ax[2].set(xlabel='Reduced time', ylabel='Relative energy deviation')
    fig.suptitle('LAB-001 | Two-particle Lennard-Jones model')
    fig.savefig(out/'validation.png', dpi=160)
    result = {'default': metrics(), 'refined': metrics(0.001)}
    (out/'metrics.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
