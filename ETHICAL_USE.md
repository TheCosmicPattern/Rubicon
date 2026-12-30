# Ethical Use, Non-Misuse, and Future-Concerns Charter

Mathematics can clarify how error-correcting codes, projections, and horizons behave. Mathematics **cannot** decide human values, justify authority over people, or prove ethical, clinical, or social claims. This charter defines the epistemic boundaries and non-misuse commitments for this repository.

---

<a id="1-four-level-epistemic-separation"></a>
## 1. What would justify this decision?

A result can depend on the mathematics, the instrument and a judgment about its use at once. Ask what evidence supports each inference.

| Question | Evidence | Limit |
|---|---|---|
| Which words pass? | [Apply the checks](verify_rubicon.py) to every candidate. | The answer depends on which positions are observed. A count can survive a change of labels. |
| What did the instrument report? | [Trace the coordinates and calibration](HORIZON_AND_EVERSION.md). | The same reading can accompany different target values. |
| Does a model describe the observations? | Compare the [registered calculation](isw_prediction.py) with independent measurements and their joint uncertainties. | Choosing the model after seeing the signs cannot test it on those signs. [Prior claims](CHANGES.md) |
| Who should act? | Human judgment, community oversight, applicable law and a right of appeal. | A code supplies no authority over people. |

---

## 2. Core Structural Governance Insight (`d <= 1` vs. `d >= 2`)

One error **from a known valid source** is a much stronger premise than being within one flip of *some* valid word.

The seven-place decoder succeeds in all 112 single-flip trials. In all 336 two-flip trials it finds another word one flip away. The received distance cannot certify the error budget. With the extra parity bit, all 112 received words at distance two have four nearest sources. Stop and seek independent evidence. [Check `0x6F`](CHECKED.md#exact-integer-routing-decomposition-and-chart-checks). Larger changes can even give another valid word.

### What does unanimity tell a reviewer?

Suppose an odd number of reviewers vote on the same yes-or-no claim. A shared error occurs with probability $p$. Each reviewer also has an independent error with probability $r$, independent of the shared error. Two models describe how these errors can interact. Write $T$ for the chance that a majority of the independent votes are wrong.

| What happens on a shared error? | Majority wrong | Unanimous and wrong | Unanimous and right |
|---|---|---|---|
| Every vote is wrong. Without that error, votes are independent. | $p+(1-p)T$ | $p+(1-p)r^N$ | $(1-p)(1-r)^N$ |
| Everyone starts with the same wrong verdict. Each reviewer can independently reverse that verdict. | $p+(1-2p)T$ | $p(1-r)^N+(1-p)r^N$ | $(1-p)(1-r)^N+pr^N$ |

Here $N$ is the number of reviewers. Divide the middle probability by the sum of the last two to condition on unanimity. With $p=1/10$ and $r=1/5$ one vote is wrong with probability $7/25$ or $13/50$, respectively. For five unanimous votes the corresponding probabilities are $1567/6175$ and $1033/10250$. As $N$ grows, for $0<p<1$ and $0<r<1/2$, both majority error rates approach $p$. Among unanimous decisions the first error rate approaches one because a shared failure always gives unanimity. The second approaches $p$ because unanimous reversals become rare relative to unanimous retentions.

A separate check has its own denominator. A check accepting 2% of the wrong submissions in the first one-vote example admits $0.28\times0.02=0.0056$ wrong results per submission. To keep that quantity below 0.1 the conditional acceptance rate for wrong submissions must be below $0.1/0.28=5/14$. Estimating the fraction wrong *among accepted results* also requires the number of correct admissions. When reviewing a proof, try a case the specification accepts even though the intended claim fails.

**Try the distinction in this repository.** [The vote experiment](verify_rubicon.py) counts reversals under both rules. Then replace one word in [the table](README.md#words) with a second copy of its neighbor. Checking a second list in the program would still pass. Comparing what people receive against the parity equations detects the loss. Both could still inherit the wrong equations. A challenge needs access to an independent reason.

**Governance commitment.** Self-correction provides no warrant for unsupervised autonomous AI, opaque automated decisions or self-policing institutions. Where compound faults, missing context or blind spots can occur, require independent external human oversight, a halt on unresolved ties and appealable human review.

---

## 3. Five Common Misapplications to Refuse Explicitly

Users, adaptors, and reviewers are asked to refuse the following five misapplications of finite-code or relational mathematics:

1. **Equity versus Automorphism Transitivity:** The fact that `GL(3,2)` acts transitively on all `7` coordinates (`[A10]`, no bit position privileged) is a property of a finite vector space. It **never** argues against social equity, disability accommodations, civil-rights protections, or historical restitution.
2. **Neurodiversity and Human Suffering versus "Displacement":** Code syndromes measure bit flips relative to a chosen parity matrix. Non-consensus conscious states, neurodivergence, disability, trauma, or human suffering are **never** "errors," "syndromes," or "displacements" to be normalized, corrected, or erased.
3. **Ethical trade-offs.** Two distinct Fano points determine a third (A12). The XOR of two codewords is a codeword (A2). Neither operation can decide how people should reconcile privacy with transparency, justice with mercy or individual rights with collective welfare.
4. **Cultural and Linguistic Pluralism versus Structural Classifications:** Informal analogies mapping seven coordinates to languages, cognitive networks, or social categories remain open and untested ([`CHANGES.md`](CHANGES.md)). Cultural, linguistic, and epistemic diversity are enduring strengths and independent ways of knowing, never deficits or noisy encodings of a single canonical grid.
5. **Human agency.** The binary linear `[7,4,3]` code is unique up to permuting positions. Its three-row check matrix requires seven distinct nonzero columns. This mathematical uniqueness implies no biological, social, economic or historical determinism.

---

## 4. Future Concerns Past the Crossing

As automated verification, AI-assisted research, and high-throughput coding pipelines mature, four ongoing risks require active stewardship:

- **AI–human epistemic accountability:** AI coding and writing assistants can amplify single-lens overconfidence, sycophancy, and hall-of-mirrors self-echo if their outputs are treated as independent confirmation. Human authors and reviewers remain solely accountable for claims, verification, and real-world deployment.
- **Responsible disclosure and community cryptographic review:** Small-distance linear codes (`[7,4,3]`, `[8,4,4]`) are linear over `F_2` and provide **zero** cryptographic confidentiality, authenticity, or adversarial tamper resistance on their own. Never deploy raw small-distance linear codes as cryptographic primitives; any security-adjacent use requires independent community cryptographic review and responsible disclosure.
- **Anti-monopolization and open commons stewardship:** Foundational relational methods, error-correcting routines, biological modeling frameworks, and machine-learning verification tools should remain in the open public commons rather than being enclosed by single-actor patent capture (see [`NOTICE`](NOTICE)).
- **Differentiated multi-community review cadences and open-access release:** Mathematicians, domain scientists, engineers, and impacted communities operate on different review timescales and resource budgets. Responsible release rejects paywall gatekeeping and rushed unilateral deployment in favor of open-access documentation, reproducible stdlib-only code, and accessible review pathways (see [`ACCESSIBILITY.md`](ACCESSIBILITY.md)).
