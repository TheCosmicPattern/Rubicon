# From the first version to this one

The published version of *The Rubicon* is a paper dated March 2026 with four
Python scripts and a three-line note about data. It exists in two public
copies: the one deposited on Zenodo (the record's fifth version, 20 pages) and
an earlier 25-page copy in the first repository. Both were read whole. Where
they differ, this page answers the deposited one and says so. "The first
version" below means the published paper in either copy.

This page goes through what it said, statement by statement, and records what
became of each: **kept**, **corrected**, **bounded** (true, and smaller than it
was presented), **open** (a legitimate claim whose missing step is named), or
**withdrawn**. Nothing it said is dropped without a line here. Tags in brackets
are the statements of `verify_rubicon.py` that assert the line.

Page numbers are those of the deposited copy; the earlier copy differs by at most a page.

## The code (pages 2, 4, 8, 9)

| the first version said | now | why |
| :--- | :--- | :--- |
| Of the 128 seven-bit words, 16 pass all three checks and 112 do not; 8 words sit around each of the 16. | **Kept.** [A1, A3] | Exact count. This is the binary Hamming code of length 7 (Hamming, 1950). |
| Any two of the 16 differ in at least 3 places; the sum of two is another. | **Kept.** [A2] | Exact. |
| A single flipped bit always returns home (112 of 112); two flipped bits always land on the wrong word (336 of 336). | **Kept.** [A4, A4-twin] | Exact. The second half is the limit of the code: what the checks report as corrected has been moved to a neighbouring word. The paper's sentence about it is kept below. |
| 168 reorderings of the seven positions preserve the structure. | **Kept, and now counted.** [A5] | The first version's script printed 168 as text. It is enumerated here: 168 of 5040. |
| The seven positions fall on 7 lines of three; any two positions determine a third. | **Kept.** [A12] | These are the lines of the Fano plane (Fano, 1892). |
| "Self-dual: 1, 0, 0, 7, 7, 0, 0, 1." | **Corrected.** [A6, A7, A7-repair] | The list of weights is right. The code is not its own dual: its dual has 8 words. The code that is its own dual is this one with an overall parity bit added, 16 words of length 8. |
| "4 free positions against 3 constrained: the ratio balances perfectly." | **Corrected.** [A7-repair] | 4 to 3 is not a balance. The balance is 4 to 4, in the length-8 code. |
| The position read by all three checks is "when", the timelike direction. | **Bounded.** [A10] | Some symmetry of the code moves that position to each of the other six. The code does not single it out; the name is a labelling the author chose. The four identities among the labels (who + what = where, and the rest) are exact as sums of the columns they label. |
| The length-15 code is the next threshold; its share of free positions is 11/15. | **Kept, and placed.** [A11] | 4/7 and 11/15 are the third and fourth terms of one family, (2^r − 1 − r)/(2^r − 1). The fifth is 26/31. |
| "The 7-position reading is the 15-position reading with the top bit unread." | **Corrected.** [A14] | The length-7 code is obtained from the length-15 code by holding eight positions at zero. Leaving a check unread is a different operation and gives a different, larger set. |
| The seven points sit on a torus: 7 − 21 + 14 = 0. | **Kept.** [A13] | The code checks the fourteen faces, the two faces at every edge and the ring of triangles around each vertex. The [periodic square tiling](CHECKED.md#why-the-fourteen-triangles-form-a-torus) explains why this particular surface is a torus. Each family of seven faces contains every pair of points exactly once. [A13-planes] |
| An "inverted torus" with radii 13 and 3, a (1,3) knot, a "flange". | **Withdrawn.** | No construction of it is given. What the paper uses it for, an inward and an outward reading that are inverse to each other, needs no radius. |
| Six "encounters" (Fano, Hamming, the octonions, Steane, Pauli exclusion, the supernova mass step) are the same object. | **Kept for the first four; open for the last two.** | The first four are documented identities of structure. For Pauli exclusion and the mass step no map into seven-bit words is given. |

## The nine "theorems" (pages 10 and 11)

| the first version said | now | why |
| :--- | :--- | :--- |
| 1. The number of failed checks is zero exactly on the code; "this is the principle of least action". | **Kept (first half); open (second).** | A set where a count is zero is not a variational principle. A real-valued quantity whose minimum is the code would have to be written down. |
| 2. H-transpose-times-H "is the Laplacian"; its 4 zero directions "are the code". | **Corrected.** [A9] | Over ordinary numbers the all-ones word, which is in the code, is sent to (4, 4, 4). The zero directions are not the code. |
| 3. The failed checks summed over all words are 192, "a conserved charge" by "discrete Noether". | **Bounded.** [A8, A8-twin] | 192 is right and holds for any three independent checks, since each fails on half of all words. The script's "invariance" relabelled both sides at once and could not fail. |
| 4. A rank-3 "metric", a 3 + 4 split. | **Bounded.** | Rank 3 is right. It is not a metric on seven-bit words. |
| 5. Hx = s "is structurally identical to" Einstein's field equation. | **Open.** | Hx = s is a reading with exactly 16 words behind each of its 8 values (2^(7-3) of the 128 seven-bit words). The eight-word sets are a different partition: the 16 nearest-codeword basins, each a codeword and its seven one-bit neighbours. An identity with a physical equation needs a stated correspondence of states, operations, units and predictions. None is given. |
| 6. Three rows read in sequence are "3 + 1 spacetime". | **Open.** | The order of the rows is a way of writing the matrix; reordering them leaves the code unchanged. |
| 7. (11/15)^11 = 0.032985 is the supernova mass step 0.033, "0.05% off"; the metric is "derived, not an ansatz". | **Bounded.** [B5] | The measurement is 0.033 ± 0.010. Its error is six hundred times the stated agreement. |
| 8. The representation sizes 1, 3, 3, 6, 7, 8 of the symmetry group "are" the Higgs, the weak bosons, colour and the gluons. | **Kept (the sizes); withdrawn (the reading).** | 1 + 9 + 9 + 36 + 49 + 64 = 168 is right. Equal numerals are not equal roles, and the script printed all of it as text; none was computed. |
| 9. "Mass from winding numbers": 15/11 for top to Higgs (1.1% off), 7/8 for W to Z (0.73% off). | **Bounded.** | No winding number is computed. They are two ratios of code parameters near two measured ratios. |

## The measurements (pages 1, 3, 5 to 10)

**HELD, 2026-12-01 (author's review).** B2 to B5 and B7-twin judge each row on its own and score it against numbers drawn as independent, in floating point. That leaves out the scene the rows share (the base 11/15 carries both the mass step, B5, and the H0 tension, B6; the two H0 uncertainties belong to that tension; matter density and the baryon ratio share Omega_m), and it rounds each row before relating it, so the differences carried into every later comparison are rounding, not structure. These lines are a record of what was run, not verdicts. The arithmetic of B1, B1-fix, B6 and the five measured values of B7 stands. The corrections come from the line's own corrected state, with the scene carried exactly, not from these figures.

| the first version said | now | why |
| :--- | :--- | :--- |
| "We call it error; the cosmos calls it remainder." | **Kept.** | It is the true thing the paper is about: a reading returns part of its source, and the part outside the reading is a remainder relative to that reading, not a mistake. |
| Nineteen measurements each match a code ratio raised to a whole power, "no fitting", average offset 1.56%. | **Corrected and bounded.** [B1, B1-fix, B2] | The average is 1.60%: the script scored one row by returning the measured value. And every one of the seventeen power assignments is the best fit the whole menu offers, so "deduced" and "fitted" cannot be told apart from the rows. |
| "p < 0.00001"; "9.3 sigma"; "more than 5 sigma" from five rows. | **Withdrawn as stated; the right question answered.** [B3, B4] | The deposited copy already steps back from this in its appendix: it names the nineteen its training set and says the figure "is not a predictive confidence interval" but "a measure of structural compression efficiency". Its first page and its abstract still print the figure as a result. Both published tests compared the rows with numbers of the wrong size, which no assignment could match. Asked properly: a number that means nothing is matched by the menu to within 3.8% half the time. Seventeen such numbers almost never average 1.7%, so if the seventeen quantities were fixed beforehand the match is not chance. If they are the best seventeen of 30 looked at, the chance is about one in four. The first version kept no record of how many were looked at. That record is what the claim needs. |
| A rule f(measurement) → (threshold, side, direction, depth) fixes each assignment from the instrument alone. | **Open, and the right thing to build.** | The deposited copy states the rule as a frozen decision tree (its Appendix A): the threshold from whether the experiment's fit is simultaneous or sequential; the side from what is measured; the depth as transitions plus standardizations for a distance ladder, half the base parameters for a boundary fit, a dimension of the code for a constant. That is the right step. What it does not yet show is the tree applied: the paper itself calls five depths locked and fourteen "pending a blinded metrology audit", and the reasons its script gives for exponents such as 73, 16, 12 and 10 are none of the tree's three branches. Applied row by row from each instrument's documentation, without the measured value, it becomes a test. |
| The exponent 8 for the Hubble tension is "the foundational axiom". | **Kept as what it says it is.** | The deposited copy declares it a postulate and not a derived count. A postulate chosen after the number it reproduces is one fitted parameter; it is honest to call it one. |
| The Hubble tension: 67.4 × (1 + (11/15)^8) = 73.04 against 73.0. | **Kept as arithmetic; open as meaning.** [B6] | The exponent 8 is that row's best fit. |
| An "irrational base" 0.73336, agreeing between two measurements to 1.4 parts per million and 30 parts per million from 11/15. | **Withdrawn.** [B5] | Both inputs have two significant figures. Rounding alone moves the result by 2,755 parts per million. |
| G's uncertainty expansion factor is exactly 5/2. The Ising exponent is (4/7)^2 to 0.03%. | **Bounded.** | Each is one expression among many with that value. The second is exact arithmetic beside a measured exponent; no map from that model to the code is given. |
| Prediction registered 18 March 2026: the late-time integrated Sachs–Wolfe signal is enhanced by 2.4% at low redshift, falling to 0.4%, positive in every bin. | **Kept as the registered prediction; outcome: untested.** [B7] | The measurement the first version ran gives, in five bins, +0.21, −0.04, −0.12, −0.05 and −0.02 of its own errors. It neither confirms nor refutes: a change of a few percent cannot be seen in a signal that is itself a fifth of its own error. |
| A later "signed" model predicts the first bin positive and the rest negative, "confirmed" by the data. | **Withdrawn.** [B7-twin] | The deposited copy carries both this and the registered all-positive enhancement as predictions, and its abstract leads with this one. It was written after the signs were seen; its own file says so. Signs of values that far inside their errors carry no information. That file also did not run: an unfinished line stopped it. |
| The seven positions map to seven brain networks and seven universal question words. | **Open.** | Stated as the first version's own third level ("proposed"). No test is given. |

## What the deposited copy had already changed

Between the 25-page copy and the deposited one the author had already: frozen
the decision tree and stated falsification criteria (a significantly positive
signal at redshift 0.7 and above would refute the sign-flip reading; a low-
redshift amplitude far from +2.4% would refute the mechanism); renamed the
nineteen a training set; softened two of the nine readings (the matrix "acts
as" a Laplacian and is "hypothesized" to generate the continuous one; the
check equation is "the discrete informational analogue" of the field
equation, no longer "structurally identical"); and replaced the appendix's
first test with the permutation test. Each of those moves is in the direction
this page takes further.

## The files

| the first version had | now |
| :--- | :--- |
| A paper carrying a personal name on its first page | not carried into this repository; the corrected text is in this repository's pages |
| `experiment_corrected.py`, with the row-scoring fault and an uninformative test | replaced by section B of `verify_rubicon.py` |
| `rubicon_physics_derivation.py`, which needed a third-party package and printed several results as text | replaced by section A of `verify_rubicon.py`, standard library only, every result computed |
| `isw_prediction.py` | reproduces the five registered bin integrals. The current report gives the sample counts and explains how the baseline weights each bin. The [original script and numerical comparison](CHECKED.md#what-the-registered-redshift-expression-actually-implies) preserve the registration. |
| `run_isw_test_v10_signed.py`, which did not run | not carried; its five measured values are in `verify_rubicon.py` [B7] |
| The paper's appendix, which printed a different version of the first script and repeated blocks of the third out of order | not carried |

## Pillar-6 rebuild (December 2026: Horizon, Crossing & Governance)

Without altering any March 2026 audit verdict above, the repository was expanded into a four-layer structure separating verified arithmetic, empirical context, conceptual framing, and ethical governance:

- **Verifier hardening (`verify_rubicon.py`, `.github/workflows/verify.yml`, `CHECKED.md`):** Added an explicit `-O` / `PYTHONOPTIMIZE` refusal guard (verified in CI so stripped-assertion runs exit non-zero) and replaced internal shorthand with universal publication terminology (`projected image`, `section lift`, `retained kernel residual`) across all 38 assertions and failing twins.
- **Horizon & bowled-evert lens (`HORIZON_AND_EVERSION.md`):** Separated Tier 1 exact arithmetic and `[7,4,3]` → `[8,4,4]` horizon geometry (`70 = 56 + 14` subset split, carry seam, fiber inversion), Tier 2 measured multi-station space-tracking reductions (with explicit provenance boundary noting that reduced heliosphere tables are not bundled here), and Tier 3 non-deductive conceptual framing.
- **Ethics, non-misuse & public-commons artifacts (`ETHICAL_USE.md`, `NOTICE`, `ACCESSIBILITY.md`, `ACKNOWLEDGMENTS.md`):** Established the four-level epistemic separation keeping human values strictly outside the code, the `d <= 1` vs. `d >= 2` external-oversight governance boundary, five explicit misapplication refusals, future AI/crypto/commons concerns, Unlicense-aligned defensive public prior-art disclosure, accessibility commitments, and accountable lineage acknowledgments.
- **Ecosystem routing (`README.md`):** Updated sibling links to `exact-residuals`, `kernels`, `prismatic-lens`, and `riemann-masullo`, while listing staged/forthcoming repositories (`relational-distinction`, `axioms`, `dossiers`) accurately without broken public links.

## One code in the sibling repositories' chart (`2026-12-10`)

- **`verify_rubicon.py` [C4, C4-twin]:** the first version's check matrix and the chart in which `kernels`, `axioms`, `prismatic-lens` and `dossiers` write the same code are now stated as one code: each bit moved to the position its syndrome names makes the two syndromes equal on 128 of 128 words (16 without the move). Nothing above changes; the count of statements is 40.
- **Routing (`README.md`):** `axioms` and `dossiers` are public and are linked; `collatz` and `notes` are added; `riemann-masullo` is described as the outside formalization it is, not as a branch of this work; the monograph `relational-distinction` stays named as a private pre-release.
