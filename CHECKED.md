# What was checked, and how

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [`Rubicon`](README.md) › **`CHECKED.md`** · [Horizon & Eversion](HORIZON_AND_EVERSION.md) · [Changes](CHANGES.md) · [Ethical Use](ETHICAL_USE.md)

Run `python3 -I verify_rubicon.py` from the download. It compares [the word table](README.md#words) with the check equations, including multiplicities. `C2-intersection` tests every observation set in [the intersection problem](HORIZON_AND_EVERSION.md#which-places-can-disappear-together). Use `python3 -I isw_prediction.py` for the numerical model. The [correction record](CHANGES.md) preserves earlier claims.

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

**Arbitrary retained positions and checks.** For a binary parity-check matrix $H$, let $S$ be the actual free positions, fix the other bits to $a$, and retain any collection of check rows $J$ with readings $b$. The relation is $H_{J,S}x=b-H_{J,S^c}a$. It admits nothing if the right side is outside the image; otherwise the exact fibre has $2^{|S|-\mathrm{rank}\, H_{J,S}}$ words, by rank–nullity. Any further linear target is determined on that fibre iff its row annihilates the restricted kernel. Thus holding a position zero, leaving a check unread, and supplying a check reading of zero are different operations even when some total count agrees. The finite code's actual incidence supplies the rank; neither the count of checked positions nor the count of check rows alone supplies it. This general algebraic proof extends the A14 comparison without treating the unused positions as absent from every scene.


### What the weight of the check reading identifies

Let the actual free bits be uniform on an affine space, parametrized by $u\in\mathbb F_2^d$. Each retained check becomes $a_j(u)+b_j$ in $\mathbb F_2$; let $W$ be the ordinary integer sum of those bits. Write $c$ for the count of constant-one checks and $m_{a,b}$ for the multiplicity of each nonzero form $a$ with offset $b$. Then
$$
\mathbb E W=c+\tfrac12\sum_{a\ne0}(m_{a,0}+m_{a,1}),\qquad
\mathrm{Var}\, W=\tfrac14\sum_{a\ne0}(m_{a,0}-m_{a,1})^2.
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

* $U=\mathrm{span}\{h_j:p_j=1/2\}$, since $\chi(a)\ne 0$ holds precisely for annihilators of $U$.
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

**Reproducing the printed total.** [The calculator](isw_prediction.py) runs the same two kernels on both grids. The registered comparison repeatedly adds 0.005 in floating point. This includes a sample just below each of three upper boundaries. Read `bins` in the JSON for the 80, 100, 101, 101 and 201 samples. In `indexed_grid` a point belongs when its decimal start plus an integer multiple of the decimal step is strictly below the upper boundary, before conversion for numerical evaluation. That gives 80, 100, 100, 100 and 200 samples. The totals differ (1.674202% and 1.676373% at six decimals) despite both printing as 1.7% at one decimal. The point, bin and total comparisons all require a positive baseline. A missing denominator cannot establish a decrease of 100%.

Point, bin and total give different percentages. At $z=0.5$ the point excess is between 2.02% and 2.03% (D2). Across $0.1\le z<0.5$ it exceeds 2.37%. If bin $i$ has integrated baseline $L_i$ and excess $e_i$, the total is $\sum_i L_i e_i/\sum_i L_i$. Giving each bin equal weight yields less than 1.33%.

**Check the last digits.** On one run, the same five bin integrals gave 1.6742022581342608% by sequential addition and 1.6742022581342386% by compensated addition. For an order-independent comparison, read each stored binary value as a fraction before summing. This gives `81682768739703800/48789068550614091` percent for those bins. The calculator gives this fraction as `bin_sum_excess_pct` and prints the signed difference from the numerical total. This checks the addition. The kernels and their sampling remain numerical approximations.

### Can the two powers share one base?

The [nineteen assignments](CHANGES.md#the-measurements-pages-1-3-5-to-10) come from the earlier script and appendix. The W/Z label missed its test in that script. Returning the measurement itself scored zero. The signed difference of $7/8$ from $0.8814$, relative to the latter, is $-3200/4407$ percent. With this correction the mean absolute offset lies between 1.595% and 1.596% (B1).

Each of seventeen assigned powers is nearest in the menu of six ratios raised to nonzero integer powers from −80 through 80. Even that complete agreement leaves a question open. Do the mass step $x$ and Hubble excess $y$ satisfy $x=b^{11}$ and $y=b^8$ for the **same** positive $b$?

For positive inputs the exact test is $x^8=y^{11}$. If it passes, $b=x^3/y^4$ gives both powers back. The proposed base $11/15$ passes on its predictions, with $67.4(1+b^8)=935933083522/12814453125$. Now use the reported central values $x=0.033$, $y=0.0831$. Computing the excess from the two rates instead gives $z=73.0/67.4-1=28/337$. The small difference $y-z=47/3370000$ survives the comparison (B-shared).

$$0.023^8 < z^{11} < y^{11} < x^8 < 0.043^8.$$

Neither excess works with the central $x$. Each requires a different mass step inside the reported $0.033\pm0.010$ interval. Even the interval between 0.0325 and 0.0335 contains the eleventh powers of both 0.7324 and 0.7343. This tests arithmetic compatibility. Interpreting the uncertainties together needs the actual measurement procedure.

The [hold on B2–B5 and B7-twin](CHANGES.md#the-measurements-pages-1-3-5-to-10) stands. B3–B4 sample a log-uniform population from $10^{-10}$ to 200 with seed 142857. They compare exact offsets for the floating-point draws, selecting seventeen at a time. They cannot reproduce unknown selection or shared uncertainties. The original measurement sources remain unchecked.

### Which joint values do the five errors allow?

The five decimal amplitudes divided by their reported errors give a sum of squares strictly between 0.06198215075 and 0.06198215076. Squaring the five displayed hundredths would give exactly 0.063. B7 uses the original decimals as fractions.

Keep the reported amplitudes and errors fixed. Let $z$ contain their ratios and $R$ be any positive definite correlation matrix with unit diagonal. For the **zero** template put $Q=z^\mathsf{T}R^{-1}z$. Using $R=I$ gives B7. Write $p=z_1$ and $n=z_3$ for the largest positive and most negative ratios, numbering from one. Make only their mutual correlation $\rho$ nonzero. Replace $p^2+n^2$ in the sum by

$$\frac{(p+n)^2}{2(1+\rho)}+\frac{(p-n)^2}{2(1-\rho)}.$$

The sum and difference directions have respective eigenvalues $1+\rho$ and $1-\rho$. At $\rho=999/1000$, $53.88683<Q<53.88684$. Nothing in the five separate errors forbids this example.

**The exact range here is $[p^2,\infty)$, or $[p^2+n^2,\infty)$ if all correlations must be nonnegative.** Indeed $Q$ is the maximum of $2z^\mathsf{T}v-v^\mathsf{T}Rv$ by completing the square. Try $v=pe_1$ or $v=pe_1+ne_3$. The cross term in the second choice is nonnegative for $\rho\ge0$ since $pn<0$.

For attainment, in a group with a unique largest absolute ratio $z_j$, put $l_i=z_i/z_j$ and use $ll^\mathsf{T}+\mathrm{diag}(1-l_i^2)$. The diagonal term is positive away from $j$ and $l_j=1$, giving positive definiteness. Column $j$ times $z_j$ equals the group's ratio vector. Use one group for the first bound and independent positive and negative groups for the second. The two-bin expression diverges as $\rho$ tends to one. Continuous interpolation of admissible matrices fills every intermediate value.

These are compatible mathematical choices of covariance. To evaluate a physical contrast we still need the survey response for both templates and the actual joint errors on the same bins.

## Exact integer routing, decomposition, and chart checks

| claim | command | beyond the command |
| :--- | :--- | :--- |
| Assertion-refusal guard under `-O` and `PYTHONOPTIMIZE` | `python3 -O verify_rubicon.py` and `PYTHONOPTIMIZE=1 python3 verify_rubicon.py` | Confirmed non-zero exit (`1`) with explicit refusal message on both invocations so stripped-assertion runs cannot masquerade as passes. |
| XOR-conservative syndrome routing (`RX_EDGE_OUT`) | `python3 -I verify_rubicon.py` [C1, C1-twin] | Verified across 43 sample 7-word bodies under canonical routing and 3 control orientation bijections; twin flips 1 bit in channel 0 and breaks conservation. |
| Split-exact `[8,4,4]` decomposition (projected image, section lift, retained kernel residual) | the same [C2, C2-twin] | Exhaustive over all 256 8-bit words: `q(section_lift) == projected_image`, `section_lift ^ retained_kernel_residual == x`, `retained_kernel_residual` in the extended code; exact distance partition `16 + 128 + 112 = 256`; twin `0x6f` sits at distance 2 from 4 tied codewords (detected horizon, unroutable). |
| Carrier-bias separation | the same [C3, C3-twin] | Bit 0 (`1`) and bit 6 (`64`) are both Hamming distance 1 from `0` while differing by a factor of 64 as ordered integers. |
| One code, two charts | C4 and C4-log | Moving bit $j$ to the position named by its syndrome gives the same check on every word. Keeping the integer fixed gives the different question below. |

### Recovering a label or a word

Let `a = syn_int(w)` and `b = positional_syndrome(w)` for the **same** seven-bit integer. Read bits low to high. The columns of $a$ are $1,2,4,7,3,5,6$. Those of $b$ are $1,2,3,4,5,6,7$. Hence $b_0=a_0\oplus a_2$ on single bits and by linearity on every word. The first three columns of $a$ form a basis. Kernel words 15 and 19 give $b=4$ and $6$, spanning all changes of its upper two bits. Thus the joint map has rank five. Its 32 pairs each admit four words.

While the word is available, log `(a >> 1) ^ (b >> 1)`. Either label recovers the other's high bits by XOR with this message. The low-bit equation supplies its last bit. Four possible opposite labels force at least two bits. To recover the word, also log its two-bit rank in increasing order within this pair. Each label alone admits sixteen words, so four bits in total are necessary. A person receiving only a label cannot recreate the log. C4-log checks both inverses on every word.

## Quoted, not checked here

- The four historical identifications of the same structure (the plane of seven points, the code, the octonion multiplication table, the quantum code built from it) are in the literature and are not re-derived.
- The sizes 1, 3, 3, 6, 7, 8 of the representations of the group of 168 symmetries.
- Every measured value and its published uncertainty.

## Not checked

- Whether the decision tree frozen in the deposited copy reproduces the nineteen exponents when it is applied from each instrument's documentation alone. That is the open work.
- How many quantities were looked at before the nineteen were kept. No record of it was found.
- The prediction itself against better data.
