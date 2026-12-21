# Rubicon — `[7,4,3]` / `[8,4,4]` Exact Codes, Chart Interoperability & Epistemic Boundaries

**Two descriptions of the exact same `[7,4,3]` Hamming code agree on only `16` of `128` words when bit positions are conflated — carry the explicit position map and they agree on all `128/128`. Meanwhile, three parity checks can fail at the exact same rate while their failure-count variance differs threefold.** This repository isolates what holds unconditionally in exact finite arithmetic (`verify_rubicon.py`), records transparent statement-by-statement corrections to the March 2026 drafts (`CHANGES.md`), and cleanly separates finite-code theorems from physical interpretation (`HORIZON_AND_EVERSION.md`) and human governance (`ETHICAL_USE.md`).

## Headline Findings

Every finite-code statement below is verified with failing twins by `python3 -I verify_rubicon.py` (stdlib only, refuses `-O`):

| Finding | Bottom-Line Result | Verification | Source |
|---|---|---|---|
| **Chart Reconciliation (`16/128 → 128/128`)** | Reconciles MSB-first check matrices with the positional chart (`bit j → position j + 1`) used across `kernels`, `axioms`, `prismatic-lens`, and `dossiers`, turning `16/128` raw overlap into **`128/128` exact agreement**. | Exact check `C4` + failing twin `C4-twin` | [`verify_rubicon.py`](verify_rubicon.py) · [`CHECKED.md`](CHECKED.md) |
| **Threefold Variance Separation & Syndrome Calibration** | Equal check-weight totals coexist with a **threefold difference in failure-count variance**, and complete syndrome probability distributions recover erased character readings and retained fault-rate products even when individual fault rates remain indistinguishable. | Exact moment derivation + memory/SAT links | [`CHECKED.md`](CHECKED.md#what-the-weight-of-the-check-reading-identifies) · [`CHECKED.md`](CHECKED.md#what-the-complete-syndrome-distribution-identifies-about-independent-faults) |
| **Carrier-Bias Separation (`1` vs. `64`)** | Flipping bit `0` (magnitude `1`) and bit `6` (magnitude `64`) both have Hamming distance `1` — proving why unordered parity carriers cannot represent ordered physical magnitudes without a declared cross-carrier map and inverse. | Exact check `C3` + `C3-twin` | [`CHANGES.md`](CHANGES.md) |
| **Zero-Loss Routing & Split-Exact `[8,4,4]`** | Syndrome-indexed routing (`RX_EDGE_OUT`) conserves total XOR fold with **`0%` loss**, and every 8-bit word splits uniquely as `section_lift ^ retained_kernel_residual` (`16` codewords, `128` single-bit, `112` detected 2-bit horizon states), while `168` symmetries act transitively on all `7` positions (`14`-triangle closed Fano surface). | Exhaustive exact checks `A1–A13`, `C1–C2` | [`verify_rubicon.py`](verify_rubicon.py) · [`ETHICAL_USE.md`](ETHICAL_USE.md) |

A complete collection of syndrome probabilities can [discern erased character readings and retained fault-rate products](CHECKED.md#what-the-complete-syndrome-distribution-identifies-about-independent-faults), even when individual fault rates remain indistinguishable. This is useful in [memory fault calibration](https://github.com/TheCosmicPattern/kernels/blob/main/docs/bf16_secded_inplace.md#what-recorded-fault-syndromes-can-calibrate) and [weighted Boolean witness counts](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#retain-the-simultaneous-accepted-witnesses-in-an-affine-contraction) under their actual independence hypotheses.

The same check-weight total can coexist with a threefold change in variance: [derive the affine check-weight moments](CHECKED.md#what-the-weight-of-the-check-reading-identifies) from the actual repeated or opposed restricted checks. Neither moment alone supplies the check rank.

The verifier includes the `C4` chart witness and its failing twin, alongside the `C3` magnitude distinction. The [exact core](CHECKED.md), [physical interpretations](HORIZON_AND_EVERSION.md), [human governance](ETHICAL_USE.md), and [March corrections](CHANGES.md) retain their separate evidence. A finite code proves the stated finite relations; its physical and ethical applications require their own grounds.

```bash
python3 -I verify_rubicon.py
```

Standard library only. Each named check reports its outcome; any failure exits non-zero.

<a id="files"></a>

## Four layers

| Layer | Files | Epistemic scope |
| :--- | :--- | :--- |
| **1. Minimal Verified Core** | [`verify_rubicon.py`](verify_rubicon.py), [`CHECKED.md`](CHECKED.md) | **Tier 1 (Exact arithmetic):** Named checks and failing twins covering `[7,4,3]` / `[8,4,4]`, XOR-conservative syndrome routing, split-exact decomposition, carrier-bias separation, the code carried into the sibling repositories' chart, and `-O` / `PYTHONOPTIMIZE` refusal. |
| **2. Horizon & Bowled-Evert Lens** | [`HORIZON_AND_EVERSION.md`](HORIZON_AND_EVERSION.md) | **Tiers 1–3 separated:** exact carry/fiber/horizon geometry (Tier 1), measured multi-station space-tracking reductions (Tier 2), and non-deductive conceptual synthesis of extended-sphere vs. bowled-evert lensing (Tier 3). |
| **3. Ethics, Non-Misuse & Commons Charter** | [`ETHICAL_USE.md`](ETHICAL_USE.md), [`NOTICE`](NOTICE), [`ACCESSIBILITY.md`](ACCESSIBILITY.md), [`ACKNOWLEDGMENTS.md`](ACKNOWLEDGMENTS.md) | **Tier 4 (Human values & governance — strictly outside the code):** four-level epistemic separation, `d <= 1` vs. `d >= 2` external-oversight boundary, five explicit misapplications to refuse, future AI/crypto/commons concerns, defensive public prior art, accessibility, and lineage. |
| **4. March 2026 Errata & Ecosystem Routing** | [`CHANGES.md`](CHANGES.md), [`isw_prediction.py`](isw_prediction.py) | Statement-by-statement record of the March 2026 paper (kept, corrected, bounded, open, withdrawn), the unchanged 18 March 2026 registered ISW prediction, and routing to matured sibling repositories. |

## What this repository corrects

The March 2026 pre-publication drafts of *The Rubicon* ([Zenodo concept](https://doi.org/10.5281/zenodo.19129769), 20 pages in deposited v5) mixed three distinct kinds of statement on one surface:

1. **Exact finite-code structure.** The binary `[7,4,3]` Hamming code (16 words among 128, minimum distance 3, 168 automorphisms, Fano incidence, 14-triangle closed surface) and its self-dual `[8,4,4]` extension.
2. **Physical readings of those facts.** Calling a check count an action principle, a matrix a Laplacian, or bit positions spacetime coordinates without a declared map and inverse.
3. **Numerical constant matches.** Matching nineteen published measurements to powers of code ratios (`4/7`, `11/15`, etc.) without carrying the shared scene or a frozen held-out test.

Over the months following March 2026, the line separated these layers itself. This repository states what survived in exact arithmetic, documents the horizon and governance boundary without overclaiming mathematical proof of physics or ethics, corrects the March record honestly ([`CHANGES.md`](CHANGES.md)), and routes each matured branch to its own repository.

## What stands in exact arithmetic (`verify_rubicon.py`)

### 1. The `[7,4,3]` and `[8,4,4]` code (Section A)

```text
0000000   0100101   1000110   1100011
0001111   0101010   1001001   1101100
0010011   0110110   1010101   1110000
0011100   0111001   1011010   1111111
```

| | what holds | tag |
| :--- | :--- | :--- |
| 16 of 128 | the words that pass all three checks | A1 |
| at least 3 apart | and the XOR of two is another | A2 |
| 16 groups of 8 | every word is within one flip of exactly one of the sixteen | A3 |
| one flip returns | 112 of 112 | A4 |
| two flips under one-error decoding | all 336 source-and-flip trials decode to another codeword. They produce 112 distinct received words, each from three possible sources | A4-twin |
| 168 symmetries | counted among all 5,040 permutations | A5 |
| self-dual at length 8 | `[7,4,3]` has an 8-word dual; adding overall parity gives self-dual `[8,4,4]` | A7, A7-repair |
| 7 lines, 14 triangles | Fano plane `PG(2,2)` and its two-plane 14-triangle closed surface (`7 − 21 + 14 = 0`) | A12, A13 |

### 2. Post-March synthesis (Section C)

| | what holds | tag |
| :--- | :--- | :--- |
| XOR-conservative routing (`RX_EDGE_OUT`) | routing each off-codeword slot to the channel named by its syndrome conserves the total XOR fold identically (`0%` loss) across canonical and control orientations | C1, C1-twin |
| Split-exact `[8,4,4]` decomposition | every 8-bit word decomposes as `x = section_lift ^ retained_kernel_residual` with `q(section_lift) = projected_image` and `retained_kernel_residual` in the code (16 codewords, 128 single-bit, 112 detected 2-bit horizon states such as `0x6f` tied across 4 codewords) | C2, C2-twin |
| Carrier-bias separation | flipping bit 0 (shift 1) and bit 6 (shift 64) are both Hamming distance 1; unordered parity carriers cannot directly represent ordered physical magnitudes without a declared map and inverse | C3, C3-twin |
| One code, two charts | this page's check matrix reads a 7-bit integer most significant bit first, so its bits 0 to 6 carry the syndromes `1, 2, 4, 7, 3, 5, 6`. Moving each bit to the position its syndrome names turns this syndrome into the positional one (bit `j` is position `j + 1`, the syndrome is the XOR of the positions set) on 128 of 128 words. That positional chart is the one [`kernels`](https://github.com/TheCosmicPattern/kernels) (`epoch_stream.h`), [`axioms`](https://github.com/TheCosmicPattern/axioms) (`hamming743_decode`), [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) (masks `0x55, 0x66, 0x78`) and [`dossiers`](https://github.com/TheCosmicPattern/dossiers) (its workspace chart) use. Read as the same integers without the move, the two syndromes agree on only 16 of 128 words | C4, C4-twin |

## What was corrected and bounded from the March 2026 paper

- **Three code corrections:** `[7,4,3]` is not self-dual (`[8,4,4]` is, [A7]); `H^T H` over the integers does not have the code as its nullspace ([A9]); `[7,4,3]` embeds in `[15,11,3]` by holding eight positions at zero, not by leaving a check unread ([A14]).
- **Two structural bounds:** `192` is the syndrome-weight sum of any three nonzero binary checks, even repeated ones ([A8]); `GL(3,2)` acts transitively on all seven positions, so no single column is singled out by the code ([A10]).
- **Carrier bias and the March measurements:** placing ordered physical magnitudes onto an unordered parity carrier without a declared cross-carrier map and inverse is the carrier-bias fault ([C3]). The March `p < 0.00001`, `9.3 sigma`, and post-hoc sign-flip claims are withdrawn. Standalone isolated-row floating-point null tests (`B2–B5`, `B7-twin`) are likewise held as non-verdicts because they drop the exact identities binding the rows together.
- **Registered ISW prediction (`isw_prediction.py`):** registered 18 March 2026 (positive late-time ISW enhancement across all bins). The five March bins sit at `+0.21, −0.04, −0.12, −0.05, −0.02` of their own errors. The sum of their squared standardized amplitudes is 0.062 using the unrounded readings ([B7]). Testing the predicted signal across bins requires their covariance and the survey response. The [analytic profile](CHECKED.md#what-the-registered-redshift-expression-actually-implies) decreases through those bins, but continued mathematically has a unique minimum near z = 21.247. The continuation is not a validated physical prediction at that redshift.

## Where the matured branches now live

These investigations use their own definitions and evidence, and retain meaningful relations with the finite code:

- **Exact residual calculus & carrier-bias law:** [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) (zero-dependency exact integer/rational verification library and formal Lean 4 kernel).
- **Single-header C99 BF16 kernels, exact dot products & SECDED:** [`kernels`](https://github.com/TheCosmicPattern/kernels).
- **Cyclotomic digit channels & `142857`:** [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens).
- **The exact section/residual library and its first-principles grammar:** [`axioms`](https://github.com/TheCosmicPattern/axioms).
- **Applied demonstrators, including the `[7,4,3]` charts reconciled:** [`dossiers`](https://github.com/TheCosmicPattern/dossiers).
- **The `3x+1` paper, written in the same retained-remainder terms:** [`collatz`](https://github.com/TheCosmicPattern/collatz); short standalone letters with their verifiers: [`notes`](https://github.com/TheCosmicPattern/notes).
- **An outside Lean 4 formalization this account follows and comments on:** [`riemann-masullo`](https://github.com/TheCosmicPattern/riemann-masullo), a fork whose history is its contributors'.
- **Unified monograph:** [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (self-standing monograph, seven standalone LaTeX extracts, and `147`-theorem Lean 4 kernel).
- **Not yet public:** a Frisch–Waugh–Lovell note on the supernova host-mass step, kept separate from the finite-code claims.

## Licence and how this was made

Public domain ([Unlicense](LICENSE)), with defensive public prior-art disclosure in [`NOTICE`](NOTICE).

The observation and the first version are the author's. This version's code and pages were written with an AI coding assistant under the author's direction and checked by running and by hand as recorded in [`CHECKED.md`](CHECKED.md); the author is solely responsible for the content.

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).
