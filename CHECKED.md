# What was checked, and how

Checked on `2026-12-06` (updated `2026-12-10` for `[C4, C4-twin]`), Python 3.9.6 (`python3 -I verify_rubicon.py`, `python3 -O verify_rubicon.py` refusal check, `PYTHONOPTIMIZE=1 python3 verify_rubicon.py` refusal check, and `python3 -I isw_prediction.py`). Each line is a claim, the command that produces it, and what was done beyond the command passing.

**Read whole.** The published version was read whole before anything here was written: all 25 pages of the copy in the first repository, its four scripts line by line, its licence and its three-line note, as a stranger gets them from the code host; and then the text of all 20 pages of the copy deposited on Zenodo (its figures were not looked at again), which changes what several lines here say. An earlier audit of the same paper, made in September 2026 and kept on a second branch of the first repository, was read after that; its counts for the argmin of the assignments, the screening probabilities, the rounding span and the null chi-squared were recomputed here independently and agree.

## The code

| claim | command | beyond the command |
| :--- | :--- | :--- |
| The sixteen words printed on the front page are the words that pass the three checks | `python3 verify_rubicon.py` [A0, A1] | The check matrix was compared, row by row, with the one printed on page 4 of the first version and with the one in its script: the same three rows. |
| At least 3 apart; 16 groups of 8; one flip returns, two never do | the same [A2, A3, A4] | `16 × 8 = 128`. `16 × 7 = 112` single flips. `16 × 21 = 336` double flips. A word two flips from a code word is not within one flip of it, so the one code word it is within one flip of (A3) is a different one. |
| 168 symmetries | the same [A5] | Counted by trying all 5040 orderings. The first version's script printed this number as text. |
| Not its own dual; the length-8 code is | the same [A7] | The dual of a code with 16 words of length 7 has `2^(7−4) = 8` words, so it cannot be the code. |
| 192 holds for any three independent checks | the same [A8] | Each check fails on exactly half of the 128 words: `3 × 64 = 192`. |
| The zero directions are not the code | the same [A9] | `1111111` is in the code (its weight is 7, and each check reads 4 positions, an even number); as ordinary numbers each row of the matrix sums to 4, not 0. |
| Every position can be moved to every other | the same [A10] | Follows from the group acting on the seven points of the plane of lines; computed, not argued. |
| 7 lines; a closed surface of 14 triangles, which are two planes | the same [A12, A13, A13-planes] | The 14 triangles are `{i, i+1, i+3}` and `{i, i+2, i+3}` modulo 7. `7 − 21 + 14 = 0`. Each seven is a plane because its differences 1, 2, 3 and their negatives cover every nonzero residue once. That the surface is a torus is Heawood's classical result, quoted. |
| The length-7 code inside the length-15 code | the same [A14, A14-twin] | Holding the eight top-bit positions at zero leaves the columns 1 to 7, rank 3 and 16 codewords. Leaving the top check unread instead leaves all 15 positions, rank 3 and 4096 words. Retaining all four checks on all 15 gives 2048. |

**Arbitrary retained positions and checks.** For a binary parity-check matrix $H$, let $S$ be the actual free positions, fix the other bits to $a$, and retain any collection of check rows $J$ with readings $b$. The relation is $H_{J,S}x=b-H_{J,S^c}a$. It admits nothing if the right side is outside the image; otherwise the exact fibre has $2^{|S|-\operatorname{rank}H_{J,S}}$ words, by rank–nullity. Any further linear target is determined on that fibre iff its row annihilates the restricted kernel. Thus holding a position zero, leaving a check unread, and supplying a check reading of zero are different operations even when some total count agrees. The finite code's actual incidence supplies the rank; neither the count of checked positions nor the count of check rows alone supplies it. This general algebraic proof extends the A14 comparison without treating the unused positions as absent from every scene.

## The measurements

