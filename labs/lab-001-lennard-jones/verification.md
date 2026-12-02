# Verification record — 2026-12-02

Status: local numerical evidence; independent reproduction and release approval pending.

Reference environment: Python 3.13.5, NumPy 2.3.5, Matplotlib 3.10.8. Deterministic initial conditions; no RNG.

Command: python -m unittest discover -s tests -v
Observed: 6 tests passed. Notebook: 3 cells executed in local Jupyter. No Colab run or independent replication claimed.

Acceptance thresholds were inherited from the earlier pilot:
- analytic U(1)=0 and U(2^(1/6))=-1, force norm at minimum < 1e-10;
- central finite-difference agreement at r=1.3 (6 decimal places);
- equal and opposite forces, absolute tolerance 1e-12;
- max relative energy deviation < 1e-3 and momentum norm < 1e-10 at dt=0.002;
- refined/coarse energy deviation ratio < 0.35.

Observed max relative energy deviations: 1.0688204736833119e-4 (dt=0.002), 2.671907719095532e-5 (dt=0.001). Ratio approximately 0.2500. Momentum norm 0.0 for both cases. These results are consistent with second-order behavior but not a formal convergence study. Momentum check uses symmetric initial conditions and forces; independent asymmetric tests are future work.

See results/metrics.json. Empirical validation: not performed. G3 clean environment and G4 release review remain pending.
