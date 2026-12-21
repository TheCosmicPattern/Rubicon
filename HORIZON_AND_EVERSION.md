# Horizon, Crossing, and Bowled Eversion

This document separates three kinds of material that earlier drafts mixed together:

- **Tier 1 — Exact arithmetic and finite-code geometry**, verified directly in [`verify_rubicon.py`](verify_rubicon.py) using standard-library integer and rational arithmetic.
- **Tier 2 — Measured multi-station and tracking reductions**, cited from published space-mission reductions and documented corpus tables without claiming they are derived from finite codes.
- **Tier 3 — Conceptual synthesis**, explicitly marked as non-deductive interpretive framing rather than a mathematical theorem or physical law.

Nothing in Tier 1 proves Tier 2 or Tier 3. The separation is intentional: exact discrete geometry supplies a clear diagnostic vocabulary for horizons, aliasing, and retained remainders without overclaiming physical or institutional deduction.

---

## Tier 1 — Exact Arithmetic and Code Geometry

Every finite-code claim below carries its verification tag from [`verify_rubicon.py`](verify_rubicon.py).

### 1. Offset-sum recovery and unavoidable carry

Distributing an integer total `6` across `4` uniform grid intervals cannot produce four equal integer steps. The unique balanced allocation **multiset** is two 1s and two 2s, summing to 6. The displayed sorted placement (1,1,2,2) is one of six ordered allocations; its particular seam is not determined until an ordering rule is supplied. A retained step-change identifies a seam in that chosen placement; it does not locate a unique seam from the total alone. Retaining the exact step-change rather than smoothing it away recovers the seam location directly.

### 2. Split-epimorphism fiber inversion

Let `q: X -> Y` be a surjective homomorphism of additive abelian groups and `s: Y -> X` a section satisfying `q(s(y)) = y` for every `y` in `Y` (the section need not be additive). For an arbitrary surjection of sets, retain the actual fibre instead: there is no intrinsic subtraction or common kernel. Every state `x` in `X` decomposes losslessly into its **section lift** and its **retained kernel residual**:

```text
x = section_lift(projected_image(x)) + retained_kernel_residual(x)
```

Over the 8-bit extended Hamming space `F_2^8` (`[C2]`), addition is bitwise XOR (`^`):

```text
projected_image          = q(x) = (syndrome_3bit, overall_parity_1bit)
section_lift             = s(projected_image)
retained_kernel_residual = x ^ section_lift     (always lies in ker(q) = [8,4,4])
x                        = section_lift ^ retained_kernel_residual
```

Standing inside the projected image `Y` and lifting back through one fixed section `s` makes `s(q(x))` look like the whole state, hiding the entire fiber `ker(q)` behind an apparent boundary. When a second observer uses a different valid section `s'`, the projected image `y = q(x)` stays invariant while the **section-shift cocycle**

```text
delta(s, s'; y) = s(y) - s'(y)   (or s(y) ^ s'(y) over F_2^8)
```

moves strictly inside `ker(q)`. What looks fixed from one lift is revealed as frame-dependent as soon as two sections are compared.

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

