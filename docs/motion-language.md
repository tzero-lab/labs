# t₀ motion language — v0.1 (proposal)

**from scratch science** · Computational laboratory cinema.

## Reference audit (2026-12-02)

This desk review uses accessible project pages, channel catalogs and video/chapter descriptions. It is not frame-by-frame viewing, audience analytics or a claim that the channels use a particular workflow.

- CFD by Hand (https://cfdbyhand.com/): transparent cell-by-cell numerical reconstruction; retain an optional spreadsheet companion.
- Kavan, Simulating Atoms in C++ (https://www.youtube.com/watch?v=OSAOh4L41Wg): code-to-physical-simulation storytelling.
- 3Blue1Brown (https://www.3blue1brown.com/about/): visual mathematical intuition and continuity of mathematical objects.
- Sebastian Lague, Coding Adventure: Rendering Fluids (https://www.youtube.com/watch?v=kOkfC5fLfgE): iterative computational construction and emerging results.
- PlotLab (https://sohaib-hasan.github.io/plotlab.html): concise cross-platform mathematical animations.
- Branch Education (https://www.branch.education/): deliberate engineering visualization and spatial continuity.

Borrow narrative principles, not distinctive branding, exact compositions, assets or scripts.

## Visual grammar

One continuous scientific workspace, not a slide deck, dashboard, template, or series of floating cards. A persistent physical object is the narrative anchor. Equations, code and measured values appear near the object they explain. Camera movement and semantic transformations replace page transitions.

- Palette: warm graphite #121310, ivory #F3F0E8, attractive term #78A9C8, repulsive term #E8A16A; neutral measurement #C7C9C3. Color never carries meaning alone: labels, sign, line style and position reinforce it.
- Brand: small t₀ wordmark and lab ID, no large opening title card. A time-zero coordinate marker is the recurring visual motif. A fine instrument-style ruler and moving sample marker connect mathematical and computational states.
- Typography: proposed IBM Plex Mono for code and instrumentation, IBM Plex Sans for captions, LaTeX math using a consistent TeX template. Verify font installation/license and glyph rendering. No raster screenshots of equations.
- Style: clean technical lines, generous negative space, no stock graphics, no gratuitous glow or gradient, no decorative transitions.
- Authorship: consistent editorial point of view; show actual modeling decisions, numerical evidence and mistakes where relevant.
- Language: concise English on screen; optional Spanish captions. Silent comprehension is mandatory.

## LAB-001 pilot (target 55–60 s, timings provisional)

| Time | Beat | Motion |
|---|---|---|
| 0–4 s | Can two particles stay together? | Begin on the computed distance motion, label reduced units; return to initial state at t=0. |
| 4–12 s | Two competing terms | Plot U(r), reveal repulsive and attractive contributions separately, then sum. Mark analytic minimum. |
| 12–22 s | From energy to force | Typeset U(r); transform F_r=-dU/dr into the differentiated expression; show sign and force arrows. |
| 22–33 s | From force to motion | Show two velocity-Verlet equations in sequence, one actual Python excerpt and one numerical step. |
| 33–44 s | Simulate | Drive particle positions and trace using data from simulation.py. Same visual distance scale, label playback speed if rescaled. |
| 44–54 s | Check the result | Reveal energy deviation for both time steps; compute reduction from the reference metrics, not a hard-coded visual claim. |
| 54–60 s | Reproduce | Keep the trajectory visible; lab ID and repository/Colab call to action. Explicit scope: two classical particles, reduced units, no empirical validation. |

Use real trajectories, not sinusoidal stand-ins. For the symmetric pair, signed x positions can be reconstructed as ±r/2; disclose that assumption. No implication of a real chemical bond.

## Production pipeline (proposed; not yet implemented)

Colab/Jupyter = executable educational source; Excel = optional transparent hand calculation; Manim Community = custom vector animation and LaTeX MathTex/TransformMatchingTex; FFmpeg = assembly and encoding. A single numerical implementation supplies both the notebook and the renderer; cross-check notebook outputs rather than silently duplicating inconsistent code.

Preview: 1080x1920 at 30 fps. Master: 2160x3840 at 60 fps, render only after preview review. Delivery: vertical 1080x1920 H.264 MP4, progressive, yuv420p, 30 or 60 fps after platform test. Longer YouTube version: separate native 16:9 composition, optionally 3840x2160. Do not stretch or crop the vertical version. High quality source does not guarantee platform playback quality.

Sources: https://docs.manim.community/en/stable/guides/using_text.html ; https://docs.manim.community/en/stable/guides/configuration.html ; https://support.google.com/youtube/answer/1722171

GitHub Actions plan:
1. Scientific CI runs tests on PRs and regenerates results from the checked-out SHA.
2. Notebook CI executes in a clean environment; compares recorded numerical metrics within declared tolerance.
3. Upload metrics, trajectory, figures, executed notebook and manifest as artifacts; retention policy and SHA-256 checksums.
4. Separate manual preview render workflow with read-only permissions, pinned dependencies/actions, explicit lab ID and resolution. Do not run expensive 4K renders on every push.
5. Check ffprobe dimensions, duration, frame rate and codec; inspect representative frames and mobile safe areas. No automatic social posting.
6. Human approval of scientific claims, visual clarity and licensing before release.

## Acceptance tests

- All source numerical checks pass; displayed values agree with artifact metrics and equations use the correct reduced units.
- Equation transformations retain sign, variable definitions and mathematical meaning.
- Every visible object is traceable to a model, calculation or explicitly labeled schematic.
- On a 360 px wide phone preview, text and math remain readable and no relevant content overlaps platform UI (verify with an actual upload preview).
- At least three pilot viewers can explain what attracts/repels, what the integrator does and why the energy error is compared, without sound. Record outcomes; revise before publishing. This is a small usability test, not scientific evidence of learning.
- No false empirical validation claims; preserve negative results.
- Compare two hooks with the same scientific body after launch; monitor completion, saves, GitHub clicks and reproduction reports. Avoid assuming reach from competitor metrics.

Status: proposed editorial and technical standard. No rendered video, executed media workflow, installed fonts or platform upload has been verified.
