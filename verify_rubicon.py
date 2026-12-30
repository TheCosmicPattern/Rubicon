#!/usr/bin/env python3
"""Check the [7,4,3]/[8,4,4] finite code, replay the numerical comparisons, and test the registered ISW expression.

Separates exact finite-code invariants (A, C), arithmetic on the reported
decimals and conditional simulations (B), and properties of the registered
ISW model (D).

    python3 -I verify_rubicon.py [--ulysses DIR]

Standard library only. Integers and exact fractions for everything about the
code and for comparisons of recorded decimals. The simulated draws and
the kernels in the registered experiment use floating point.
"""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from pathlib import Path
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
# A second list in the verifier can agree with H even after the actual
# table loses a word. A shuffled table is fine. A duplicate is not.
guide = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
start, end = "<!-- words-start -->", "<!-- words-end -->"
if guide.count(start) != 1 or guide.count(end) != 1 or guide.index(end) < guide.index(start):
    raise ValueError("missing or ambiguous word table")
table = guide.split(start)[1].split(end)[0].strip()
fence = chr(96)*3
if not table.startswith(fence+"text\n") or not table.endswith("\n"+fence):
    raise ValueError("the word table needs a single text block")
PRINTED = table.removeprefix(fence+"text\n").removesuffix("\n"+fence).split()


def agrees(words):
    return sorted(words) == ["".join(map(str, w)) for w in CODE]


ok("A0", agrees(PRINTED),
   "the sixteen words printed on the front page are exactly the words that pass the three checks")
ok("A0-twin", agrees(PRINTED[::-1]) and not agrees(PRINTED[:-1]+PRINTED[:1]) and
   not agrees(PRINTED+PRINTED[:1]) and not agrees(PRINTED[:-1]+["1111110"]),
   "order is free, but replacing, repeating or changing a word fails")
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


def check_weight_moments(checks, d):
    """Compare actual affine readings, including repeats and complements."""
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
# B. Keep decimal inputs intact. The menu assigns one power per row.
#    Whether several rows can share a single base is a different test.
# --------------------------------------------------------------------------
BASES = {}
for r in (3, 4):
    share = ratios[r-1]
    BASES[f"R{r}_info"] = share
    BASES[f"R{r}_check"] = 1-share
    BASES[f"R{r}_cross"] = share*(1-share)
ROWS = [
    ("mass step", "0.033", "R4_info", 11), ("H0 tension, fractional", "0.0831", "R4_info", 8),
    ("H0 Planck uncertainty", "0.0074", "R4_cross", 3), ("H0 SH0ES uncertainty", "0.0142", "R3_check", 5),
    ("strong coupling uncertainty", "0.0076", "R4_cross", 3), ("CMB temperature uncertainty", "2.09e-4", "R3_check", 10),
    ("Earth g surface variation", "0.007", "R4_info", 16), ("fine structure 1/alpha", "137.036", "R4_cross", -3),
    ("strong coupling", "0.1179", "R4_info", 7), ("matter density", "0.315", "R3_info", 2),
    ("baryon to matter ratio", "0.157", "R4_info", 6), ("tau to muon mass ratio", "16.817", "R3_cross", -2),
    ("weak mixing angle", "0.23122", "R3_cross", 1), ("G Birge ratio", "5.0", "R4_cross", -1),
    ("top to Higgs mass ratio", "1.379", "R4_info", -1), ("muon g-2 uncertainty", "1.27e-7", "R4_check", 12),
    ("alpha uncertainty", "1.5e-10", "R4_info", 73),
]
MENU = sorted(b**n for b in BASES.values() for n in range(-80, 81) if n)


def residual(pred, meas):
    return 100 * (pred - meas) / meas


print("\nB. The measurements")
print("   B2 through B5 and B7-twin remain isolated comparisons. See CHANGES.md for the hold.")
powers = {name: (BASES[k]**n, Fraction(value)) for name, value, k, n in ROWS}
assigned = {**powers, "G expansion factor": (Fraction(5, 2), Fraction("2.5")),
            "W/Z": (Fraction(7, 8), Fraction("0.8814"))}
