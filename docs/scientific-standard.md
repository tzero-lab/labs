# Scientific and reproducibility standard v0.1

Every lab must identify its category (Foundations, Experiments, Research), a unique ID, its scientific question and its release status.

## G0 — Scope and evidence
- State a testable hypothesis or educational objective.
- Cite primary or authoritative references and distinguish established results from assumptions or novel claims.
- Declare the model domain, approximations, units and exclusions.

## G1 — Implementation
- Show the governing equations and numerical method.
- Explain what is implemented from scratch and what is delegated to dependencies.
- Record dependency versions, random seeds if relevant, and commands to reproduce results.
- Preserve the code revision, parameters, input provenance and results; record SHA-256 for external inputs where applicable.

## G2 — Verification
- Specify expected behavior and numerical tolerances before testing.
- Use analytic solutions, invariants, independent reference methods or convergence tests where applicable.
- Report actual results, uncertainty and failures. Unit tests alone do not establish physical validity.
- Separate numerical verification from validation against real-world experimental data; say explicitly when such data are absent.

## G3 — Reproduction
- Execute in a clean environment and record Python/dependency versions and test output.
- Notebook runs top-to-bottom; figures are regenerated from documented parameters.
- Report operating-system or hardware constraints. A GitHub clone is not proof of successful reproduction.

## G4 — Release
- Review claims, references, licensing, secrets and reproducibility record.
- Match any audiovisual content to the released code and results. Silent short-form videos must be understandable without audio.
- Require maintainer approval before labeling a lab released. No implied peer review.

Statuses: DRAFT (work in progress), VERIFIED (specified numerical checks passed), VALIDATED (independent empirical/reference validation within a stated domain), RELEASED (approved for publication; specify verification and validation evidence separately). A RELEASED educational model need not have empirical validation, but must disclose its limits.
