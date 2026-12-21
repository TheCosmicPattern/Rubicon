# What was checked, and how

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [`Rubicon`](README.md) › **`CHECKED.md`** · [Horizon & Eversion](HORIZON_AND_EVERSION.md) · [Changes](CHANGES.md) · [Ethical Use](ETHICAL_USE.md)

Checked on `2026-12-06` (updated `2026-12-10` for `[C4, C4-twin]`), Python 3.9.6 (`python3 -I verify_rubicon.py`, `python3 -O verify_rubicon.py` refusal check, `PYTHONOPTIMIZE=1 python3 verify_rubicon.py` refusal check, and `python3 -I isw_prediction.py`). Each line is a claim, the command that produces it, and what was done beyond the command passing.

**Read whole.** The published version was read whole before anything here was written: all 25 pages of the copy in the first repository, its four scripts line by line, its licence and its three-line note, as a stranger gets them from the code host; and then the text of all 20 pages of the copy deposited on Zenodo (its figures were not looked at again), which changes what several lines here say. An earlier audit of the same paper, made in September 2026 and kept on a second branch of the first repository, was read after that; its counts for the argmin of the assignments, the screening probabilities, the rounding span and the null chi-squared were recomputed here independently and agree.

## The code

| claim | command | beyond the command |
| :--- | :--- | :--- |
| The sixteen words printed on the front page are the words that pass the three checks | `python3 verify_rubicon.py` [A0, A1] | The check matrix was compared, row by row, with the one printed on page 4 of the first version and with the one in its script: the same three rows. |
| At least 3 apart; 16 groups of 8; one flip returns, two never do | the same [A2, A3, A4] | `16 × 8 = 128`. `16 × 7 = 112` single flips. `16 × 21 = 336` double flips. A word two flips from a code word is not within one flip of it, so the one code word it is within one flip of (A3) is a different one. |
| 168 symmetries | the same [A5] | Counted by trying all 5040 orderings. The first version's script printed this number as text. |
| Not its own dual; the length-8 code is | the same [A7] | The dual of a code with 16 words of length 7 has `2^(7−4) = 8` words, so it cannot be the code. |
| 192 holds for any three nonzero checks | the same [A8] | Each nonzero check fails on exactly half the words: `3 × 64 = 192`. Independence is unnecessary for this sum. |
| The zero directions are not the code | the same [A9] | `1111111` is in the code (its weight is 7, and each check reads 4 positions, an even number); as ordinary numbers each row of the matrix sums to 4, not 0. |
| Every position can be moved to every other | the same [A10] | Follows from the group acting on the seven points of the plane of lines; computed, not argued. |
| 7 lines in each family of faces on a torus | the same [A12, A13, A13-planes] | Each family covers every pair of labels once because the three differences and their negatives exhaust the six nonzero residues modulo seven. The [square tiling below](#why-the-fourteen-triangles-form-a-torus) identifies the surface from those same faces. |
| The length-7 code inside the length-15 code | the same [A14, A14-twin] | Holding the eight top-bit positions at zero leaves the columns 1 to 7, rank 3 and 16 codewords. Leaving the top check unread instead leaves all 15 positions, rank 3 and 4096 words. Retaining all four checks on all 15 gives 2048. |

**Arbitrary retained positions and checks.** For a binary parity-check matrix $H$, let $S$ be the actual free positions, fix the other bits to $a$, and retain any collection of check rows $J$ with readings $b$. The relation is $H_{J,S}x=b-H_{J,S^c}a$. It admits nothing if the right side is outside the image; otherwise the exact fibre has $2^{|S|-\operatorname{rank}H_{J,S}}$ words, by rank–nullity. Any further linear target is determined on that fibre iff its row annihilates the restricted kernel. Thus holding a position zero, leaving a check unread, and supplying a check reading of zero are different operations even when some total count agrees. The finite code's actual incidence supplies the rank; neither the count of checked positions nor the count of check rows alone supplies it. This general algebraic proof extends the A14 comparison without treating the unused positions as absent from every scene.


### What the weight of the check reading identifies

Let the actual free bits be uniform on an affine space, parametrized by $u\in\mathbb F_2^d$. Each retained check becomes $a_j(u)+b_j$ in $\mathbb F_2$; let $W$ be the ordinary integer sum of those bits. Write $c$ for the count of constant-one checks and $m_{a,b}$ for the multiplicity of each nonzero form $a$ with offset $b$. Then
$$
\mathbb E W=c+\tfrac12\sum_{a\ne0}(m_{a,0}+m_{a,1}),\qquad
\operatorname{Var} W=\tfrac14\sum_{a\ne0}(m_{a,0}-m_{a,1})^2.
$$
Indeed, $W-\mathbb E W=-\frac12\sum_{a\ne0}(m_{a,0}-m_{a,1})(-1)^{a(u)}$. Distinct nonzero characters are orthogonal on the actual free space. The variance retains the squared imbalances of repeated restricted checks; a check and its complement cancel in the centered weight. Three identical nonzero checks have the same mean and total as three distinct nonzero checks but variance $9/4$ instead of $3/4$. Three distinct checks can still have a higher joint dependence (e.g. $a,b,a+b$); neither moment determines the complete distribution. The [syndrome distribution](#what-the-complete-syndrome-distribution-identifies-about-independent-faults) supplies a different reading when the participants are independent faults rather than uniform free source bits.

### Why the fourteen triangles form a torus

Draw the integer square grid with a diagonal from the lower left to the upper right in every square. Give vertex `(x,y)` the label `x + 2y` modulo seven. In a square whose lower left label is `i`, the triangles have labels `{i,i+1,i+3}` and `{i,i+2,i+3}`. These are exactly the faces in A13.

Two vertices have the same label precisely when their difference is an integer combination of `(7,0)` and `(-2,1)`. Identifying by these translations glues each side of a parallelogram to its opposite by translation, forming a torus. Its seven square classes give fourteen distinct triangles. Seven vertices are minimal for a simplicial triangulation of a torus: each edge borders two triangles, so `3F = 2E`; Euler’s formula then gives `E = 3V`. At most `V(V−1)/2` edges can join distinct vertex pairs, hence `V ≥ 7`.

Give both triangles in each square the same clockwise orientation. Each shared edge occurs once in each direction, so the signed boundary vanishes. A13 reverses the triangle `(0,3,1)`: the fourteen faces and all seven vertex links stay the same, while its three edges now have coefficients of magnitude two. Reversing *every* triangle restores cancellation. These are the only two coherent orientations. Choices must agree across each diagonal, then across the shared edges from one square to the next; stepping east visits all seven squares. The [Hodge calculation](https://github.com/TheCosmicPattern/hodge/blob/ca30954/arxiv_submission/anc/verify_hodge_frames_and_weil.py) evaluates oriented products on these same faces.

## What the complete syndrome distribution identifies about independent faults

For known check columns $h_j\in V=\mathbb F_2^r$ and independent bit faults $X_j$ of probabilities $p_j\in[0,1]$, the syndrome $S=\sum_j h_j X_j$ has character readings
$$\chi(a)=\mathbb E(-1)^{a(S)}=\prod_{j:a(h_j)=1}(1-2p_j),\qquad a\in V^*.$$
The whole distribution is recovered by finite character orthogonality. It identifies the following **complete joint invariant**, including unbiased and more-likely-than-not faults:

* $U=\operatorname{span}\{h_j:p_j=1/2\}$, since $\chi(a)\ne 0$ holds precisely for annihilators of $U$.
* The element $v=\sum_{j:p_j>1/2}h_j+U$ in $V/U$, since the signs of the surviving characters are exactly $(-1)^{a(v)}$.
* For each nonzero $h\in V/U$, the product $D_h=\prod_{j:h_j+U=h}|1-2p_j|$ (empty product one). Writing $s=\dim(V/U)$, for $s>0$,
$$D_h^{2^{s-1}}=\frac{\prod_{a\in U^\perp:a(h)=1}|\chi(a)|}{\prod_{a\in U^\perp:a(h)=0}|\chi(a)|}.$$

Indeed, the column $h$ contributes in all $2^{s-1}$ numerator terms and none in the denominator; every other nonzero quotient column contributes equally by the independence of the two distinct linear conditions. All factors are positive here. In dimension zero there are no such products. Conversely, the three readings reconstruct every character: zero off $U^\perp$, and on $U^\perp$ the product of the indicated $D_h$ with sign $(-1)^{a(v)}$. Thus two assignments of independent probabilities have exactly the same syndrome law **if and only if** their three readings agree. No distinction between fault histories or individual rates beyond these readings follows from that law. In particular a half-probability column can obscure other columns in its span, and a zero column contributes no reading regardless of its bias.

In the seven-column Hamming scene all columns are distinct and nonzero. If every $p_j<1/2$, then $U=0$, $v=0$ and the products each have one factor: the full syndrome law identifies all seven individual rates. It does not identify the actual fault on one occurrence, nor justify independence in a physical device. The [Fock syndrome calculation](https://github.com/TheCosmicPattern/notes/blob/main/notes/E2_BOSE_FERMI_LETTER_BRIEF.md) supplies the same character relation for its independent geometric occupations, with a different source of the attenuation factors. Here their sign and zero are allowed to participate rather than supplying an a priori bias restriction.

## The measurements

### What the registered redshift expression actually implies

The [historical calculator](https://github.com/TheCosmicPattern/Rubicon/blob/9e7bbe4001ce3b4bbcaa8e174775f7105d16c51a/isw_prediction.py) remains available at its original repository revision. The revised calculator retains the same five-bin numerical model; its explanatory text and the evaluation of the fractional excess changed.

The calculator specifies the fractional excess
$$ f(z)=0.03\,\frac{S(z)}{S(0)}(15/11)^z,\qquad
S(z)=\frac{0.015(1+z)^{-1.3}}{1+((1+z)/2.9)^{5.6}}. $$
The latter is its star-formation fit divided by $(1+z)^4$ (see [Madau & Dickinson, 2014](https://doi.org/10.1146/annurev-astro-081811-125615)); the exponential factor and its interpretation are additional model choices. With $t=1+z$, $q=(t/2.9)^{5.6}/(1+(t/2.9)^{5.6})$,
$$ (\log f)'=\log(15/11)-(1.3+5.6q)/t. $$
For $1\le t\le2.9$ the subtracted term is at least $1.3/2.9>4/11>\log(15/11)$; for $2.9\le t\le11$ it is at least $4.1/11>4/11$. For $t\ge11$, $q>0.9$ and the derivative of the subtracted term has numerator $5.6^2q(1-q)-(1.3+5.6q)<0$ and denominator $t^2$. The term decreases strictly to zero, so the log slope crosses zero exactly once. The continued formula has a unique minimum near $z=21.2467$ followed by an increase without bound as $z\to\infty$. This is a deduction about the expression, not an empirical extrapolation of the fit.

For a nonnegative bin response $w$ and positive baseline kernel $K$, the model excess is $\int wKf/\int wK$ whenever the denominator is positive. It lies within the range of $f$ on that support, and the nonoverlapping registered bins inherit its decrease. A signed correlation estimator need not preserve this implication. An observational test compares the templates under the same actual response and covariance.

**Reproducing the printed total.** The registered calculator advances a floating-point redshift by 0.005 while it is below each upper boundary. It takes 80, 100, 101, 101 and 201 samples in the five bins. The extra samples fall just below the nominal right boundaries. This produces a total excess of 1.674202%. To use the intended number of left endpoints in each bin, evaluate the same kernels at `lo + i * 0.005` for `i in range(round((hi - lo) / 0.005))`. The counts become 80, 100, 100, 100 and 200. The excess becomes 1.676373%. Both totals round to the printed 1.7%. The difference measures the effect of these sampling conventions on the model calculation.

The signal table reports a different quantity from the bin table. At $z=0.5$, the percentage excess from the two kernel values is $100(K_{\mathrm{OGSI}}/K_{\Lambda\mathrm{CDM}}-1)\approx2.02$ (check D2). Across the first bin, $0.1\le z<0.5$, the corresponding percentage is 2.37%. To recover the total from all five bins, weight each bin percentage $e_i$ by its integrated baseline $L_i$. The percentage for the five bins is $\sum_i L_i e_i/\sum_i L_i\approx1.67$. Giving the five percentages equal weight gives 1.32%.

**HELD, 2026-12-01 (author's review).** B2 to B5 and B7-twin judge each row on its own and score it against numbers drawn as independent, in floating point. That leaves out the scene the rows share (the base 11/15 carries both the mass step, B5, and the H0 tension, B6; the two H0 uncertainties belong to that tension; matter density and the baryon ratio share Omega_m), and it rounds each row before relating it, so the differences carried into every later comparison are rounding, not structure. These lines are a record of what was run, not verdicts. The arithmetic of B1, B1-fix, B6 and the five measured values of B7 stands. The corrections come from the line's own corrected state, with the scene carried exactly, not from these figures.

| claim | command | beyond the command |
| :--- | :--- | :--- |
| The nineteen rows, as the first version assigned them | the same [B1] | The 19 rows were transcribed from the first version's script and compared with its paper's appendix, which prints the same values. The measured values themselves were **not** checked against their sources. |
| The W to Z row was scored as exact | the same [B1-fix] | Read in the script: the branch for that row tests for the text `W/Z` in a field that does not contain it, and falls through to returning the measured value. `7/8 = 0.875`; `(0.8814 − 0.875)/0.8814 = 0.73%`. |
| Every assignment is the menu's best fit | the same [B2] | The menu is the first version's own, as the earlier copy's appendix lists it: its six bases and whole exponents from −80 to 80 (a negative exponent is the inverted base). |
| Meaningless numbers and the menu; the screening probabilities | the same [B3, B4] | Seeded, so the figures repeat exactly. The meaningless numbers are drawn evenly in logarithm between `1e-10` and `200`, the range the nineteen rows span. A different range changes the figures; the earlier audit reports the same conclusion with nearly the same figures (0.06, 0.26 and 0.75 for 25, 30 and 40); its program was not read here. |
| The eleventh root of the mass step | the same [B5] | `0.033 ± 0.010` is the published value the first version cites. `0.023^(1/11) = 0.7097`, `0.043^(1/11) = 0.7512`. |
| The five cross-correlations | the same [B7] | Each amplitude is divided by its quoted error. Squaring and summing the five unrounded ratios gives 0.062 to three decimal places. Squaring the displayed hundredths gives 0.063 instead. This is the diagonal statistic. A joint comparison with a predicted signal needs its five survey responses and the covariance of the bins. The amplitudes and errors are those recorded in the original script. |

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
