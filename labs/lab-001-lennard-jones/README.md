# LAB-001 | Can two particles bind from one equation?

*Foundations · v0.1 · DRAFT (local numerical verification evidence recorded; release review pending).*

A pedagogical model of two identical classical particles interacting through the Lennard-Jones potential. No claim of new scientific research or empirical validation.

## Question and hypothesis

If two particles start at rest at separation 1.35 sigma, will they remain in a bound classical trajectory? Refining the timestep should decrease the maximum relative deviation of total mechanical energy.

See [theory](theory.md), [verification record](verification.md) and [recorded metrics](results/metrics.json).

## Reproduce locally

Python 3.13.5 was used for the reference run. From the repository root:

```bash
cd labs/lab-001-lennard-jones
python -m venv .venv
# Activate the environment for your operating system
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python simulation.py
```

The script regenerates results/metrics.json and results/validation.png. The [notebook](notebook.ipynb) is self-contained and can be uploaded to Colab. Colab-specific execution has not been verified. The numerical test thresholds are pilot engineering criteria, not universal molecular dynamics standards.

## Community challenge

Compare explicit Euler with velocity Verlet using identical initial conditions and steps. Report energy deviations, failure modes, and limitations in a reproduction issue. Do not treat the pair as a specific chemical species.

## Scope

Two particles at rest, isolated, equal mass, reduced units, no periodic boundary, no thermostat, no quantum mechanics or chemical bond model. Initial total energy is negative; in the ideal conservative model, escape to infinite separation is energetically forbidden. This is not a bulk material or chemical bond simulation. The code assumes finite positive inputs and uses round(duration/dt); use exact integer step counts. Collision/overflow handling and general initial conditions are future work.
