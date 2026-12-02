# LAB-001 — Editorial blueprint v2.1
Status: implementation candidate; NOT editorially approved.
Reference: approved direction of design pilot (graphite background, small physical model, local paper insert). English, silent. 90 seconds, 1080 x 1920, 30 fps. 4K only after human approval.

| Seconds | Narrative | Visual action / exact content |
|---|---|---|
| 0–6 | Can two particles stay together? | Two particles, distance ruler, initial attraction, brief motion from the solver. No opening title card. |
| 6–18 | One interaction | Construct U*(r*) from repulsive and attractive terms. Draw curves on shared calibrated axes and mark r_eq=2^(1/6), U*=-1. Force arrows respond to separation. |
| 18–34 | From energy to force | Local ruled paper, dimensional potential, negative derivative, power rule, factor, reduced units, vector force. Preserve preceding lines where space permits. |
| 34–48 | Write the model | Exact contiguous force-function excerpt from approved notebook, high-speed character reveal; finite difference check from actual solver, followed by integrator excerpt. Label reconstruction explicitly, not native Colab footage. |
| 48–60 | One numerical step | Position -> new force -> velocity, actual first-step values from solver, cell-like dependencies. Label reconstruction until authentic workbook capture exists. |
| 60–78 | Run the experiment | Simulated particles, potential marker, distance trace and kinetic/potential energy exchange synchronized on same reduced clock. |
| 78–90 | Verify, then reproduce | Two actual relative energy error traces with common scale, maxima and relative reduction, link to GitHub and scope. |

## Motion rules
One persistent black workspace. Paper is temporary, never the entire background. No progress counters or repeated headers; short English labels only. Color indicates physical meaning, never decorative gradients. Use MathTex for mathematical expressions; monospace for literal code. No slide-style generic cards. Dynamic graphics share numerical data and clocks. Do not call a reconstructed interface an authentic capture.

## Gates
G0 storyboard and source provenance; G1 scene timing and actual math; G2 render contact sheet at scene boundaries and within motion; G3 scientific tests and notebook correspondence; G4 ffprobe, checksums, duration and resolution; G5 independent human review at mobile scale for readability, no overlap, actual storyboard correspondence, motion continuity, authenticity and unnecessary text. G6 release requires G5 and licensed tools/assets. Technical CI cannot certify aesthetic quality. Native Colab/Excel footage and verified workbook distribution are open items. Remotion is an experimental compositor, not yet an accepted production dependency. Do not merge merely because render succeeds.
