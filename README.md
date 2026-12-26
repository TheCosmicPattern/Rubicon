# Rubicon — `[7,4,3]` / `[8,4,4]` Exact Codes, Chart Interoperability & Epistemic Boundaries

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Changing participants](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants) › **`Rubicon`** · [`CHECKED.md`](CHECKED.md) · [`CHANGES.md`](CHANGES.md) · [`HORIZON_AND_EVERSION.md`](HORIZON_AND_EVERSION.md) · [`ETHICAL_USE.md`](ETHICAL_USE.md) · Peers: [`kernels`](https://github.com/TheCosmicPattern/kernels) · [`p-vs-np`](https://github.com/TheCosmicPattern/p-vs-np) · [`axioms`](https://github.com/TheCosmicPattern/axioms) · [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) · [`dossiers`](https://github.com/TheCosmicPattern/dossiers)

**Two descriptions of the same `[7,4,3]` Hamming code agree on only `16/128` inputs when their bit positions are conflated — carrying the explicit position map restores `128/128`.** Exact finite-code experiments in positional Hamming codes, parity, numerical magnitude, and chart transformations: a codeword, its address, and the magnitude assigned to that address are distinct readings. Changing the chart exposes which agreements depend on position and which persist under transport; the code is an attained packing, not a universal carrier. Separates what stands in exact finite arithmetic (`verify_rubicon.py`, `CHECKED.md`) strictly apart from physical interpretation (`HORIZON_AND_EVERSION.md`), human governance (`ETHICAL_USE.md`), and statement-by-statement March 2026 corrections (`CHANGES.md`).

---

### What if the code stays the same and the rule changes?

There are 28 ways to choose three independent check positions among seven. Each choice fills those positions from the remaining four and gives the same sixteen codewords. Even seeing every codeword leaves all 28 choices open. Change a record, let the rule recompute its three positions, and observe the whole response. Three independent syndrome probes identify the rule. Two can fail even when the second depends on the first answer. [Proof for arbitrary check matrices](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-coordinates-were-computed) · [C5 and its failing twin](verify_rubicon.py).

### What does a previous answer buy?

Watch just **one position** of the correction per incident. The same unknown basis is used throughout. Start each experiment from a completed record. Toggle position 1 and ask whether the rule corrects position 1. If yes, toggle 2 next and watch 1. If no, toggle 2 next and watch 2. Continuing this way, **five binary answers always suffice**. Four cannot name 28 alternatives. [C6](verify_rubicon.py) prints the whole tree and replays every leaf. At each node the first number is the toggled position, the second a bit mask with position 1 in the low bit. The children follow in order 0, 1. Leaves encode the computed positions by the same mask.

Commit to all questions before the first answer and **six are necessary**, even allowing an arbitrary parity of correction bits per question. Six suffice by toggling each position from 1 through 6 and watching that position. A yes means precisely that it belongs to the basis. Its unit correction is then the unique solution supported there. Three positions must belong, so the seventh is determined.

Here is the finite lower-bound proof by exhaustion. Each change has one of seven nonzero syndromes or gives no information. Pair each with all 128 parity masks and identify complementary splits. Exactly 105 nonconstant partitions remain. A fixed experiment refines *every* current class by the same partition. C6 tries partitions in increasing index order since fixed refinements commute and repetitions add nothing. A class larger than $2^k$ cannot be separated in $k$ remaining bits. No five partitions reach singletons. The adaptive experiment instead selects the next partition separately inside each attained class. The first answer changes the operation that follows. [Return to the general comparison](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#what-does-a-previous-answer-change).

## Outstanding Findings

Every finite-code statement below is verified with failing twins by `python3 -I verify_rubicon.py` (Python stdlib only, refuses `-O`); finite codes establish finite relations only — physical and ethical applications require their own grounds:

| Finding | Bottom-Line Verified Result | Verification & Synergy | Source |
|---|---|---|---|
| **Chart Reconciliation (`16/128 → 128/128`)** | Reconciles MSB-first check matrices with the positional chart (`bit j → position j + 1`) shared by [`kernels`](https://github.com/TheCosmicPattern/kernels) (`epoch_stream.h`), [`axioms`](https://github.com/TheCosmicPattern/axioms) (`hamming743_decode`), [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens) (`0x55, 0x66, 0x78`), and [`dossiers`](https://github.com/TheCosmicPattern/dossiers), raising agreement from `16/128` to **`128/128`**. | Exact check `C4` + `C4-twin` | [`verify_rubicon.py`](verify_rubicon.py) · [`CHECKED.md`](CHECKED.md) |
| **Threefold Variance Separation & Syndrome Calibration** | Equal check-weight totals coexist with a **threefold difference in failure-count variance** (neither moment alone supplies check rank), and complete syndrome probability distributions recover erased character readings and retained fault-rate products — directly informing [memory fault calibration in `kernels`](https://github.com/TheCosmicPattern/kernels/blob/main/docs/bf16_secded_inplace.md#what-recorded-fault-syndromes-can-calibrate) and [weighted witness counts in `p-vs-np`](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#retain-the-simultaneous-accepted-witnesses-in-an-affine-contraction). | Exact affine moment derivation + independence hypotheses | [`CHECKED.md`](CHECKED.md#what-the-weight-of-the-check-reading-identifies) · [`CHECKED.md`](CHECKED.md#what-the-complete-syndrome-distribution-identifies-about-independent-faults) |
| **Carrier-Bias Separation (`1` vs. `64`)** | Flipping bit `0` (shift `1`) and bit `6` (shift `64`) both have Hamming distance `1` — proving why unordered parity carriers cannot encode ordered physical magnitudes without a declared cross-carrier map and inverse (confirmed empirically on `SmolLM2-135M` in [`kernels/POSTMORTEM.md`](https://github.com/TheCosmicPattern/kernels/blob/main/docs/POSTMORTEM.md)). | Exact check `C3` + `C3-twin` | [`CHANGES.md`](CHANGES.md) |
| **Zero-Loss Routing, Split-Exact `[8,4,4]` & Binary/Hex Plane-A Trap** | Syndrome-indexed routing (`RX_EDGE_OUT`) conserves total XOR fold with **`0%` loss**, every 8-bit word splits uniquely as `section_lift ^ retained_kernel_residual` (`16` codewords, `128` single-bit, `112` detected 2-bit horizon states such as `0x6f` tied across `4` codewords), and `168` symmetries act transitively on all `7` positions (`14`-triangle closed Fano surface). Reciprocal `[7,4,3]` Fano planes $A = \{1, 2, 4\}$ (`0b1011`) and $B = \{3, 5, 6\}$ (`0b1101`) meet only at `{0, 127}` (`42 = 21 + 21` Frobenius split): every power-of-two radix ($2^k \bmod 7 \in A$) stays trapped on Plane $A$, while decimal $10 \equiv 3 \pmod 7$ swaps $A \leftrightarrow B$ every step — and **Mask 61** places $100\%$ of state in carries $c = (2,\dots,2)$ behind visible zero $d_{\mathrm{vis}} = (0,\dots,0)$. | Exhaustive exact checks `A1–A13`, `C1–C2` + Lean 4 (`binary_power_radices_trapped_on_plane_A_vs_decimal_exchange`, `mask61_visible_zero_full_carry_and_five_component_involution`) | [`verify_rubicon.py`](verify_rubicon.py) · [`ETHICAL_USE.md`](ETHICAL_USE.md) |

```bash
python3 -I verify_rubicon.py    # stdlib only; each named check reports pass/fail and exits non-zero on failure
```

```text
  ok  [C3]      flipping bit 0 (shift 1) and bit 6 (shift 64) are both Hamming distance 1; unordered parity carriers cannot directly represent ordered magnitudes
  ok  [C3-twin] twin: an ordered integer carrier separates bit 0 from bit 6 by a factor of 64 where Hamming distance sees zero difference
  ok  [C4]      moving each bit to the position its syndrome names turns this syndrome into the positional one on 128/128 words
  ok  [C4-twin] twin: read as the same integers without the move, the two syndromes agree on 16/128 words (112/128 differ)
```

> **Inspect directly:** [`verify_rubicon.py`](verify_rubicon.py) (`A0–A14`, `B1–B7`, `C1–C6`, `D1–D2` with failing twins) · [`CHECKED.md`](CHECKED.md) · [`CHANGES.md`](CHANGES.md)

---

<a id="files"></a>

## Four Epistemic Layers

| Layer | Files | Epistemic scope |
| :--- | :--- | :--- |
| **1. Minimal Verified Core** | [`verify_rubicon.py`](verify_rubicon.py), [`CHECKED.md`](CHECKED.md) | **Tier 1 (Exact arithmetic):** Named checks and failing twins covering `[7,4,3]` / `[8,4,4]`, XOR-conservative syndrome routing, split-exact decomposition, carrier-bias separation, sibling chart reconciliation, and `-O` / `PYTHONOPTIMIZE` refusal. |
| **2. Horizon & Bowled-Evert Lens** | [`HORIZON_AND_EVERSION.md`](HORIZON_AND_EVERSION.md) | **Tiers 1–3 separated:** exact carry/fiber/horizon geometry (Tier 1), measured multi-station space-tracking reductions (Tier 2), and non-deductive conceptual synthesis of extended-sphere vs. bowled-evert lensing (Tier 3). |
| **3. Ethics, Non-Misuse & Commons Charter** | [`ETHICAL_USE.md`](ETHICAL_USE.md), [`NOTICE`](NOTICE), [`ACCESSIBILITY.md`](ACCESSIBILITY.md), [`ACKNOWLEDGMENTS.md`](ACKNOWLEDGMENTS.md) | **Tier 4 (Human values & governance — strictly outside the code):** four-level epistemic separation, `d <= 1` vs. `d >= 2` external-oversight boundary, five explicit misapplications to refuse, future AI/crypto/commons concerns, defensive public prior art, accessibility, and lineage. |
| **4. Errata & Ecosystem Routing** | [`CHANGES.md`](CHANGES.md), [`isw_prediction.py`](isw_prediction.py) | Revision history and errata ([`CHANGES.md`](CHANGES.md)), the registered 18 March 2026 ISW model expression, and links to sibling repositories. |

---

## What Stands in Exact Arithmetic (`verify_rubicon.py`)

### 1. The `[7,4,3]` and `[8,4,4]` Code (Section A)

```text
0000000   0100101   1000110   1100011
0001111   0101010   1001001   1101100
0010011   0110110   1010101   1110000
0011100   0111001   1011010   1111111
```

| Count / Property | What holds | Tag |
| :--- | :--- | :--- |
| 16 of 128 | Words passing all three checks | `A1` |
| At least 3 apart | And the XOR of any two codewords is a codeword | `A2` |
| 16 groups of 8 | Every word is within one flip of exactly one codeword | `A3` |
| One flip returns | `112` of `112` | `A4` |
| Two flips under 1-error decoding | All `336` source-and-flip trials decode to another codeword (`112` distinct received words, `3` sources each) | `A4-twin` |
| 168 symmetries | Counted exhaustively among all `5,040` permutations | `A5` |
| Self-dual at length 8 | `[7,4,3]` has an 8-word dual; adding overall parity gives self-dual `[8,4,4]` | `A7`, `A7-repair` |
| 7 lines, 14 triangles | Fano plane `PG(2,2)` and its two-plane 14-triangle closed surface (`7 − 21 + 14 = 0`) | `A12`, `A13` |

### 2. Routing, Split-Exact, Carrier-Bias, and Chart Checks (Section C)

| Check | Exact Contract Tested | Tag |
| :--- | :--- | :--- |
| **XOR-conservative routing (`RX_EDGE_OUT`)** | Routes each off-codeword slot to its syndrome channel with `0%` XOR-fold loss across canonical and control orientations | `C1`, `C1-twin` |
| **Split-exact `[8,4,4]` decomposition** | Unique `x = section_lift ^ retained_kernel_residual` with `q(section_lift) = projected_image` (`0x6f` tied across `4` codewords) | `C2`, `C2-twin` |
| **Carrier-bias separation** | Bit `0` (`±1`) vs. bit `6` (`±64`) both sit at Hamming distance `1`, blocking unmapped magnitude encoding | `C3`, `C3-twin` |
| **One code, two charts** | MSB-first syndromes `1, 2, 4, 7, 3, 5, 6` map via bit-to-syndrome relocation onto positional chart (`bit j → position j + 1`) across all `128` words | `C4`, `C4-twin` |

---

## Structural Boundaries & Registered ISW Model

- **Code boundaries:** `[7,4,3]` has an 8-word dual and is not self-dual (`[8,4,4]` is self-dual, `A7`); over ordinary integers `H^T H` does not have the code as its nullspace (`A9`); embedding `[7,4,3]` inside `[15,11,3]` requires holding eight top-bit positions at zero rather than leaving the top check unread (`A14`); the syndrome-weight sum `192` holds for any three nonzero binary checks (`A8`); and `GL(3,2)` acts transitively on all seven positions (`A10`), so no column is distinguished by the code alone.
- **Carrier-bias and isolated-row boundary:** Placing ordered physical magnitudes onto an unordered parity carrier without a declared cross-carrier map and inverse violates carrier structure (`C3`). Standalone isolated-row floating-point null tests (`B2–B5`, `B7-twin`) are non-verdicts because they drop the shared relations binding the rows together. Full revision errata live in [`CHANGES.md`](CHANGES.md).
- **Registered ISW expression (`isw_prediction.py`):** Registered 18 March 2026 (positive late-time ISW enhancement across all bins). The five reported bins sit at `+0.21, −0.04, −0.12, −0.05, −0.02` of their quoted errors (sum of squared standardized amplitudes `0.062`, `B7`). Testing across bins requires their covariance and survey response. The [analytic profile](CHECKED.md#what-the-registered-redshift-expression-actually-implies) decreases through those bins and has a mathematical minimum near `z = 21.247`, which is not a validated physical prediction.

---

## Where the Matured Branches Now Live

These sibling investigations use their own definitions and evidence while sharing the reconciled finite-code chart:

- **Exact residual calculus & carrier-bias law:** [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals)
- **Single-header C99 BF16 kernels, exact dot products & SECDED:** [`kernels`](https://github.com/TheCosmicPattern/kernels)
- **Cyclotomic digit channels & `142857`:** [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens)
- **First-principles base-free relational grammar:** [`axioms`](https://github.com/TheCosmicPattern/axioms)
- **Applied demonstrators (standalone scripts):** [`dossiers`](https://github.com/TheCosmicPattern/dossiers)
- **Discrete dynamics & standalone letters:** [`collatz`](https://github.com/TheCosmicPattern/collatz) · [`notes`](https://github.com/TheCosmicPattern/notes)
- **External Lean 4 formalization fork:** [`riemann-masullo`](https://github.com/TheCosmicPattern/riemann-masullo)
- **Unified monograph (bare-`Init` Lean 4 core across `16/16` repos):** [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) ([`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md))
- **Not yet public:** a Frisch–Waugh–Lovell note on the supernova host-mass step, kept separate from finite-code claims.

## Licence and How This Was Made

Public domain ([Unlicense](LICENSE)), with defensive public prior-art disclosure in [`NOTICE`](NOTICE).

The observation and the first version are the author's. This version's code and pages were written with an AI coding assistant under the author's direction and checked by running and by hand as recorded in [`CHECKED.md`](CHECKED.md); the author is solely responsible for the content.

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
