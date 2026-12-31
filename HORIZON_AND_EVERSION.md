# Horizon, Crossing, and Bowled Eversion

Try [deleting four places](#which-places-can-disappear-together), then [changing the observation window](#ulysses). The first question concerns a finite code. The second depends on which hours the instruments supplied. The [interpretation](#extended-sphere-versus-bowled-evert) has a different status from either calculation.

## Tier 1 — Exact Arithmetic and Code Geometry

The tags refer to [executable checks](verify_rubicon.py). The arguments give the scope of each result.

### 1. Offset-sum recovery and unavoidable carry

Four integer steps totaling six cannot all agree. Requiring a spread of at most one gives two ones and two twos. The six placements include `1122` and `1212`. In the first, the value changes once along the list. In the second it changes three times. The sum cannot pick the location or even the number of changes.

### 2. Split-epimorphism fiber inversion

Let $q:X\to Y$ be a surjective homomorphism of additive abelian groups and $s$ any section, so $q(s(y))=y$. The difference $x-s(q(x))$ lies in the kernel. Adding it back to the lift recovers $x$. For sets alone, the fiber over $y$ still describes the possible sources, but subtraction requires further structure.

Over the 8-bit extended Hamming space `F_2^8` (`[C2]`), addition is bitwise XOR (`^`):

```text
projected_image          = q(x) = (syndrome_3bit, overall_parity_1bit)
section_lift             = s(projected_image)
retained_kernel_residual = x ^ section_lift     (always lies in ker(q) = [8,4,4])
x                        = section_lift ^ retained_kernel_residual
```

Changing the section from $s$ to $s'$ at the same reading $y$ changes the residual by $s(y)-s'(y)$. This difference has zero reading. Exercise the [change of section](README.md#what-if-the-code-stays-the-same-and-the-rule-changes) even with the set of valid words fixed.

### 3. The `[7,4,3]` to `[8,4,4]` crossing horizon

The binary `[7,4,3]` Hamming code partitions all `128` seven-bit words into `16` disjoint balls of `8` words (`[A1, A3]`), with minimum distance `3` (`[A2]`):

- **Inside the return radius (`d = 1`):** `112` of `112` single-bit flips return uniquely to their source codeword (`[A4]`).
- **Two flips in seven positions:** Each of the sixteen source words admits 21 choices of flipped positions. The 336 trials produce 112 received words, each at distance two from three possible sources. A one-error decoder chooses a fourth word at distance one (`[A4-twin]`).
- **Adding the 8th parity bit (`[8,4,4]`):** Extending `[7,4,3]` by one overall parity bit yields the self-dual `[8,4,4]` code of minimum distance `4` (`[A7-repair]`). Over all `256` eight-bit states (`[C2]`):
  - `16` states sit at distance `0` (exact codewords),
  - `128` states sit at distance `1` (uniquely routable single-bit displacements),
  - `112` states sit at distance `2` (**detected-but-unroutable horizon states**).
  For example, `0x6F` lies at distance `2` from `4` tied codewords (`[C2-twin]`): its section lift remains total, while nearest-codeword decoding detects the tie and must halt instead of silently aliasing.
- **No privileged center (`GL(3,2)` transitivity and closed surface):** The code's automorphism group has order `168` out of `5,040` coordinate permutations (`[A5]`) and acts transitively on all `7` coordinates (`[A10]`): no position is structurally singled out as a center or special axis. On the incidence side, the `7` vertices, `21` edges, and `14` triangular faces (two interlocked Fano planes `PG(2,2)`) close into a radius-free toroidal surface with Euler characteristic `7 - 21 + 14 = 0` (`[A12, A13, A13-planes]`).

**Shortened positions change the correction scene.** Retaining columns 1–10 of the [15,11,3] parity check does not allow the ambient single-bit leader for syndrome 13. Exactly three available weight-two explanations remain, (5,8), (4,9), (7,10). For a prefix of m retained nonzero columns with $2^{r-1}\le m<2^r$, every missing syndrome has $m-2^{r-1}+1$ weight-two leaders (and no weight-one leader). [Proof and arbitrary-subset count](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md#how-this-arises-within-the-joint-system). With only one error permitted, no such missing syndrome has a permitted explanation; with two, the distinct leaders are genuine alternatives. A unique shortest leader is not a guarantee under arbitrary noise. In this same slice syndromes 11 and 13 each permit 64 whole supports and three shortest ones; their size-three counts are ten and nine, and only syndrome 11 permits the all-ten support. [The full-support count](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_18_CONTINUATION_AND_SCOPE_PLUS4_PRCT_INTERWORKING_DOSSIER.md#how-this-arises-within-the-joint-system) retains every admitted support and works for any stipulated family. A minimum-size reading is not the whole error relation.

### How much independent side information makes two errors correctable?

In the extended binary [8,4,4] code there are 16 codewords: zero, the all-one word, and fourteen weight-four words. Any two distinct codewords either differ in exactly four positions or are complements (distance eight). Two arbitrary visible errors have a common report exactly when the distance is at most four. Thus every two noncomplementary words conflict, while a complementary pair does not.

A side label that enables recovery of the *entire* source under two arbitrary errors must separate all such conflicts. A single label class can contain at most two codewords, and if it contains two they must be complementary. Therefore at least eight labels are required: three binary side bits are necessary. They are also sufficient: label each complementary pair by its coset modulo the all-one word, then choose within that pair the codeword matching within the error budget. The pair distance eight even permits three arbitrary errors. This derives the exact minimum, not merely a successful choice. The side information is assumed independent and intact; if it can itself be corrupted the scene changes.

One or two exact *linear* side bits do not give an additional universally recoverable distinction from a report with two errors. Inside each side fibre the kernel has dimension at least two. Its weight-four vectors span it: the only possible nonzero vector not of weight four is the all-one vector; if present, it is the sum of any other nonzero vector and its complement, both weight four. Moving by these vectors connects the whole fibre by report conflicts. See [the general ambiguity quotient theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#recompute-rival-explanations-before-closing-their-ambiguity). This calculation distinguishes a useful side label for a particular target or report from one that guarantees a complete correction.

**Which differences must the side information preserve?** Within the sixteen words, every coordinate can differ; all eight can differ in one comparison by taking complements. An exact linear side reading L preserves this simultaneous distinction inside each fibre exactly when $L(\mathbf{1})=0$. If $L(\mathbf{1})\ne0$, every complement is separated. In a nonempty side fibre of size $2^k$, there are then no ordered pairs differing in all eight places; if $L(\mathbf{1})=0$, there are exactly $2^k$, one for each word and its complement. Thus three independent bits are not sufficient merely by their quantity: the successful three-bit quotient must have kernel $\langle\mathbf{1}\rangle$. Among rank-three linear maps to $\mathbb F_2^3$, exactly one of the fifteen possible kernel lines has this property (168 of 2,520 maps). The other fourteen lines consist of zero and a weight-four difference and fail two-error recovery. See [the joint-difference criterion](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#can-each-change-or-can-all-change-together). This does not restrict nonlinear labels to linear maps.

### 4. Four-channel parity horizon and the `[8,4,4]` `70 = 56 + 14` subset split

In `[8,4,4]`, the four linear checks (`3` Hamming checks plus `1` overall parity check) define a four-channel parity projection `q: F_2^8 -> F_2^4` whose `16` fibers each contain `16` states. Among the `C(8,4) = 70` weight-4 subsets of the eight coordinates:

- Exactly **`14`** are the weight-4 codewords of `[8,4,4]` (forming an `S(3,4,8)` Steiner quadruple system in which every triple of coordinates determines a unique fourth coordinate).
- The remaining **`56`** weight-4 subsets carry nonzero four-channel syndromes and lie strictly outside the code.

### Which places can disappear together?

Take any ordered list of $t\ge1$ extended words, allowing repeats. Keep a bit where **all** the inputs have a one. Read just the positions in $K$. Does this result agree on $K$ with some valid word? Each slot still has sixteen choices, even when erasing positions makes several inputs look alike.

[Two inputs](https://github.com/TheCosmicPattern/dossiers/blob/ac4761d85eef5a678d6e3454a8094034c4b2ef2a/PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md#how-this-arises-within-the-joint-system) give 88 successful intersections in 256 trials on either seven or eight positions. With three inputs, deleting the parity position changes **1576** successes to **1744** out of 4096. The [three words in the question](https://github.com/TheCosmicPattern/Rubicon/issues/1) isolate exactly that position.

Label the positions by the columns of the three checks, appending 000. The extended words are the sixteen affine functions on these binary triples. Constants and coordinates pass the parity checks because each coordinate is one four times and each pair overlaps twice. Their independent combinations exhaust the code. Thus a common support is empty or an affine subspace. Empty, four-point and eight-point supports already work. Only singletons and pairs can fail.

For a **specified** affine subspace of codimension $r$, exactly
$$H_r(t)=\prod_{j=0}^{r-1}(2^t-2^j)$$
ordered lists have that common support. The $t$ linear parts must span its $r$-dimensional annihilator. In a basis of that space their coefficient matrix has $r$ independent columns of length $t$. Each constant term is then fixed by requiring value one at a point of the subspace.

How many singletons $u$ and pairs $v$ fail? On the retained places the only tests needed are **even parity on every retained plane**. Indeed a linear obstruction to extending the specified bits is a dual word supported entirely there. This follows by taking the orthogonal complement of the restricted code. The full code is self-dual. Its nonempty supports are planes and the whole space, itself a disjoint union of two planes.

| Retained positions | $u$ | $v$ |
|---|---:|---:|
| At most three, or four outside a common plane | 0 | 0 |
| A plane, or any five | 4 | 16 |
| Six | 6 | 24 |
| Seven | 7 | 28 |
| Eight | 8 | 28 |

Five points contain one plane, the complement of the plane through the three omissions. One plane rejects the four singletons on it and all $4\cdot4$ pairs straddling it. For six, the difference of the two omissions partitions the remaining six into three pairs. A contained plane consists of any two such pairs. The only passing two-point supports are the three pairs themselves and the two omissions together. With seven or eight places, a pair leaves weight one or two, below the minimum nonzero weight. A singleton survives as a valid restriction only when erased.

So the answer is **$16^t-uH_3(t)-vH_2(t)$**. From eight places to seven the increase is $H_3(t)$, zero for two inputs and $7\cdot6\cdot4$ for three. From seven to six the increase is $H_3(t)+4H_2(t)$. Even for two inputs the count now rises from 88 to 112. From five to four the increase depends on **which** position disappears. For two inputs a surviving plane still admits 160 pairs. Any other four places admit all 256. [C2-intersection](verify_rubicon.py) compares every retained set with direct bit intersections for one through four inputs.

**Recover a coordinate choice.** The four-position tests that reject at least one pair give precisely the fourteen planes, hence the code. All thirty labeled codes give the same distribution of counts. The positions of the failures separate them. For two codes with **six** shared planes, pair positions belonging to exactly the same shared planes. This recovers a perfect matching and identifies the two codes up to exchange. [Derive the two regular 14-simplices and all 105 matchings](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/CHECKED.md#what-can-two-relabelings-tell-us-together) · [Compare changes of coordinates in the atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves)

---

## Tier 2 — Measured Multi-Station and Tracking Data

These comparisons depend on the station, epoch and measurement procedure. The flight data are separate from the download.

### 1. Earth-to-Voyager 1 Doppler range-rate split

The Voyager 1 example quotes a recession rate of 33.1 km/s, with contributions of 16.2 from Earth and 16.88 from the spacecraft along the line of sight. The printed parts add to **33.08**. The difference is 0.02 km/s. The displays are compatible if the total was given to the nearest tenth. The figures alone cannot locate that difference in either contribution. Verifying this split requires the epoch, the station and the velocity projections used together.

In the model $R'(t)=v(t)$, adding a constant to range $R$ preserves the entire rate record. Fix the range at one time and integration gives it throughout the interval. A phase known only modulo one cycle can still leave an integer number of wavelengths open. [NASA distinguishes Doppler and ranging](https://science.nasa.gov/learn/basics-of-space-flight/chapter13-1/). The [light-day calculation](https://github.com/TheCosmicPattern/dossiers/blob/main/demonstrators/relativistic_ephemeris_and_lensing_tomography.py) asks a different question. Which Earth position enters the distance when reception occurs a day after transmission?

<a id="ulysses"></a>

### 2. Heliosphere multi-station ladder (`0.41 -> 104.43 AU`) and Ulysses latitude scan

The historical reduction compares the median predicted and observed winding, expressed as the tangent of the spiral angle. Its [saved results](https://github.com/TheCosmicPattern/dossiers/blob/43828c0/shipping_pack/norms_whole_exchange_closure_results.json#L474-L485) retain both values for Earth and Neptune. At Earth the prediction is 1.03024 and the observation is 1.08333, so the model gives about 95% of the observed value. At Neptune the corresponding ratio is about 25. For the last two rows the record gives the ratios directly. An independent reduction requires the underlying observations and predictions at each station.

| Regime / station benchmark | Heliocentric distance | 1D radial projection (`pred / obs`) |
| :--- | :--- | :--- |
| Inner heliosphere (Parker Solar Probe anchor) | `0.41 AU` | baseline inner anchor |
| Earth orbit | `1.00 AU` | `0.951` |
| Neptune encounter | `29.415 AU` | `25.19` |
| Pre-termination-shock outer heliosphere | `80.51 AU` | `29.84` |
| Heliosheath (Voyager 2) | `104.43 AU` | `56.33` |

The [historical five-zone result](https://github.com/TheCosmicPattern/dossiers/blob/4c3432c60f3f132918b06261fa3b8819b476a120/shipping_pack/norms_whole_exchange_closure_results.json#L462-L470) reports 9,840 hours and a north-minus-south speed of 17.0 km/s. **Can changing just the observation window recover both?**

Use the [1994](https://spdf.gsfc.nasa.gov/pub/data/ulysses/plasma/swoops/ion/hour/hourav_1994.asc) and [1995](https://spdf.gsfc.nasa.gov/pub/data/ulysses/plasma/swoops/ion/hour/hourav_1995.asc) Ulysses SWOOPS hourly records (McComas and colleagues, NASA SPDF). Retain positive proton and nonnegative alpha densities. The exclusion of hours 11–17 inclusive on day 52 of 1994 removes seven of the 17,332 records across both years. It removes **none** in either of the following windows. Each runs from the first latitude at or below the negative limit through the last at or above the positive limit. Times are year, day of year and hour.

| Limit | Start in 1994 | End in 1995 | Records | Polar to equatorial speed ratio |
|---|---|---|---:|---|
| 80° | 248 at 14:30 | 218 at 17:30 | 8,000 | between 1.827416 and 1.827417 |
| 75° | 208 at 21:30 | 248 at 22:30 | 9,635 | between 1.832983 and 1.832984 |

Compute the magnitude of the three velocity components at each hour. Take medians south of −60°, from −20° inclusive to +20° exclusive and at or above +60°. Divide the mean of the two polar medians by the equatorial median. At 80° the southern median is $(\sqrt{58248641}+\sqrt{58250190})/20$ km/s and the northern one is $\sqrt{61333451}/10$. Both windows contain the same 1,229 equatorial records, with median $\sqrt{17901586}/10$.

**Hold the count fixed.** A limit of 74.18° gives exactly 9,840 records. The speed ratio lies between 1.83364 and 1.83365, within 0.001 of 1.8343. Yet the polar difference lies strictly between 17.0408 and 17.0409 km/s. This example tests the count. It does not identify the historical selection.

Try **all** $17325-9840+1=7486$ consecutive blocks of that many retained records. Of these, 2,361 lack a polar sample, 1,979 give a difference below 17 and 3,146 above. **None gives exactly 17.** This rules out a change of window alone under the stated calculation. A printed 17.0 could stand for a range of values. [The original check](https://github.com/TheCosmicPattern/dossiers/blob/4c3432c60f3f132918b06261fa3b8819b476a120/shipping_pack/norms_whole_exchange_closure.py#L1946-L1957) requires that exact number in the reduced table. Its input selection and reporting convention remain separate questions.

Run `python3 -I verify_rubicon.py --ulysses DIR` with both hourly files in `DIR`. The [check](verify_rubicon.py) orders the squared speeds in tenths of a kilometre per second. Take the two middle squared values from each pole, repeating the middle one for an odd count. Compare the sum of the northern square roots minus the southern ones with 340. This keeps both middle speeds even when the median itself is irrational.

**Why can the comparison stop?** Subtract 340. The resulting algebraic integer has degree at most $2^4$ because we adjoined four square roots. Let $B$ exceed 340 plus their sum. Every conjugate has magnitude below $B$. A nonzero norm is a nonzero integer, so the magnitude of a nonzero difference exceeds $B^{-15}$. At scale $4B^{15}+1$, taking the four integer square roots of the scaled squares changes the signed sum by less than two units in either direction. A computed difference within two units of zero therefore certifies equality. This is exact arithmetic on the archived components. It does not measure instrument accuracy.

Do the two instruments cover those same hours? Match the plasma timestamp 01:30 to decimal hour 1.5 in the [1994 magnetic archive](https://spdf.gsfc.nasa.gov/pub/data/ulysses/mag/interplanetary/hour/ulymaghr_1994.asc), retaining the date. Use the same convention in [1995](https://spdf.gsfc.nasa.gov/pub/data/ulysses/mag/interplanetary/hour/ulymaghr_1995.asc), with positive vector count and field magnitude. All 8,000 usable plasma hours in the 80° window have magnetic observations. Rounding to the nearest even hour instead puts both 01:30 and 02:30 at 02 and reports only 3,999 matches. Across both years there is one actual unmatched usable plasma hour, 13:30 on day 344 of 1995.

<a id="3-moved-instrument-methodological-principle"></a>

### 3. What can drift when the instrument moves?

Suppose the reading at each station is $y=gq+b$, where $q$ is the quantity being measured, $g$ is the instrument's gain and $b$ its offset. A reading of 5 can mean $q=5$ with gain 1 and offset 0, or $q=2$ with gain 2 and offset 1. Knowing that the instrument moved leaves both calibrations possible. Even a change of units can alter the numerical gain while preserving every reading: replacing $q$ by $cq$ for a fixed $c>0$ replaces $g$ by $g/c$.

Two distinct known reference levels measured under the same gain and offset can resolve the ambiguity. If reference levels 0 and 2 give readings 1 and 5, the offset is 1 and the gain is 2. At that station a target reading of 5 corresponds to 2. A single reference at level 0 would establish only the offset. With stable gain and offset there is no calibration contribution to the change between stations. Applying this argument to a mission requires its instrument response and calibration records.

---

## Tier 3 — Conceptual Synthesis (Non-Deductive Framing)

> **Epistemic status:** This section is interpretive framing designed to connect structural intuitions across domains. It is **not** a mathematical proof and **not** an empirical demonstration.

### Extended sphere versus bowled evert

Standing *at* a horizon while projecting outward through one fixed section lift creates a persistent geometric illusion: the observed world appears as an **extended sphere** centered on the observer's own coordinates, with distance and discrepancy radiating away from "here."

When multiple independent readers or stations pool their retained kernel residuals, that apparent center dissolves—echoing the vertex transitivity of `GL(3,2)` (`[A10]`) and the radius-free 14-triangle closed surface (`[A13]`). Instead of an outward shell centered on a single vantage point, the reading behaves like a **bowled evert** (complement eversion): the surrounding medium and the observer's own omitted degrees of freedom fold back into every local measurement.

### Governance and AI–human parallel

The additional parity check in the eight-bit code detects every two-flip crossing. Across its 448 trials, each of the 112 received words at distance two has four possible sources. Identifying the source requires evidence that distinguishes those four. Independent review of decisions made from such observations is discussed in [ETHICAL_USE.md](ETHICAL_USE.md).
