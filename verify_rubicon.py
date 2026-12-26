#!/usr/bin/env python3
"""Check the [7,4,3]/[8,4,4] finite code, replay the numerical comparisons, and test the registered ISW expression.

Separates exact finite-code invariants (Section A & Section C, each paired with
its failing twin) from isolated-row floating-point comparisons (Section B) and
analytic properties of the registered ISW model (Section D).

    python3 -I verify_rubicon.py

Standard library only. Integers and exact fractions for everything about the
code. The numerical comparisons, simulations, and model evaluations use floating point.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, exp, log
import os
from random import Random

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit(
        "REFUSED: verify_rubicon.py must not run with -O or PYTHONOPTIMIZE "
        "(assertions and debug guards must remain enabled)."
    )

FAILED = []


def ok(tag, holds, what):
    print(f"  {'ok    ' if holds else 'BROKEN'} [{tag}] {what}")
    if not holds:
        FAILED.append(tag)


# --------------------------------------------------------------------------
# A. The code. H is the 3x7 binary parity-check matrix; a word is in the
#    code when all three checks are even.
# --------------------------------------------------------------------------
H = ((1, 1, 0, 1, 1, 0, 0), (1, 0, 1, 1, 0, 1, 0), (0, 1, 1, 1, 0, 0, 1))
WORDS = list(product((0, 1), repeat=7))


def syndrome(x, h=H):
    return tuple(sum(a * b for a, b in zip(row, x)) % 2 for row in h)


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def add(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


CODE = [x for x in WORDS if syndrome(x) == (0, 0, 0)]
CODESET = set(CODE)
print("A. The code")
PRINTED = """0000000 0100101 1000110 1100011 0001111 0101010 1001001 1101100
             0010011 0110110 1010101 1110000 0011100 0111001 1011010 1111111""".split()
ok("A0", {tuple(int(ch) for ch in w) for w in PRINTED} == CODESET,
   "the sixteen words printed on the front page are exactly the words that pass the three checks")
ok("A0-twin", {tuple(int(ch) for ch in w) for w in PRINTED[:-1] + ["1111110"]} != CODESET,
   "twin: with one position of one printed word changed, they are not")
ok("A1", len(CODE) == 16 and len(WORDS) - len(CODE) == 112, "16 of the 128 seven-bit words pass all three checks; 112 do not")
ok("A2", all(add(x, y) in CODESET for x in CODE for y in CODE)
   and min(dist(x, y) for x, y in combinations(CODE, 2)) == 3,
   "the sum of two code words is a code word, and two different code words differ in at least 3 places")
ball = {c: [w for w in WORDS if dist(w, c) <= 1] for c in CODE}
ok("A3", all(len(b) == 8 for b in ball.values()) and len({w for b in ball.values() for w in b}) == 128,
   "every word is within one flip of exactly one code word: 16 groups of 8, nothing left over")


def nearest(w):
    return min(CODE, key=lambda c: dist(w, c))


single = [(c, i) for c in CODE for i in range(7)]
double = [(c, i, j) for c in CODE for i, j in combinations(range(7), 2)]


def flip(c, *idx):
    w = list(c)
    for i in idx:
        w[i] ^= 1
    return tuple(w)


ok("A4", len(single) == 112 and all(nearest(flip(c, i)) == c for c, i in single),
   "one flipped bit is always put back: 112 of 112")
ok("A4-twin", len(double) == 336 and all(nearest(flip(c, i, j)) != c for c, i, j in double),
   "twin: two flipped bits are never put back; all 336 land on a different code word")

autos = [p for p in permutations(range(7)) if all(tuple(c[p[i]] for i in range(7)) in CODESET for c in CODE)]
ok("A5", len(autos) == 168, "168 of the 5040 reorderings of the seven positions map the code onto itself (counted, not quoted)")
weights = [sum(1 for c in CODE if sum(c) == w) for w in range(8)]
ok("A6", weights == [1, 0, 0, 7, 7, 0, 0, 1], "weights of the 16 code words: 1, 0, 0, 7, 7, 0, 0, 1")

dual = [x for x in WORDS if all(sum(a * b for a, b in zip(x, c)) % 2 == 0 for c in CODE)]
ext = [c + (sum(c) % 2,) for c in CODE]
ext_dual = [x for x in product((0, 1), repeat=8) if all(sum(a * b for a, b in zip(x, c)) % 2 == 0 for c in ext)]
ok("A7", len(dual) == 8 and set(dual) != CODESET,
   "the length-7 code is not self-dual; its dual has 8 words")
ok("A7-repair", set(ext_dual) == set(ext) and min(sum(c) for c in ext if any(c)) == 4,
   "what is its own dual is the code with one overall parity bit added: 16 words of length 8, least weight 4")

total = sum(sum(syndrome(x)) for x in WORDS)
other = ((1, 0, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0, 0))     # three checks that read one bit each
ok("A8", total == 192, "the checks that fail, summed over all 128 words: 192")
ok("A8-twin", sum(sum(syndrome(x, other)) for x in WORDS) == 192,
   "BOUNDED: twin: three checks that each read a single bit also give 192. It is a count that holds for any "
   "three nonzero checks (each fails for half of all words), not a quantity this code conserves")
# The same actual affine scene supplies constants, multiplicities and opposition.
def check_weight_moments(checks, d):
    weights = [sum((sum((a >> b & 1) * (x >> b & 1) for b in range(d)) + c) % 2
                   for a, c in checks) for x in range(1 << d)]
    mean = sum(map(Fraction, weights)) / len(weights)
    var = sum((w - mean)**2 for w in weights) / len(weights)
    balance = {a: sum(1 - 2*c for h, c in checks if h == a)
               for a in {h for h, _ in checks if h}}
    expected = sum(c for h, c in checks if not h) + Fraction(sum(bool(h) for h, _ in checks), 2)
    return (mean, var) == (expected, sum(Fraction(b*b, 4) for b in balance.values()))


ok("A8-affine", all(check_weight_moments(ch, d)
                    for d in range(4)
                    for ch in product(product(range(1 << d), (0, 1)), repeat=3)),
   "mean and variance agree on every ordered triple of affine checks on up to three free bits")
ok("A9", tuple(sum(row) for row in H) == (4, 4, 4),
   "over ordinary integers each row of H sums to 4, so the all-ones codeword is not in the integer nullspace of H^T H")
col3 = [i for i in range(7) if all(row[i] for row in H)][0]
ok("A10", {p.index(col3) for p in autos} == set(range(7)),
   "BOUNDED: the one position read by all three checks is moved to every one of the seven positions by some "
   "symmetry of the code, so nothing in the code singles it out; calling it 'when' is a labelling")
ratios = [Fraction(2 ** r - 1 - r, 2 ** r - 1) for r in range(1, 6)]
ok("A11", ratios == [Fraction(0), Fraction(1, 3), Fraction(4, 7), Fraction(11, 15), Fraction(26, 31)],
   "the share of free positions at 1 to 5 checks: 0, 1/3, 4/7, 11/15, 26/31; the first version's two 'bases' "
   "4/7 and 11/15 are the third and fourth of one family")

cols = [tuple(row[i] for row in H) for i in range(7)]
lines = {frozenset((i, j, cols.index(add(cols[i], cols[j])))) for i, j in combinations(range(7), 2)}
ok("A12", len(lines) == 7 and all(sum(1 for l in lines if {i, j} <= l) == 1 for i, j in combinations(range(7), 2)),
   "the seven positions lie on 7 lines of three, and any two positions lie on exactly one line")
triples = [frozenset(t3) for t3 in combinations(range(7), 3)]
ok("A12-twin", len(triples) == comb(7, 3) == 35 and sum(1 for t3 in triples if t3 not in lines) == 28,
   "twin: the other 28 of the 35 triples are not lines")

# Visit each half of a square clockwise. Sorting a face later preserves
# which vertices meet, while dropping the signs of its three edges.
oriented_1 = [(i, (i + 3) % 7, (i + 1) % 7) for i in range(7)]
oriented_2 = [(i, (i + 2) % 7, (i + 3) % 7) for i in range(7)]
family_1 = [tuple(sorted(f)) for f in oriented_1]
family_2 = [tuple(sorted(f)) for f in oriented_2]
faces = family_1 + family_2
edges = {frozenset(e) for f in faces for e in combinations(f, 2)}


def signed_boundary(triangles):
    counts = {}
    for a, b, c in triangles:
        for u, v in ((a, b), (b, c), (c, a)):
            edge = (min(u, v), max(u, v))
            counts[edge] = counts.get(edge, 0) + (1 if u < v else -1)
    return {edge: count for edge, count in counts.items() if count}


def one_ring(v):
    """The faces around v, followed edge to edge, close into a single ring."""
    around = [set(f) - {v} for f in faces if v in f]
    ring, at = [around[0]], next(iter(around[0]))
    while True:
        nxt = [a for a in around if at in a and a not in ring]
        if not nxt:
            break
        ring.append(nxt[0])
        at = next(iter(nxt[0] - {at}))
    return len(ring) == len(around) == 6


oriented_faces = oriented_1 + oriented_2
flipped = [oriented_faces[0][::-1], *oriented_faces[1:]]
ok("A13", len(set(faces)) == 14 and len(edges) == 21
   and all(sum(1 for f in faces if e <= set(f)) == 2 for e in edges) and all(one_ring(v) for v in range(7))
   and not signed_boundary(oriented_faces)
   and not signed_boundary(f[::-1] for f in oriented_faces)
   and [tuple(sorted(f)) for f in flipped] == faces
   and signed_boundary(flipped) == {(0, 3): -2, (1, 3): 2, (0, 1): 2}
   and 7 - 21 + 14 == 0,
   "seven points, all 21 pairs joined, 14 triangles, every edge on exactly two of them and the triangles round "
   "each point closing into one ring: a closed surface with 7 - 21 + 14 = 0, and no radius anywhere in it")
def a_plane(family):
    return all(sum(1 for f in family if {i, j} <= set(f)) == 1 for i, j in combinations(range(7), 2))


ok("A13-planes", a_plane(family_1) and a_plane(family_2),
   "the 14 triangles are two sevens, and each seven is by itself a plane of lines: any two points on exactly one of its triangles")
ok("A13-twin", not a_plane(faces),
   "twin: the fourteen together are not a plane; every pair of points lies on two of them")

H15 = [tuple((c >> b) & 1 for c in range(1, 16)) for b in range(4)]          # columns are 1..15 in binary; row 3 is the top bit
low = [c for c in range(15) if not H15[3][c]]                               # the 7 positions whose top bit is 0
held = {tuple(w[c] for c in low) for w in product((0, 1), repeat=7)
        if all(sum(H15[b][c] * w[k] for k, c in enumerate(low)) % 2 == 0 for b in range(4))}
unread = sum(1 for w in product((0, 1), repeat=15) if all(sum(H15[b][c] * w[c] for c in range(15)) % 2 == 0 for b in range(3)))
ok("A14", len(held) == 16 and min(sum(w) for w in held if any(w)) == 3,
   "holding at zero the eight positions of the length-15 code read by the top check leaves 16 words "
   "of length 7 with least weight 3: the length-7 code")
ok("A14-twin", unread == 4096,
   "twin: leaving the top check unread instead keeps every length-15 word passing the other three checks: "
   "4096 words, a strictly larger code")

# --------------------------------------------------------------------------
# B. Isolated-row numerical comparisons: (name, measured value, base, exponent)
# --------------------------------------------------------------------------
BASES = {"R3_check": Fraction(3, 7), "R3_info": Fraction(4, 7), "R3_cross": Fraction(12, 49),
         "R4_check": Fraction(4, 15), "R4_info": Fraction(11, 15), "R4_cross": Fraction(44, 225)}
ROWS = [
    ("mass step", 0.033, "R4_info", 11), ("H0 tension, fractional", 0.0831, "R4_info", 8),
    ("H0 Planck uncertainty", 0.0074, "R4_cross", 3), ("H0 SH0ES uncertainty", 0.0142, "R3_check", 5),
    ("strong coupling uncertainty", 0.0076, "R4_cross", 3), ("CMB temperature uncertainty", 2.09e-4, "R3_check", 10),
    ("Earth g surface variation", 0.007, "R4_info", 16), ("fine structure 1/alpha", 137.036, "R4_cross", -3),
    ("strong coupling", 0.1179, "R4_info", 7), ("matter density", 0.315, "R3_info", 2),
    ("baryon to matter ratio", 0.157, "R4_info", 6), ("tau to muon mass ratio", 16.817, "R3_cross", -2),
    ("weak mixing angle", 0.23122, "R3_cross", 1), ("G Birge ratio", 5.0, "R4_cross", -1),
    ("top to Higgs mass ratio", 1.379, "R4_info", -1), ("muon g-2 uncertainty", 1.27e-7, "R4_check", 12),
    ("alpha uncertainty", 1.5e-10, "R4_info", 73),
]
EXACT = [("G expansion factor", 2.5, Fraction(5, 2)), ("W to Z mass ratio", 0.8814, Fraction(7, 8))]
MENU = sorted({(float(b) ** n, k, n) for k, b in BASES.items() for n in range(-80, 81) if n})


def off(pred, meas):
    return abs(pred - meas) / meas * 100


def best(meas):
    return min(MENU, key=lambda m: off(m[0], meas))


print("\nB. The measurements")
print("   Scope boundary: B2 to B5 and B7-twin score each row in isolation against independent floating-point draws, dropping shared relations across rows (e.g. 11/15 in B5/B6, shared Omega_m). They are isolated-row comparisons, not joint verdicts; the exact arithmetic of B1, B1-fix, B6, and the five measured values of B7 stands.")
offs = [off(float(BASES[k]) ** n, m) for _, m, k, n in ROWS] + [off(float(p), m) for _, m, p in EXACT]
avg = sum(offs) / len(offs)
ok("B1", len(offs) == 19 and abs(avg - 1.60) < 0.01,
   f"the nineteen assignments recomputed: average offset {avg:.2f}%")
ok("B1-fix", abs(off(7 / 8, 0.8814) - 0.73) < 0.01,
   "7/8 against 0.8814 is 0.73% off, giving the 19-row mean offset of 1.60%")
is_best = [off(float(BASES[k]) ** n, m) <= off(best(m)[0], m) + 1e-12 for _, m, k, n in ROWS]
ok("B2", all(is_best),
   "BOUNDED: every one of the seventeen power assignments is the closest value the whole menu offers "
   "(six bases, whole exponents from -80 to 80). The first version called them deduced, with no fitting; "
   "a deduced exponent and a best-fit exponent cannot be told apart from these rows")

# The question not asked: the same menu against numbers that mean nothing.
rng = Random(142857)
lo, hi = log(1e-10), log(200.0)


def meaningless():
    return exp(rng.uniform(lo, hi))


sample = []
for _ in range(4000):
    t = meaningless()
    sample.append(off(best(t)[0], t))
sample.sort()
typical = sample[len(sample) // 2]
power_avg = sum(offs[:17]) / 17
trials, hits = 20000, 0
for _ in range(trials):
    pick = [sample[rng.randrange(len(sample))] for _ in range(17)]
    hits += sum(pick) / 17 <= power_avg
p_fixed = hits / trials
ok("B3", 3.0 < typical < 5.0 and p_fixed < 0.001,
   f"a log-uniform draw between 1e-10 and 200 is matched by the menu to within {typical:.2f}% "
   f"half the time and to within {sample[int(len(sample) * 0.9)]:.2f}% nine times in ten; the seventeen rows average "
   f"{power_avg:.2f}%. In {hits} of {trials} simulated trials, seventeen draws did at least as well. "
   "This frequency is conditional on the stated sampling model.")


def p_screened(k):
    """Chance that the best 17 of k meaningless numbers average at least as well as the rows."""
    h = 0
    for _ in range(4000):
        pick = sorted(sample[rng.randrange(len(sample))] for _ in range(k))[:17]
        h += sum(pick) / 17 <= power_avg
    return h / 4000


p25, p30, p40 = p_screened(25), p_screened(30), p_screened(40)
ok("B4", p_fixed < 0.01 < p30 < p40,
   f"BOUNDED: keeping the best seventeen of 25, 30 or 40 draws gives simulated frequencies "
   f"{p25:.2f}, {p30:.2f}, {p40:.2f}. "
   "The first version keeps no record of how many were looked at, so its 'p < 0.00001' and '9.3 sigma' cannot be stated")

root_lo, root_hi = 0.023 ** (1 / 11), 0.043 ** (1 / 11)
round_ppm = (0.0335 ** (1 / 11) - 0.0325 ** (1 / 11)) / (11 / 15) * 1e6
ok("B5", root_lo < 11 / 15 < root_hi and round_ppm > 2000,
   f"BOUNDED: the 'irrational base 0.73336, 30 parts per million from 11/15' is the eleventh root of 0.033. "
   f"That measurement is 0.033 plus or minus 0.010, whose eleventh roots run from {root_lo:.4f} to {root_hi:.4f}; "
   f"rounding to two figures alone moves the root by {round_ppm:.0f} parts per million")
h0 = 67.4 * (1 + (11 / 15) ** 8)
ok("B6", abs(h0 - 73.04) < 0.005,
   f"arithmetic kept: 67.4 x (1 + (11/15)^8) = {h0:.2f} against 73.0 measured. The exponent 8 is the menu's best fit "
   "for that row (B2); the deposited copy declares it a postulate, which is one fitted number honestly named")

# Five-bin ISW cross-correlation amplitudes and quoted errors.
ISW = [(1.1521e-05, 5.5569e-05), (-2.8673e-06, 7.0982e-05), (-8.8624e-06, 7.3278e-05),
       (-3.0645e-06, 6.6477e-05), (-1.5830e-06, 6.3911e-05)]
snr = [a / e for a, e in ISW]
sum_sq_standardized = sum(s * s for s in snr)
hundredths = [round(100 * value) for value in snr]
lower = sum(max(0, 2 * abs(n) - 1)**2 for n in hundredths) / 40000
upper = sum((2 * abs(n) + 1)**2 for n in hundredths) / 40000
ok("B7", hundredths == [21, -4, -12, -5, -2] and round(sum_sq_standardized, 3) == 0.062
   and 0.052 < lower <= sum_sq_standardized <= upper and sum(n*n for n in hundredths) == 630,
   f"OUTCOME: the five measured cross-correlations are {', '.join(f'{s:+.2f}' for s in snr)} of their own errors; "
   f"the sum of their squared standardized amplitudes is {sum_sq_standardized:.3f}. "
   "Testing the registered signal jointly requires the survey response and covariance across bins.")
ok("B7-twin", sum(1 for s in snr if s < 0) == 4,
   "BOUNDED: twin: four of the five signs are negative; counting signs chosen post-hoc cannot independently validate a sign-flip model.")

# --------------------------------------------------------------------------
# C. Exact integer routing, [8,4,4] split-exact decomposition, carrier-bias
#    separation, and chart reconciliation (zero floats, each with a twin).
# --------------------------------------------------------------------------
print("\nC. Exact routing, [8,4,4] split-exact decomposition, carrier-bias boundary, and chart reconciliation")


def syn_int(word7):
    """3-bit syndrome integer (0..7) of a 7-bit integer under H."""
    bits = [(word7 >> (6 - i)) & 1 for i in range(7)]
    s = syndrome(bits)
    return (s[0] << 2) | (s[1] << 1) | s[2]


def route_edge_out(body, perm=None):
    """XOR-conservative syndrome routing (RX_EDGE_OUT): each off-codeword slot
    routes into the channel named by its syndrome (or perm[s-1]); codewords stay local."""
    out = [0] * 7
    for i, w in enumerate(body):
        s = syn_int(w)
        ch = (perm[s - 1] if perm else (s - 1)) if s != 0 else i
        out[ch] ^= w
    return out


def fold_xor(vec):
    acc = 0
    for v in vec:
        acc ^= v
    return acc


sample_bodies = [[(base + 19 * i) & 0x7F for i in range(7)] for base in range(0, 128, 3)]
ctrl_perms = [(6, 5, 4, 3, 2, 1, 0), (2, 0, 5, 1, 6, 3, 4), (4, 1, 6, 0, 3, 5, 2)]
ok("C1", all(fold_xor(route_edge_out(b)) == fold_xor(b) for b in sample_bodies)
   and all(fold_xor(route_edge_out(b, p)) == fold_xor(b) for p in ctrl_perms for b in sample_bodies),
   "XOR-conservative routing (RX_EDGE_OUT): total XOR fold is 100% invariant under canonical and control orientations")
bad_routed = route_edge_out(sample_bodies[1])
bad_routed[0] ^= 1
ok("C1-twin", fold_xor(bad_routed) != fold_xor(sample_bodies[1]),
   "twin: corrupting one routed channel breaks total XOR conservation")

# Split-exact [8,4,4] decomposition:
#   projected image        = (syndrome, overall_parity)
#   section lift           = right-inverse representative in F_2^8
#   retained kernel residual = x ^ section_lift (lies in the extended code)
EXT_CODE = [sum(bit << (7 - i) for i, bit in enumerate(c)) for c in ext]
EXT_SET = set(EXT_CODE)


def q8(x):
    """Forward projection q: F_2^8 -> (syndrome_3bit, overall_parity_1bit)."""
    s = syn_int(x >> 1)
    p = bin(x).count("1") & 1
    return (s, p)


# Right-inverse section s: choose the lexicographically smallest 8-bit lift in each fiber.
SECTION_S = {}
for x in range(256):
    y = q8(x)
    if y not in SECTION_S:
        SECTION_S[y] = x


def decompose8(x):
    projected_image = q8(x)
    section_lift = SECTION_S[projected_image]
    kernel_residual = x ^ section_lift
    return projected_image, section_lift, kernel_residual


def nearest8(x):
    dmin = min(bin(x ^ c).count("1") for c in EXT_CODE)
    cands = [c for c in EXT_CODE if bin(x ^ c).count("1") == dmin]
    return dmin, cands


all_recompose = all(
    q8(decompose8(x)[1]) == decompose8(x)[0]
    and (decompose8(x)[1] ^ decompose8(x)[2]) == x
    and decompose8(x)[2] in EXT_SET
    for x in range(256)
)
d_counts = {0: 0, 1: 0, 2: 0}
for x in range(256):
    d_counts[nearest8(x)[0]] += 1
ok("C2", all_recompose and d_counts == {0: 16, 1: 128, 2: 112},
   "split-exact [8,4,4] decomposition: q(section_lift)=projected_image, section_lift^retained_kernel_residual=x, "
   "retained_kernel_residual in code for all 256 states (16 codewords, 128 single-bit, 112 detected 2-bit horizon states)")
d_6f, cands_6f = nearest8(0x6F)
ok("C2-twin", d_6f == 2 and len(cands_6f) == 4,
   "twin: state 0x6f sits at distance 2 from 4 tied codewords (detected horizon, unroutable) while its section lift remains total")

# Carrier-bias separation: unordered Hamming distance vs ordered magnitude shift.
lsb_shift = abs((0 ^ 1) - 0)          # flip bit 0: Hamming dist 1, integer jump 1
msb_shift = abs((0 ^ (1 << 6)) - 0)   # flip bit 6: Hamming dist 1, integer jump 64
ok("C3", bin(0 ^ 1).count("1") == bin(0 ^ (1 << 6)).count("1") == 1 and msb_shift == 64 * lsb_shift,
   "carrier-bias law: flipping bit 0 (shift 1) and bit 6 (shift 64) are both Hamming distance 1; unordered parity carriers cannot directly represent ordered magnitudes")
ok("C3-twin", lsb_shift != msb_shift,
   "twin: an ordered integer carrier separates bit 0 from bit 6 by a factor of 64 where Hamming distance sees zero difference")

# The same code in the chart the sibling repositories write it in. There, bit j of a 7-bit integer is
# position j + 1 and the syndrome is the XOR of the positions that are set (kernels: epoch_stream.h;
# axioms: hamming743_decode; prismatic-lens: the parity masks 0x55, 0x66, 0x78; dossiers: the workspace
# chart). Here H is the first version's matrix and syn_int reads the integer most significant bit first.
# The single-bit syndromes name where each bit goes: carried there, the two charts are one code.
LABEL = [syn_int(1 << b) for b in range(7)]


def positional_syndrome(word7):
    s = 0
    for j in range(7):
        if (word7 >> j) & 1:
            s ^= j + 1
    return s


def to_positional(word7):
    return sum(1 << (LABEL[b] - 1) for b in range(7) if (word7 >> b) & 1)


carried = sum(syn_int(w) == positional_syndrome(to_positional(w)) for w in range(128))
uncarried = sum(syn_int(w) == positional_syndrome(w) for w in range(128))
code7 = {w for w in range(128) if syn_int(w) == 0}
positional_code = {w for w in range(128) if positional_syndrome(w) == 0}
ok("C4", LABEL == [1, 2, 4, 7, 3, 5, 6] and sorted(map(to_positional, range(128))) == list(range(128))
   and carried == 128 and {to_positional(w) for w in code7} == positional_code,
   f"one code in two charts: integer bits 0..6 carry syndromes {LABEL}; moving each bit to the position its "
   f"syndrome names turns this syndrome into the positional one on {carried}/128 words and these 16 code words "
   "into the positional chart's 16, the chart kernels, axioms, prismatic-lens and dossiers use")
ok("C4-twin", uncarried == 16 and len(code7 & positional_code) == 4,
   f"twin: read as the same integers without the move, the two syndromes agree on {uncarried}/128 words "
   f"({128 - uncarried}/128 differ) and the two sets of 16 code words share {len(code7 & positional_code)}")

# C5. In positional coordinates, keep the full correction, not just its syndrome.
from functools import lru_cache
from operator import xor
from functools import reduce

sections = {}
for seats in combinations(range(7), 3):
    basis = sum(1 << i for i in seats)
    solves = {positional_syndrome(w): w for w in range(128) if not w & ~basis}
    if len(solves) == 8:
        sections[basis] = tuple(solves[s] for s in range(8))
ok("C5", len(sections) == 28 and all(
    {w ^ solve[positional_syndrome(w)] for w in range(128)} == positional_code
    for solve in sections.values()), "28 correction bases produce the same 16 completed records")
for a,b in combinations(sections,2):
    comparison = {sections[a][i] ^ sections[b][i] for i in range(8)}
    if comparison != {w for w in positional_code if not w & ~(a|b)}:
        raise AssertionError("wrong joint return space")
    for i in range(8):
        if (sections[a][i] == sections[b][i]) != (sections[a][i] & ~b == 0):
            raise AssertionError("overlap did not determine agreement")


@lru_cache(None)
def can_identify(candidates, remaining):
    if len(candidates) <= 1:
        return True
    if remaining == 0:
        return False
    for probe in range(1,8):
        groups = {}
        for b in candidates:
            groups.setdefault(sections[b][probe], []).append(b)
        if len(groups) > 1 and all(can_identify(tuple(g),remaining-1) for g in groups.values()):
            return True
    return False


ok("C5-twin", not can_identify(tuple(sections),2) and can_identify(tuple(sections),3),
   "two adaptive full responses can still tie, three independent probes suffice")
# C6. One answer per incident. Bit i of a split records basis i's reply.
def parity(x):
    return bin(x).count("1") % 2


rules = tuple(sections)
whole = (1 << len(rules)) - 1
splits = {}
for syndrome, mask in product(range(1,8), range(128)):
    a = sum(parity(mask & sections[b][syndrome]) << i for i,b in enumerate(rules))
    if a and a != whole:
        splits.setdefault(min(a,whole^a), (syndrome,mask))
questions = tuple(splits)


def fits(c, depth):
    return bin(c).count("1") <= 2**depth


def fixed(groups, depth, start=0):
    if all(fits(c,0) for c in groups):
        return True
    if not depth:
        return False
    for j in range(start,len(questions)):
        a = questions[j]
        children = [d for c in groups for d in (c&a,c&~a) if d]
        if all(fits(d,depth-1) for d in children) and fixed(children,depth-1,j+1):
            return True
    return False


@lru_cache(None)
def decision(c, depth):
    if not fits(c,depth):
        return None
    if fits(c,0):
        return rules[c.bit_length()-1]
    for a,(s,m) in splits.items():
        if m & (m-1):
            continue
        pos = sum(1<<i for i,b in enumerate(rules) if parity(sections[b][s]&m))
        if not c&pos or not c&~pos:
            continue
        zero = decision(c&~pos,depth-1)
        if zero is not None:
            one = decision(c&pos,depth-1)
            if one is not None:
                return (s,m,zero,one)
    return None


tree = decision(whole,5)
six = [(j,1 << (j-1)) for j in range(1,7)]
ok("C6", len(splits)==105 and len({tuple(parity(row[s]&m) for s,m in six)
    for row in sections.values()})==28 and not fixed([whole],5),
    "105 distinct binary partitions, six fixed questions suffice and five fail")
paths = {}
for b,row in sections.items():
    node = tree
    path = ''
    while isinstance(node,tuple):
        s,m,left,right = node
        bit = parity(row[s]&m)
        path += str(bit)
        node = (left,right)[bit]
    if node != b or len(path)>5:
        raise ArithmeticError("wrong rule at leaf")
    paths[b] = path
ok("C6-twin", len(set(paths.values()))==28 and 2**4 < len(rules),
   "five adaptive bits recover all 28 rules, four bits cannot")
print("C6 (syndrome, mask, zero, one), leaves are basis masks:", tree)

for size in range(8):
    for probes in combinations(range(1,8),size):
        signatures = {tuple(solve[i] for i in probes) for solve in sections.values()}
        span = {reduce(xor, subset, 0) for n in range(size+1) for subset in combinations(probes,n)}
        if (len(signatures) == 28) != (len(span) == 8):
            raise AssertionError("incorrect separating probe criterion")

# This tests an approximate model calculation, not an observed signal.
from runpy import run_path
isw = run_path(os.path.join(os.path.dirname(__file__), "isw_prediction.py"))
f, slope = isw["relative_enhancement"], isw["relative_log_slope"]
ok("D1", all(f(z) > 0 and slope(z) < 0 for z in (0, .1, .5, 1, 1.5, 2, 3, 10))
   and slope(21.246) < 0 < slope(21.247) and f(30) > f(21.247),
   "model calculation: descending positive registered excess, turning point in mathematical continuation")

# These are point samples in the registered calculator's signal table.
# The neighbouring bin percentages depend on all samples in each bin.
point_excess = []
for z in (0.5, 0.7, 2.0):
    baseline = isw["isw_kernel_lcdm"](z)
    modified = isw["isw_kernel_ogsi"](z)
    point_excess.append(format(100 * (modified / baseline - 1), ".2f"))
ok("D2", point_excess == ["2.02", "1.79", "0.61"],
   f"registered point excesses (%) at z = 0.5, 0.7 and 2.0: {', '.join(point_excess)}")

print()
if FAILED:
    raise SystemExit(f"FAIL  {len(FAILED)} statement(s) broken: {', '.join(FAILED)}")
print("PASS  every statement holds and every twin fails as it should.")
print("Exact finite-code checks: A0–A14, C1–C6. Analytic ISW checks: D1–D2. Recomputed numerical checks: B1, B1-fix, B6, B7. Isolated-row comparisons (not joint verdicts): B2–B5, B7-twin.")