signed = {name: residual(p, x) for name, (p, x) in assigned.items()}
avg = sum(map(abs, signed.values())) / len(signed)
ok("B1", len(assigned) == len(ROWS)+2 == 19 and Fraction("1.595") < avg < Fraction("1.596"),
   "mean absolute offset over the nineteen assigned values is between 1.595% and 1.596%")
ok("B1-fix", signed["W/Z"] == Fraction(-3200, 4407),
   f"7/8 against 0.8814 gives signed offset {signed['W/Z']}%")
ok("B2", all(abs(p-x) == min(abs(q-x) for q in MENU) for p, x in powers.values()),
   "Every assigned power is nearest in this menu. These rows cannot identify how it was selected.")


def sampled_offset():
    # Replay the seeded log-uniform draw. Compare the actual sampled
    # value to its two neighbours without rounding the powers first.
    x = Fraction(exp(rng.uniform(log(1e-10), log(200))))
    i = bisect_left(MENU, x)
    return min(abs(residual(p, x)) for p in MENU[max(0, i-1):i+1])


rng = Random(142857)
sample = sorted(sampled_offset() for _ in range(4000))
threshold = sum(abs(signed[name]) for name in powers)


def frequency(k, trials):
    hits = 0
    for _ in range(trials):
        pick = sorted(sample[rng.randrange(len(sample))] for _ in range(k))[:len(powers)]
        hits += sum(pick) <= threshold
    return Fraction(hits, trials)