Thus `70 = 56 + 14` splits the balanced half-weight subsets into `14` zero-syndrome codewords and `56` noncodewords. A different question is whether the bitwise intersection of two codewords is itself an admitted word. For both the seven- and eight-place codes exactly 88 of 256 ordered pairs satisfy this, because their admissible supports permit no three disjoint nonzero codewords and only complementary nonzero disjoint pairs. [Derive the common count](https://github.com/TheCosmicPattern/dossiers/blob/5b7a31c88d6b8da0be04b8001776cb3982549e91/PRESENTATION/PRES_15_RELATION_AND_COINCIDENCE_WITH_AND_DOSSIER.md#how-this-arises-within-the-joint-system). The shared count does not erase the different distances or correction radii. Across all `30 = 5,040 / 168` coordinate relabelings of `[8,4,4]`, the `30` centered packing incidence vectors split into two regular `14`-simplices inside the $C_4 = 14$-dimensional triple-invisible kernel (`70` 4-sets minus `56` triple constraints), with `105` six-block overlaps indexing all `105` perfect matchings of eight positions; see the [Atlas chart-and-cleave compass](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves) for how chart-stable invariants and chart-indexed coordinates navigate across all `30` charts.

---

## Tier 2 — Measured Multi-Station and Tracking Data

The measurements summarized below are empirical space-mission and radio-tracking reductions, **not** mathematical deductions from `[7,4,3]` or `[8,4,4]`.

> **Data provenance note:** The two reduced heliosphere summary tables (Parker Solar Probe / outer-heliosphere radial ladder and the Ulysses five-zone latitude scan) are documented by contract in the broader project corpus and are **not** bundled as raw datasets in this repository. They are recorded here as published/mission empirical context illustrating how single-station extrapolation diverges from multi-station co-change measurements.

### 1. Earth-to-Voyager 1 Doppler range-rate split

In deep-space radio Doppler tracking of Voyager 1, an observed range-rate of `33.1 km/s` splits into `16.2 km/s` from Earth's orbital line-of-sight velocity and `16.88 km/s` from the spacecraft's motion. Doppler frequency shift reads the velocity projection accurately while leaving the integer carrier-wavelength range level unread in the frequency channel alone—a direct physical example of a projective reading that leaves a well-defined fiber coordinate outside a single measurement channel.

### 2. Heliosphere multi-station ladder (`0.41 -> 104.43 AU`) and Ulysses latitude scan

The historical reduction compares the median predicted and observed winding, expressed as the tangent of the spiral angle. Its [saved results](https://github.com/TheCosmicPattern/dossiers/blob/c0a32d8/shipping_pack/norms_whole_exchange_closure_results.json#L474-L485) retain both values for Earth and Neptune. At Earth the prediction is 1.03024 and the observation is 1.08333, so the model gives about 95% of the observed value. At Neptune the corresponding ratio is about 25. For the last two rows the record gives the ratios directly. An independent reduction requires the underlying observations and predictions at each station.

| Regime / station benchmark | Heliocentric distance | 1D radial projection (`pred / obs`) |
| :--- | :--- | :--- |
| Inner heliosphere (Parker Solar Probe anchor) | `0.41 AU` | baseline inner anchor |
| Earth orbit | `1.00 AU` | `0.951` |
| Neptune encounter | `29.415 AU` | `25.19` |
| Pre-termination-shock outer heliosphere | `80.51 AU` | `29.84` |
| Heliosheath (Voyager 2) | `104.43 AU` | `56.33` |

The historical five-zone Ulysses reduction reports a polar-to-equatorial speed ratio of 1.8343 across 9,840 hours. The result depends on which hours enter the reduction. In the [1994](https://spdf.gsfc.nasa.gov/pub/data/ulysses/plasma/swoops/ion/hour/hourav_1994.asc) and [1995](https://spdf.gsfc.nasa.gov/pub/data/ulysses/plasma/swoops/ion/hour/hourav_1995.asc) SWOOPS hourly data, take the interval from the first latitude at or below −80° through the last at or above +80°. Require positive proton density and nonnegative alpha density, and exclude hours 11–17 inclusive on day 52 of 1994. This retains 8,000 hourly records.

For each record, speed is the magnitude of its three velocity components. The median speeds are 763.21 km/s below −60°, 423.10 km/s from −20° inclusive to +20° exclusive, and 783.16 km/s at or above +60°. The mean of the two polar medians divided by the equatorial median is **1.827417**. Moving the time-window crossings to −75° and +75° keeps the same latitude zones and equatorial median, admits 9,635 hours, and yields **1.832983**. Both windows show faster polar wind. Neither reproduces the historical selection.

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
