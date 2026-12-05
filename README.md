# The Rubicon

A reading returns part of what it reads. The part it leaves out is not a mistake of the reading; it is a remainder, and it has a shape. This repository holds the verified, simplified form of the Rubicon line: the `[7,4,3]` / `[8,4,4]` exact-code core, its XOR-conservative syndrome routing and split-exact decomposition, the carrier-bias boundary that separated its mathematics from its March 2026 physical-constant drafts, and pointers to the independent repositories where each matured branch now lives.

```bash
python3 verify_rubicon.py
```

One file, standard library only. It asserts 38 statements (sections A, B, and C) and exits non-zero if any breaks. Every core claim is paired with a failing twin: the nearest case in which the statement is false, which must fail.

## What this repository is

The March 2026 pre-publication drafts of *The Rubicon* ([Zenodo concept](https://doi.org/10.5281/zenodo.19129769), 20 pages in deposited v5) mixed three distinct kinds of statement on one surface:

1. **Exact finite-code structure.** The binary `[7,4,3]` Hamming code (16 words among 128, minimum distance 3, 168 automorphisms, Fano incidence, 14-triangle closed surface) and its self-dual `[8,4,4]` extension.
2. **Physical readings of those facts.** Calling a check count an action principle, a matrix a Laplacian, or bit positions spacetime coordinates without a declared map and inverse.
3. **Numerical constant matches.** Matching nineteen published measurements to powers of code ratios (`4/7`, `11/15`, etc.) without carrying the shared scene or a frozen held-out test.

Over the months following March 2026, the line separated these layers itself (the 9 March *Definitive* revision, June 2026 routing-conservation and audit boundaries, October 2026 relational-form proofs, and November–December 2026 exact-calculus repositories). This repository states what survived in exact arithmetic, corrects the March record honestly ([`CHANGES.md`](CHANGES.md)), and routes each matured branch to its own repository.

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
| two flips never do | 336 of 336 land on a different word | A4-twin |
| 168 symmetries | counted among all 5,040 permutations | A5 |
| self-dual at length 8 | `[7,4,3]` has an 8-word dual; adding overall parity gives self-dual `[8,4,4]` | A7, A7-repair |
| 7 lines, 14 triangles | Fano plane `PG(2,2)` and its two-plane 14-triangle closed surface (`7 − 21 + 14 = 0`) | A12, A13 |

### 2. What the line developed after March 2026 (Section C)

| | what holds | tag |
| :--- | :--- | :--- |
| XOR-conservative routing (`RX_EDGE_OUT`) | routing each off-codeword slot to the channel named by its syndrome conserves the total XOR fold identically (`0%` loss) across canonical and control orientations | C1, C1-twin |
| Split-exact `[8,4,4]` cleave (`FOR / AFT / UN`) | every 8-bit word decomposes as `x = AFT ^ UN` with `q(AFT) = FOR` and `UN` in the code (16 codewords, 128 single-bit, 112 detected 2-bit unroutable states such as `0x6f` tied across 4 codewords) | C2, C2-twin |
| Carrier-bias separation | flipping bit 0 (shift 1) and bit 6 (shift 64) are both Hamming distance 1; unordered parity carriers cannot directly represent ordered physical magnitudes without a declared map and inverse | C3, C3-twin |

## What was corrected and bounded from the March 2026 paper

- **Three code corrections:** `[7,4,3]` is not self-dual (`[8,4,4]` is, [A7]); `H^T H` over the integers does not have the code as its nullspace ([A9]); `[7,4,3]` embeds in `[15,11,3]` by holding eight positions at zero, not by leaving a check unread ([A14]).
- **Two structural bounds:** `192` is the syndrome-weight sum of any three independent binary checks ([A8]); `GL(3,2)` acts transitively on all seven positions, so no single column is singled out by the code ([A10]).
- **Carrier bias and the March measurements:** placing ordered physical magnitudes onto an unordered parity carrier without a declared cross-carrier map and inverse is the carrier-bias fault ([C3]). The March `p < 0.00001`, `9.3 sigma`, and post-hoc sign-flip claims are withdrawn. Standalone isolated-row floating-point null tests (`B2–B5`, `B7-twin`) are likewise held as non-verdicts because they drop the exact identities binding the rows together.
- **Registered ISW prediction (`isw_prediction.py`):** registered 18 March 2026 (positive late-time ISW enhancement across all bins). The five March bins sit at `+0.21, −0.04, −0.12, −0.05, −0.02` of their own errors (`chi^2 = 0.062` against null), which neither confirms nor refutes the prediction ([B7]).

## Where the matured branches now live

Rather than packing unrelated claims under one roof, each branch of the work now ships independently at its own mathematical footing under `TheCosmicPattern`:

- **Exact four-face relation calculus & carrier-bias law:** [`relative-perspectives`](https://github.com/TheCosmicPattern/relative-perspectives) (PRCT: zero-dependency exact integer/rational calculus + Lean 4 kernel).
- **Cyclotomic digit channels & `142857`:** [`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens).
- **Single-header C99 BF16 kernels, exact dot products & SECDED:** [`kernels`](https://github.com/TheCosmicPattern/kernels).
- **Exact arithmetic & standalone notes:** staged under `axioms`, `dossiers`, and `notes` (including the supernova host-mass Frisch–Waugh–Lovell methodology separated cleanly from any code theory).

## Files

| | |
| :--- | :--- |
| [`verify_rubicon.py`](verify_rubicon.py) | 38 exact statements and failing twins covering Sections A, B, and C |
| [`CHANGES.md`](CHANGES.md) | the March 2026 paper, statement by statement: kept, corrected, bounded, open, withdrawn |
| [`CHECKED.md`](CHECKED.md) | what was run, what was verified by hand, and what remains open |
| [`isw_prediction.py`](isw_prediction.py) | the prediction of 18 March 2026, unchanged as registered |

## Licence and how this was made

Public domain ([Unlicense](LICENSE)), as the first repository was.

The observation and the first version are the author's. This version's code and pages were written with an AI coding assistant under the author's direction and checked by running and by hand as recorded in `CHECKED.md`; the author is solely responsible for the content.