p_fixed = frequency(len(powers), 20000)
ok("B3", 3 < sample[len(sample)//2] < 5 and p_fixed < Fraction(1, 1000),
   f"fraction matching or improving on the assigned offsets in 20000 simulated trials of seventeen draws, {p_fixed}")
p25, p30, p40 = (frequency(k, 4000) for k in (25, 30, 40))
ok("B4", p_fixed < Fraction(1, 100) < p30 < p40,
   f"keeping seventeen of 25, 30 or 40 gives {p25}, {p30}, {p40}. The original selection is unknown.")

(mass, x), (excess, y) = powers["mass step"], powers["H0 tension, fractional"]
b = Fraction(11, 15)
lo, hi = x - Fraction(".010"), x + Fraction(".010")
ok("B5", lo < mass == b**11 < hi and
   Fraction(".0325") < Fraction(".7324")**11 < Fraction(".7343")**11 < Fraction(".0335"),
   "even the last printed digit of the mass step admits bases separated by over 2000 ppm of 11/15")
near, far = Fraction("67.4"), Fraction("73.0")
h0 = near * (1 + excess)
ok("B6", excess == b**8 and h0 == Fraction(935933083522, 12814453125),
   f"67.4 times (1 + (11/15)^8) gives {h0}. The exponent is a postulate.")
# One base requires one joint equality. Two separately recovered roots
# always reproduce their own rows and cannot check one another.
z = far / near - 1
ok("B-shared", mass**8 == excess**11 and mass**3/excess**4 == b
   and y-z == Fraction(47, 3370000) and lo**8 < z**11 < y**11 < x**8 < hi**8,
   f"the two central values fail the common-base test. Both {y} and {z} admit a mass inside its interval.")

# The source decimals determine the marginal ratios. The five displayed
# hundredths have a different sum of squares and supply no correlation.
ISW = [("1.1521e-05", "5.5569e-05"), ("-2.8673e-06", "7.0982e-05"), ("-8.8624e-06", "7.3278e-05"),
       ("-3.0645e-06", "6.6477e-05"), ("-1.5830e-06", "6.3911e-05")]
snr = [Fraction(a) / Fraction(e) for a, e in ISW]
sum_sq_standardized = sum(s * s for s in snr)
hundredths = [21, -4, -12, -5, -2]  # printed in the comparison in CHANGES.md
lower = Fraction(sum(max(0, 2 * abs(n) - 1)**2 for n in hundredths), 40000)
upper = Fraction(sum((2 * abs(n) + 1)**2 for n in hundredths), 40000)
ok("B7", len(snr) == len(hundredths) and all(abs(200*s-2*n) < 1 for s, n in zip(snr, hundredths))
   and lower <= sum_sq_standardized <= upper
   and Fraction("0.06198215075") < sum_sq_standardized < Fraction("0.06198215076")
   and sum(n*n for n in hundredths) == 630,
   f"standardized amplitudes {snr}, diagonal sum of squares {sum_sq_standardized}")
ok("B7-twin", sum(1 for s in snr if s < 0) == 4,
   "BOUNDED: twin: four of the five signs are negative; counting signs chosen post-hoc cannot independently validate a sign-flip model.")


def middle(values):
    return values[(len(values)-1)//2], values[len(values)//2]


def speed_test(south, north):
    """Compare medians of speeds given sorted squares in (0.1 km/s)^2."""
    from math import isqrt
    if not south or not north:
        return "missing"
    # Each speed is sqrt(n)/10. Keep both central readings, duplicating
    # the middle one for odd lengths. Take roots before averaging.
    terms = middle(north) + middle(south)
    gap = 20*17
    # A nonzero sum of four signed integer radicals minus an integer
    # has magnitude >= 1/B**15 (see the degree argument in the guide).
    bound = abs(gap) + sum(isqrt(q)+1 for q in terms)
    scale = 4*bound**15 + 1
    a,b,c,d = (isqrt(q*scale**2) for q in terms)
    z = a+b-c-d-gap*scale
    return "above" if z>2 else "below" if z < -2 else "equal"


def check_ulysses(root):
    """Replay the historical count as a constraint, with no choice of a best window."""
    from bisect import insort
    from hashlib import sha256
    records = []
    for year,digest in ((1994,"c185a4dedd9fd29e717bab0b8668f6c1c01dc978231f3656a901fb5ef3400beb"),
                        (1995,"ba22201a14fc16d939c7293a8f62611300e8409c20a1385af615888e6a68bd95")):
        data = (root/f"hourav_{year}.asc").read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"expected the cited SWOOPS edition for {year}")
        for line in data.decode("ascii").splitlines():
            y,day,h,m,s,_,lat,_,proton,alpha,_,_,vr,vt,vn = line.split()
            if Fraction(proton)<=0 or Fraction(alpha)<0 or (year==1994 and int(day)==52 and 11<=int(h)<=17):
                continue
            norm = sum((10*Fraction(v))**2 for v in (vr,vt,vn))
            assert norm.denominator==1 and int(y)+1900==year and (m,s)==("30","00")
            records.append(((year,int(day),int(h)),Fraction(lat),norm.numerator))
    assert all(a[0]<b[0] for a,b in zip(records,records[1:]))
    # A limit changes the selected rows only at an attained latitude.
    # Include every occurrence at the boundary before checking the count.
    from itertools import groupby
    length = 9840
    begin, end = len(records), -1
    by_latitude = sorted(range(len(records)),key=lambda i: -abs(records[i][1]))
    for angle,indices in groupby(by_latitude,key=lambda i: abs(records[i][1])):
        for i in indices:
            if records[i][1]<=0:
                begin = min(begin,i)
            if records[i][1]>=0:
                end = max(end,i)
        if angle in (80,75) or end+1-begin == length:
            print("Limit",angle,"first and last (year, day, hour at :30)",
                  records[begin][0],records[end][0],"count",end+1-begin)
            for lo,hi in ((-90,-60),(-20,20),(60,90)):
                values = sorted(v for _,lat,v in records[begin:end+1] if lo<=lat<hi)
                print("  zone",lo,hi,"hours",len(values),"central squares",middle(values))

    south, north = [], []
    def change(row,remove=False):
        _,lat,v = row
        if -60<=lat<60:
            return
        values = south if lat < -60 else north
        if remove:
            values.remove(v)
        else:
            insort(values,v)

    verdicts = Counter()
    for i,row in enumerate(records):
        change(row)
        if i>=length:
            change(records[i-length],remove=True)
        if i+1>=length:
            verdicts[speed_test(south,north)] += 1
    print("Windows of",length,"records compared with 17 km/s",dict(verdicts))
    return verdicts == {"above":3146,"below":1979,"missing":2361}


ok("B-window", speed_test([100],[32400])=="equal"
   and speed_test([100],[32401])=="above" and speed_test([100],[32399])=="below"
   and speed_test([1,9],[172**2])=="equal" and speed_test([],[0])=="missing",
   "distinguish a missing pole, an exact tie and both neighboring squared speeds")
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ulysses", type=Path, help="directory with the two SWOOPS hourly files")
    target = parser.parse_args().ulysses
    if target is not None:
        ok("B-window-archive",check_ulysses(target),"all contiguous windows of the recorded length")
    else:
        print("SWOOPS files not requested. Use --ulysses DIR for the archive comparison.")


def anchored_cost(groups):
    # Each group has one strictly largest magnitude. Verify R times
    # the proposed solution equals the original measurements exactly.
    cost = 0
    for values in groups:
        anchor = max(values, key=abs)
        ratios = [v/anchor for v in values]
        if sum(abs(t) == 1 for t in ratios) != 1:
            raise ValueError("need a unique anchor in each group")
        j = values.index(anchor)
        for i, t in enumerate(ratios):
            column = 1 if i == j else t*ratios[j]
            if column*anchor != values[i]:
                raise ArithmeticError("incorrect correlation witness")
        cost += anchor**2
    return cost


p, n = max(snr), min(snr)
free = anchored_cost([snr])
positive = anchored_cost([[v for v in snr if v > 0], [v for v in snr if v < 0]])
rho = Fraction(999, 1000)
paired = ((p+n)**2/(1+rho) + (p-n)**2/(1-rho))/2
coupled = sum_sq_standardized - p*p - n*n + paired
ok("B7-pair", free == p*p < positive == p*p+n*n < sum_sq_standardized
   and paired*(1-rho**2) == p*p+n*n-2*rho*p*n
   and Fraction("53.88683") < coupled < Fraction("53.88684"),
   f"same marginal errors, possible floors {free} and {positive}. At correlation {rho}, {coupled}")


def vote_errors(n, forced):
    """Majority error and error given unanimity, under two shared-error rules."""
    shared, flip = Fraction(1, 10), Fraction(1, 5)
    counts = [Fraction(0)]*(n+1)
    for j in range(n+1):
        weight = comb(n, j)*flip**j*(1-flip)**(n-j)
        counts[j] += (1-shared)*weight
        counts[n if forced else n-j] += shared*weight
    return sum(counts[n//2+1:]), counts[n]/(counts[n]+counts[0])


ok("votes", vote_errors(1, True) == (Fraction(7, 25),)*2
   and vote_errors(1, False) == (Fraction(13, 50),)*2
   and vote_errors(5, True)[1] == Fraction(1567, 6175)
   and vote_errors(5, False)[1] == Fraction(1033, 10250)
   and vote_errors(31, True)[1] > Fraction(99, 100)
   and vote_errors(31, False)[1] < Fraction(11, 100), "same error rates, different meanings of unanimity")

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


def check_intersections():
    # Keep all sixteen original choices in each slot. Intersect first,
    # then restrict to the selected coordinates and compare with the
    # independently restricted code. Equal restrictions retain multiplicity.
    distribution = Counter({255: 1})
    planes = [w for w in EXT_CODE if bin(w).count("1") == 4]
    restrictions = []
    for kept in range(256):
        # Same number of surviving reports can hide the wrong plane.
        # Check every bit pattern against the dual constraints at this address.
        inside = [p for p in planes if p & kept == p]
        legal = {w for w in range(256) if w & kept == w and
                 all(bin(w & p).count("1") % 2 == 0 for p in inside)}
        if legal != {w & kept for w in EXT_CODE}:
            return False
        restrictions.append(legal)
    for t in (1, 2, 3, 4):
        next_counts = Counter()
        for word, multiplicity in distribution.items():
            for x in EXT_CODE:
                next_counts[word & x] += multiplicity
        distribution = next_counts
        h2 = (2**t-1)*(2**t-2)
        h3 = h2*(2**t-4)
        for kept, accepted in enumerate(restrictions):
            actual = sum(n for w, n in distribution.items() if w & kept in accepted)
            k = bin(kept).count("1")
            if kept in planes or k == 5:
                u, v = 4, 16
            else:
                u, v = {6: (6, 24), 7: (7, 28), 8: (8, 28)}.get(k, (0, 0))
            if actual != 16**t - u*h3 - v*h2:
                return False
    return True


ok("C2-intersection", check_intersections(),
   "all retained sets, one through four inputs, including repeated inputs")
three = [int(w, 2) for w in ("0100101", "1000110", "1110000")]
ok("C2-intersection-twin", set(three) <= {c >> 1 for c in EXT_CODE}
   and three[0] & three[1] & three[2] == 0 and all(bin(w).count("1") % 2 for w in three)
   and 1 not in EXT_SET, "the common parity bit changes the verdict after three words")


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

# When the log predates transport, both labels refer to the same bits.
cells = {}
for w in range(128):
    cells.setdefault((syn_int(w), positional_syndrome(w)), []).append(w)
returned = set()
for (a, b), words in cells.items():
    msg = (a >> 1) ^ (b >> 1)
    high = (b >> 1) ^ msg
    recovered_a = (high << 1) | ((b & 1) ^ (high >> 1))
    recovered_b = (((a >> 1) ^ msg) << 1) | ((a & 1) ^ (a >> 2))
    for rank, word in enumerate(words):
        if (cells[recovered_a, b][rank] == cells[a, recovered_b][rank] == word):
            returned.add(word)
ok("C4-log", set(cells) == {(a, b) for a, b in product(range(8), repeat=2)
                           if (b & 1) == ((a & 1) ^ (a >> 2))}
   and all(len(v) == 4 for v in cells.values()) and 15 in cells[0, 4] and 19 in cells[0, 6]
   and returned == set(range(128)), "two bits restore the other label and two more restore the word")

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
for probe, mask in product(range(1,8), range(128)):
    a = sum(parity(mask & sections[b][probe]) << i for i,b in enumerate(rules))
    if a and a != whole:
        splits.setdefault(min(a,whole^a), (probe,mask))


def size(part):
    return bin(part).count("1")


def prefix_possible(groups, probes, left):
    """Can these fixed probes fit the remaining budget, including follow-up?"""
    if not probes:
        return True
    for yes in local[probes[0]]:
        children = [c for g in groups for c in (g & yes, g & ~yes) if c]
        if all(size(c) <= 2**(left-1) for c in children):
            if prefix_possible(children, probes[1:], left-1):
                return True
    return False


# A question may use any Boolean function of ONE correction. Its answer
# must be constant on all rules producing that same correction. Combining
# different incidents first would instead allow a five-bit basis index.
bits = (len(rules)-1).bit_length()
local = {}
for s in range(1,8):
    classes = {}
    for j,basis in enumerate(rules):
        response = sections[basis][s]
        classes[response] = classes.get(response,0) | (1 << j)
    # Two questions on this syndrome leave the entire singleton class
    # together. The other three bits cannot name its twelve members.
    unit = classes.pop(1 << (s-1))
    assert size(unit) > 2**(bits-2)
    assert sorted(map(size,classes.values())) == [1,1,1,1,4,4,4]
    # The classes partition the rules. Their bit masks have disjoint
    # supports, so integer addition here is exactly set union.
    local[s] = [part for k in range(len(classes)+1)
                for subset in combinations(classes.values(),k)
                if size(part := unit + sum(subset)) <= 2**(bits-1)]
    assert len(local[s]) == 19
assert prefix_possible([whole], (1,2,3), bits)
assert not any(prefix_possible([whole], probes, bits)
               for probes in combinations(local, bits-1))


def ask(row, toggle, watch):
    return row[toggle] >> (watch-1) & 1


def last_two(first):
    """Use only the initial three membership reports, never the actual rule."""
    inside = [i for i,v in enumerate(first,1) if v]
    if len(inside)==2:
        return tuple((4,i) for i in inside)
    if len(inside)==1:
        other = next(i for i in (1,2,3) if i != inside[0])
        return ((4,4),(4^other,4^other))
    if not inside:
        return ((1,4),(2,4))
    raise ValueError("the entire line cannot be a basis")


leaves = {}
for basis,row in sections.items():
    before = tuple(ask(row,i,i) for i in (1,2,3))
    after = tuple(ask(row,*probe) for probe in last_two(before))
    leaves.setdefault(before,{})[after] = basis
assert len(leaves)==7 and all(len(group)==4 for group in leaves.values())
for before,group in sorted(leaves.items()):
    print("C6 first answers",before,"then (toggle, watch)",last_two(before),
          "final answers to basis masks",sorted(group.items()))
ok("C6", len(splits)==105 and bits==5 and
   len({tuple(ask(row,i,i) for i in range(1,7)) for row in sections.values()})==len(rules),
   "six fixed probes suffice. Even four fixed local questions followed by one adaptive bit fail")
# An unrestricted observer can distinguish the bases from three joint
# responses. The resulting index need not be a bit of any one response.
combined = {tuple(row[s] for s in (1,2,4)) for row in sections.values()}
ok("C6-twin", len(combined)==len(rules)==sum(map(len,leaves.values()))
   and len({tuple(ask(row,i,i) for i in range(1,6)) for row in sections.values()})<len(rules),
   "five bits suffice with feedback after three, or as an unrestricted joint label")

for count in range(8):
    for probes in combinations(range(1,8),count):
        signatures = {tuple(solve[i] for i in probes) for solve in sections.values()}
        span = {reduce(xor, subset, 0) for n in range(count+1) for subset in combinations(probes,n)}
        if (len(signatures) == 28) != (len(span) == 8):
            raise AssertionError("incorrect separating probe criterion")

# This tests an approximate model calculation, not an observed signal.
from runpy import run_path
isw = run_path(os.path.join(os.path.dirname(__file__), "isw_prediction.py"))
for missing in (0, -1, float("nan"), float("inf")):
    try:
        isw["contrast"](missing, 1)
    except ValueError:
        continue
    raise AssertionError("nonpositive or unavailable baseline gave a numerical prediction")
if isw["contrast"](1, 0) != (0, -100):
    raise AssertionError("lost the genuine zero numerator")
edges = (20, 100, 200, 300, 400, 600)
for low, high in zip(edges, edges[1:]):
    grid = tuple(isw["sample_bin"](low/200, high/200, .005, indexed=True))
    if grid != tuple(i/200 for i in range(low, high)):
        raise ArithmeticError("wrong decimal-grid occurrence")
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
    if modified != baseline * (1 + f(z)):
        raise ArithmeticError("point prediction left the registered multiplier")
    point_excess.append(isw["contrast"](baseline, modified)[1])
ok("D2", all(abs(Fraction(x) - Fraction(old)) < Fraction(1, 200)
             for x, old in zip(point_excess, ("2.02", "1.79", "0.61"))),
   f"registered point excesses (%) at z = 0.5, 0.7 and 2.0: {point_excess}")

print()
if FAILED:
    raise SystemExit(f"FAIL  {len(FAILED)} statement(s) broken: {', '.join(FAILED)}")
print("PASS  requested comparisons and deliberate failure checks completed.")
print("Exact finite-code checks: A0–A14, C1–C6. Analytic ISW checks: D1–D2. Recomputed numerical checks: B1, B1-fix, B6, B7. Isolated-row comparisons (not joint verdicts): B2–B5, B7-twin.")
