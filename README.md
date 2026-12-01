# The Rubicon

A reading returns part of what it reads. The part it leaves out is not a mistake of the reading; it is a remainder, and it has a shape. This repository is about the smallest place where that shape can be seen whole: seven yes-or-no positions, three checks, and the sixteen words that pass all three.

```bash
python3 verify_rubicon.py
```

One file, standard library only. It asserts 32 statements and exits non-zero if any breaks. Seven of them are twins: the nearest case in which the statement before is false, which has to fail.

## What this repository is

The published version of *The Rubicon* (March 2026; [record on Zenodo](https://doi.org/10.5281/zenodo.19129769), 20 pages in its deposited form) made three kinds of statement and did not keep them apart:

1. **Facts about a code.** The binary Hamming code of length 7: 16 words among 128, any two at least 3 apart, every other word one flip from exactly one of them.
2. **Physical readings of those facts.** That a count is an action principle, that a matrix is a Laplacian, that three rows are space and their order is time.
3. **Numerical matches.** That nineteen published measurements each equal a ratio of the code's parameters raised to a whole power.

This version keeps them apart. Everything of the first kind is computed here and holds, with three corrections. Nothing of the second kind is claimed; each is listed with the step it would need. The third kind is recomputed with the question the first version did not ask, and the answer is given below without softening. [`CHANGES.md`](CHANGES.md) goes through the first version statement by statement.

## The sixteen words

```text
0000000   0100101   1000110   1100011
0001111   0101010   1001001   1101100
0010011   0110110   1010101   1110000
0011100   0111001   1011010   1111111
```

| | what holds | tag |
| :--- | :--- | :--- |
| 16 of 128 | the words that pass all three checks | A1 |
| at least 3 apart | and the sum of two is another | A2 |
| 16 groups of 8 | every word is within one flip of exactly one of the sixteen | A3 |
| one flip returns | 112 of 112 | A4 |
| two flips never do | 336 of 336 land on a different word | A4-twin |
| 168 symmetries | counted among the 5040 reorderings | A5 |
| 7 lines of three | any two positions on exactly one | A12 |
| a closed surface of 14 triangles | on the same seven points, with no radius in it | A13 |
| two planes in that surface | its 14 triangles are two sevens, each by itself a plane of seven lines | A13-planes |

The two rows in the middle are the subject. One flipped position is always put back, so a reader of the checks never learns it happened. Two flipped positions are always put back *wrongly*, onto a neighbouring word, and the checks report success. What the checks cannot see is exactly what lies outside one flip: the remainder of that reading. Calling it error names the reader's limit and not the thing read.

## What was corrected

- The code is **not its own dual**, as the first version said. The code that is its own dual has one more position, an overall parity bit: 16 words of length 8. The balance the first version looked for, "4 free against 3 constrained", is there as 4 against 4. [A7]
- The matrix the first version called a Laplacian **does not have the code as its zero directions**. [A9]
- The length-7 code sits inside the length-15 code by holding eight positions at zero, **not** by leaving a check unread. [A14]

## What was bounded

- **192**, offered as a conserved quantity, is a count that any three independent checks give. [A8]
- **The position read by all three checks**, named "when", is moved onto every other position by some symmetry. The name is a labelling. [A10]
- **Held, 2026-12-01.** The four lines below on the measurements (B2 to B5, B7-twin) judged each row alone, against numbers drawn as independent, in floating point. That leaves out the scene the rows share (11/15 carries both the mass step and the H0 tension; the H0 uncertainties belong to that tension; matter density and the baryon ratio share one quantity), and lets rounding stand in for structure in every comparison made after it. They are kept as a record of what was run, not as findings.
- **The nineteen matches.** Every one of the seventeen power assignments is the closest value the whole menu offers (six bases, whole exponents from −80 to 80), so a deduced exponent cannot be told from a fitted one. A number that means nothing is matched by that menu to within 3.8% half the time. [B2, B3]
- **The significance.** If the seventeen quantities were fixed before anything was fitted, the match is not chance: seventeen meaningless numbers did as well in 0 of 20,000 trials. If they are the best seventeen of 30 quantities looked at, the chance is about one in four; of 40, three in four. The first version kept no record of how many were looked at, so its "p < 0.00001" and "9.3 sigma" cannot be stated either way. [B3, B4]
- **The "irrational base".** It was read to parts per million from a measurement known to two figures. [B5]

## The prediction, and its outcome

On 18 March 2026 the first version registered a prediction: the late-time integrated Sachs–Wolfe signal is larger than the standard model's by 2.4% at low redshift, falling to 0.4%, positive in every bin. [`isw_prediction.py`](isw_prediction.py) is that prediction, unchanged.

The measurement made that month gives, in five bins, +0.21, −0.04, −0.12, −0.05 and −0.02 of its own errors. **It neither confirms nor refutes.** A later reading that fitted the pattern of signs was written after the signs were seen, and is withdrawn. [B7]

## What would make the third kind of statement testable

The published version already took the first step: its appendix freezes a decision tree that takes an instrument and returns its base and its exponent, and it names the nineteen its training set. Two things remain. The tree has to be **applied where it can be seen**, row by row, from each instrument's documentation and never from the measured value; the paper itself calls five of the nineteen depths locked and fourteen pending. And it has to meet measurements outside the nineteen. Until then the matches are a fit. The list of every quantity ever tried, including the ones that did not match, is the other missing piece.

## Files

| | |
| :--- | :--- |
| [`verify_rubicon.py`](verify_rubicon.py) | every statement above, asserted; a twin wherever a nearest false case exists |
| [`CHANGES.md`](CHANGES.md) | the first version, statement by statement: kept, corrected, bounded, open, withdrawn |
| [`CHECKED.md`](CHECKED.md) | what was run, what was worked by hand, what was quoted and not checked |
| [`isw_prediction.py`](isw_prediction.py) | the prediction of 18 March 2026, as registered |

## Licence and how this was made

Public domain ([Unlicense](LICENSE)), as the first repository was.

The observation and the first version are the author's. This version's code and pages were written with an AI coding assistant under the author's direction and checked by running and by hand as recorded in `CHECKED.md`; the author is solely responsible for the content.
