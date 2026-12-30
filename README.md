# The Rubicon

**Try joining three words.** Take `0100101`, `1000110` and `1110000` from [the table](#words). Keep a one only where all three words have a one. The answer is zero. Now append one bit to each word to make its number of ones even and try again. Only the appended bit survives. Can either result occur as a valid word?

The seven-place result is valid. The eight-place result violates parity. [What if you can see only four places?](HORIZON_AND_EVERSION.md#which-places-can-disappear-together) Moving one observation can change the answer with every count of observed places fixed.

Run `python3 -I verify_rubicon.py` from the download with Python 3.9 or later. The [check record](CHECKED.md) explains the reasoning. [Changes to the March claims](CHANGES.md) separate the finite mathematics from the [registered calculation](#structural-boundaries--registered-isw-model) and [questions of use](ETHICAL_USE.md).

### What if the code stays the same and the rule changes?

There are 28 ways to choose three independent check positions among seven. Each choice fills those positions from the remaining four and gives the same sixteen codewords. Even seeing every codeword leaves all 28 choices open. Change a record, let the rule recompute its three positions, and observe the whole response. Three independent syndrome probes identify the rule. Two can fail even when the second depends on the first answer. [Proof for arbitrary check matrices](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-coordinates-were-computed) · [C5 and its failing twin](verify_rubicon.py).

### What does a previous answer buy?

**Five answers suffice with one chance to change the questions. Six are necessary if every question is fixed in advance.** Each question asks for one bit of information about **one correction**. An observer with the rule itself could just number the 28 choices and send five bits.

Use the positional labels 1 to 7, written in binary. The three computed positions form a basis. Each trial starts from a valid record with the same unknown rule. Toggle position $s$. The rule flips back the unique subset of its basis whose labels have XOR $s$. Watching position $s$ itself therefore tests membership in the basis.

**Try three questions together.** Test membership at 1, 2 and 3. They cannot all belong since $1\oplus2=3$. Set the last two questions together from these answers. Write $V=\{4,5,6,7\}$.

- **Two yeses.** Toggle 4 in each trial. Watch one of the known members each time. The answer bits tell which of them combine with the unknown member of $V$ to give 4. XOR those labels with 4 to recover it.
- **One yes at $p$.** Pair the elements of $V$ by $v\leftrightarrow v\oplus p$. Taking both from one pair would make the basis dependent. Test membership at one position from each pair.
- **Three noes.** Three of the four in $V$ belong. Toggle 1 and then 2, watching 4 both times. A toggle $s$ pairs each $v$ with $v\oplus s$. Only one pair is intact. It contains 4 unless the missing position is 4 or $4\oplus s$. Thus two noes mean 4, just the first no means 5, just the second means 6, and two yeses mean 7.

Each branch has four possible endings. Four bits in total cannot distinguish 28 choices. [C6](verify_rubicon.py) prints the seven branches with the corresponding basis masks, position 1 in the low bit.

**Could we wait until after four answers?** Even an arbitrary yes/no function of each individual correction fails. For a fixed nonzero syndrome, twelve rules give the same one-position correction. Repeating that syndrome among the first four questions would leave those twelve rules with only three other bits. A zero syndrome gives no distinction.

The other corrections for that syndrome have multiplicities $4,4,4,1,1,1,1$. There are three pairs with that XOR, each extendible to a basis in four ways. A three-position correction names its basis. Call the answer on the twelve rules yes. With four other bits, at most sixteen rules may answer yes. We may therefore add any subset of the four singletons or exactly one group of four. That leaves $16+3=19$ choices per syndrome.

For every four distinct syndromes, C6 tries these choices. After $j$ questions it discards a choice if more than $2^{5-j}$ rules still agree anywhere. No four leave at most two rules in every class. One more bit is too late. Six fixed membership tests suffice since the basis has size three. [Where feedback saves nothing](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#what-does-a-previous-answer-change).

## Outstanding Findings

**What if the log kept only one check result?** Number the bits of an integer from the right, starting at zero. The checks here label them `1,2,4,7,3,5,6`. The positional checks label them `1,2,3,4,5,6,7`. Each returns the XOR of the labels of the set bits, called its *syndrome*. Move every bit to its matching label. All 128 words then give the same syndrome in either system.

Leave the bits in place. Only 16 words give equal syndromes. A logger who sees the original word can retain [two extra bits](CHECKED.md#recovering-a-label-or-a-word) so someone given either syndrome can recover the other. Recovering the whole word costs four. A bit flip has Hamming distance one throughout, even though flipping bit 0 changes an integer by one and flipping bit 6 changes it by 64.

<a id="files"></a>

<a id="four-epistemic-layers"></a>

## How can I challenge a result?

| Question | Where to look |
|---|---|
| Which counts are exact? | [Reproduce the arithmetic](verify_rubicon.py). The same total of failed checks permits a [threefold change of variance](CHECKED.md#what-the-weight-of-the-check-reading-identifies). |
| What did an instrument measure? | [Compare the Ulysses observing hours](HORIZON_AND_EVERSION.md#ulysses) and the calibration needed to interpret a change of station. |
| Can separate predictions use the same number? | [Test both powers at once](CHECKED.md#can-the-two-powers-share-one-base) and try the excess reconstructed from the two rates. |
| What warrants action? | [The same unanimity can have different causes](ETHICAL_USE.md#what-does-unanimity-tell-a-reviewer). See the [access guide](ACCESSIBILITY.md), [acknowledgments](ACKNOWLEDGMENTS.md) and [notice](NOTICE). |
| What changed? | The [corrections](CHANGES.md) distinguish the model in [the calculator](isw_prediction.py), the numerical comparisons and questions requiring further evidence. |

## What Stands in Exact Arithmetic (`verify_rubicon.py`)

### 1. The `[7,4,3]` and `[8,4,4]` Code (Section A)

The three words in the exercise come from this set. Order the rows as you please. `A0` compares the actual entries with the three parity equations, including their multiplicities.

<a id="words"></a>
<!-- words-start -->
```text
0000000   0100101   1000110   1100011
0001111   0101010   1001001   1101100
0010011   0110110   1010101   1110000
0011100   0111001   1011010   1111111
```
<!-- words-end -->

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

The [routing and chart checks](CHECKED.md#exact-integer-routing-decomposition-and-chart-checks) separate conservation of the XOR of all channels (C1), reconstruction within a specified fiber (C2), integer magnitude (C3) and the position map (C4). C5 and C6 test the two experiments above. The [proof for retained positions](HORIZON_AND_EVERSION.md#which-places-can-disappear-together) explains why all the pairs can give the same count while the triples disagree.

---

## Structural Boundaries & Registered ISW Model

The [March record](CHANGES.md) explains why the 8-word dual, the real nullspace and the 16 valid words give different answers. A14 distinguishes holding eight coordinates at zero from leaving a check unread.

The 18 March 2026 calculation predicts positive late-time integrated Sachs–Wolfe enhancement across all five bins. [The model’s mathematical continuation](CHECKED.md#what-the-registered-redshift-expression-actually-implies) has a minimum near redshift 21.247. The five observed amplitudes and their individual errors leave [the joint statistic undetermined](CHECKED.md#which-joint-values-do-the-five-errors-allow). B2–B5 and the sign-count comparison remain [held](CHANGES.md#the-measurements-pages-1-3-5-to-10). A separate Frisch–Waugh–Lovell note on the host-mass step remains unpublished.

## Where the Matured Branches Now Live

- Compare [independent fault calibration](CHECKED.md#what-the-complete-syndrome-distribution-identifies-about-independent-faults) with [Kernels](https://github.com/TheCosmicPattern/kernels/blob/main/docs/bf16_secded_inplace.md#what-recorded-fault-syndromes-can-calibrate), [weighted witnesses](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#retain-the-simultaneous-accepted-witnesses-in-an-affine-contraction) and the [Notes experiments](https://github.com/TheCosmicPattern/notes).
- The two residue orbits modulo seven stay disjoint. The associated binary codes share the all-zero and all-one words. The six carries at mask 61 admit twenty subsets. Knowing that one displayed digit is zero recovers every raw column sum, yet leaves six choices. [Prismatic Lens](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/proof/PROOF.md#311-three-axis-de-centering-mask-61-conservation-and-composite-terminal-kernel-k_n) · [Dossiers](https://github.com/TheCosmicPattern/dossiers) · [Formal checks](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)
- Explore other hypotheses in [Exact Residuals](https://github.com/TheCosmicPattern/exact-residuals), [Axioms](https://github.com/TheCosmicPattern/axioms) and [Collatz](https://github.com/TheCosmicPattern/collatz).

## Licence and How This Was Made

Public domain ([Unlicense](LICENSE)), with defensive public prior-art disclosure in [`NOTICE`](NOTICE).

The observation and the first version are the author's. This version's code and pages were written with an AI coding assistant under the author's direction and checked by running and by hand as recorded in [`CHECKED.md`](CHECKED.md); the author is solely responsible for the content.

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#what-can-persist-through-a-change-of-participants) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