**HELD, 2026-12-01 (author's review).** B2 to B5 and B7-twin judge each row on its own and score it against numbers drawn as independent, in floating point. That leaves out the scene the rows share (the base 11/15 carries both the mass step, B5, and the H0 tension, B6; the two H0 uncertainties belong to that tension; matter density and the baryon ratio share Omega_m), and it rounds each row before relating it, so the differences carried into every later comparison are rounding, not structure. These lines are a record of what was run, not verdicts. The arithmetic of B1, B1-fix, B6 and the five measured values of B7 stands. The corrections come from the line's own corrected state, with the scene carried exactly, not from these figures.

| claim | command | beyond the command |
| :--- | :--- | :--- |
| The nineteen rows, as the first version assigned them | the same [B1] | The 19 rows were transcribed from the first version's script and compared with its paper's appendix, which prints the same values. The measured values themselves were **not** checked against their sources. |
| The W to Z row was scored as exact | the same [B1-fix] | Read in the script: the branch for that row tests for the text `W/Z` in a field that does not contain it, and falls through to returning the measured value. `7/8 = 0.875`; `(0.8814 − 0.875)/0.8814 = 0.73%`. |
| Every assignment is the menu's best fit | the same [B2] | The menu is the first version's own, as the earlier copy's appendix lists it: its six bases and whole exponents from −80 to 80 (a negative exponent is the inverted base). |
| Meaningless numbers and the menu; the screening probabilities | the same [B3, B4] | Seeded, so the figures repeat exactly. The meaningless numbers are drawn evenly in logarithm between `1e-10` and `200`, the range the nineteen rows span. A different range changes the figures; the earlier audit reports the same conclusion with nearly the same figures (0.06, 0.26 and 0.75 for 25, 30 and 40); its program was not read here. |
| The eleventh root of the mass step | the same [B5] | `0.033 ± 0.010` is the published value the first version cites. `0.023^(1/11) = 0.7097`, `0.043^(1/11) = 0.7512`. |
| The five cross-correlations | the same [B7] | The five amplitudes and errors are the ones the first version's own script carried as its measured values. They were **not** remeasured: that needs about 50 GB of survey data. `0.207² + 0.040² + 0.121² + 0.046² + 0.025² = 0.062`. |

## Post-March synthesis (exact integer arithmetic)

| claim | command | beyond the command |
| :--- | :--- | :--- |
| Assertion-refusal guard under `-O` and `PYTHONOPTIMIZE` | `python3 -O verify_rubicon.py` and `PYTHONOPTIMIZE=1 python3 verify_rubicon.py` | Confirmed non-zero exit (`1`) with explicit refusal message on both invocations so stripped-assertion runs cannot masquerade as passes. |
| XOR-conservative syndrome routing (`RX_EDGE_OUT`) | `python3 -I verify_rubicon.py` [C1, C1-twin] | Verified across 43 sample 7-word bodies under canonical routing and 3 control orientation bijections; twin flips 1 bit in channel 0 and breaks conservation. |
| Split-exact `[8,4,4]` decomposition (projected image, section lift, retained kernel residual) | the same [C2, C2-twin] | Exhaustive over all 256 8-bit words: `q(section_lift) == projected_image`, `section_lift ^ retained_kernel_residual == x`, `retained_kernel_residual` in the extended code; exact distance partition `16 + 128 + 112 = 256`; twin `0x6f` sits at distance 2 from 4 tied codewords (detected horizon, unroutable). |
| Carrier-bias separation | the same [C3, C3-twin] | Bit 0 (`1`) and bit 6 (`64`) are both Hamming distance 1 from `0` while differing by a factor of 64 as ordered integers. |
| One code, two charts | the same [C4, C4-twin] (added `2026-12-10`) | The seven single-bit syndromes were read off `syn_int` and are `1, 2, 4, 7, 3, 5, 6` for bits 0 to 6; they are distinct and non-zero, so the move is a reordering of the seven positions (checked: all 128 words are hit once). The positional chart was compared, by computing the code words each one defines, with the four places that use it: `epoch_stream.h` in `kernels` (its `[8,4,4]` code words, low seven bits), `hamming743_decode` in `axioms` (`syn ^= i + 1`), the masks `0x55, 0x66, 0x78` in `prismatic-lens` (the bits of positions 1 to 7), and the workspace chart in `dossiers`; the four give the same 16 code words. The count of 16 agreeing words without the move is the one the outside audit of `2026-12-09` reported. |

## Quoted, not checked here

- The four historical identifications of the same structure (the plane of seven points, the code, the octonion multiplication table, the quantum code built from it) are in the literature and are not re-derived.
- The sizes 1, 3, 3, 6, 7, 8 of the representations of the group of 168 symmetries.
- Every measured value and its published uncertainty.

## Not checked

- Whether the decision tree frozen in the deposited copy reproduces the nineteen exponents when it is applied from each instrument's documentation alone. That is the open work.
- How many quantities were looked at before the nineteen were kept. No record of it was found.
- The prediction itself against better data.
