# Ethical Use, Non-Misuse, and Future-Concerns Charter

Mathematics can clarify how error-correcting codes, projections, and horizons behave. Mathematics **cannot** decide human values, justify authority over people, or prove ethical, clinical, or social claims. This charter defines the epistemic boundaries and non-misuse commitments for this repository.

---

## 1. Four-Level Epistemic Separation

Every statement in or about this repository belongs to one of four strictly separated levels. Crossing from a lower level to a higher one without independent domain evidence is a category error.

| Level | Domain | Verification standard | Boundary |
| :--- | :--- | :--- | :--- |
| **Level 1** | **Automorphism-invariant mathematical structure** | Exact integer/rational assertions and failing twins in [`verify_rubicon.py`](verify_rubicon.py) | Holds over `F_2^7` and `F_2^8` regardless of labels or physical/social stories |
| **Level 2** | **Representation and apparatus model** | Declared cross-carrier maps, inverses, and calibration audits (`[C3]`, [`HORIZON_AND_EVERSION.md`](HORIZON_AND_EVERSION.md)) | Carrier choice is a modeling decision, never a proof of the underlying world |
| **Level 3** | **Open empirical hypotheses** | Pre-registered predictions, blinded audits, and external data ([`isw_prediction.py`](isw_prediction.py), [`CHANGES.md`](CHANGES.md)) | Stands or falls strictly on independent measurements; arithmetic agreement is not confirmation |
| **Level 4** | **Human values, ethics, and governance** | Human moral agency, democratic/community accountability, and law | **Strictly outside the code.** No theorem here derives an "ought" from an "is" |

---

## 2. Core Structural Governance Insight (`d <= 1` vs. `d >= 2`)

The single most important operational lesson from the `[7,4,3]` / `[8,4,4]` boundary is the sharp limit of internal self-correction:

- **Within distance `d <= 1`:** Internal syndrome decoding recovers `112` of `112` single-bit flips (`[A4]`). Local self-checks are effective against isolated, single-factor faults.
- **Beyond the stated single-error budget:** Correction by these rules is no longer guaranteed. Exactly two changes have the following behavior; larger changes can produce different readings, including undetected valid codewords. In `[7,4,3]`, `336` of `336` double-bit flips silently alias to a *different* codeword (`[A4-twin]`). In `[8,4,4]`, `112` states sit at distance `2` as detected-but-unroutable ties (`[C2-twin]`, e.g., `0x6F` tied across `4` codewords) where internal routing must halt rather than guess.

### What does unanimity tell a reviewer?

Suppose an odd number of reviewers vote on the same yes-or-no claim. A shared error occurs with probability $p$. Each reviewer also has an independent error with probability $r$, independent of the shared error. The working investigation compares two ways these errors can interact. Write $T$ for the chance that a majority of the independent votes are wrong.

| What happens on a shared error? | Majority wrong | Unanimous and wrong | Unanimous and right |
|---|---|---|---|
| Every vote is wrong. Without that error, votes are independent. | $p+(1-p)T$ | $p+(1-p)r^N$ | $(1-p)(1-r)^N$ |
| Everyone starts with the same wrong verdict. Each reviewer can independently reverse that verdict. | $p+(1-2p)T$ | $p(1-r)^N+(1-p)r^N$ | $(1-p)(1-r)^N+pr^N$ |

Here $N$ is the number of reviewers. Condition on unanimity by dividing the “unanimous and wrong” column by the sum of the last two columns. At $p=0.1$ and $r=0.2$, a single verdict has error probability 28% in the first model and 26% in the second. With five unanimous votes those probabilities are 25.38% and 10.08%. As $N$ grows, for $0<p<1$ and $0<r<1/2$, both majority error rates approach $p$. Among unanimous verdicts, the first error rate approaches one because the shared failure always produces unanimity. The second approaches $p$ because unanimous reversals become rare relative to unanimous retentions. Evidence about how reviewers reached their verdicts matters even when every vote agrees.

A separate check has its own denominator. A check accepting 2% of the wrong submissions in the first one-vote example admits $0.28\times0.02=0.0056$ wrong results per submission. To keep that quantity below 0.1 the conditional acceptance rate for wrong submissions must be below $0.1/0.28=5/14$. Estimating the fraction wrong *among accepted results* also requires the number of correct admissions. When reviewing a proof, try a case the specification accepts even though the intended claim fails.

**Governance commitment:** Self-correcting mathematics must **never** be used to justify unsupervised autonomous AI, opaque automated decision systems, or self-policing institutions. Any system operating where compound faults, missing context, or structural blind spots (`d >= 2`) can occur must pair internal verification with **independent external human oversight**, explicit halt-on-tie behavior, and appealable human review.

---

## 3. Five Common Misapplications to Refuse Explicitly

Users, adaptors, and reviewers are asked to refuse the following five misapplications of finite-code or relational mathematics:

1. **Equity versus Automorphism Transitivity:** The fact that `GL(3,2)` acts transitively on all `7` coordinates (`[A10]`, no bit position privileged) is a property of a finite vector space. It **never** argues against social equity, disability accommodations, civil-rights protections, or historical restitution.
2. **Neurodiversity and Human Suffering versus "Displacement":** Code syndromes measure bit flips relative to a chosen parity matrix. Non-consensus conscious states, neurodivergence, disability, trauma, or human suffering are **never** "errors," "syndromes," or "displacements" to be normalized, corrected, or erased.
3. **Irreducible Ethical Trade-offs versus Fano Closure:** On the Fano plane, any two points uniquely determine a third (`[A12]`), and any two codewords sum to a third (`[A2]`). Human ethical tensions—such as justice versus mercy, individual rights versus collective welfare, or privacy versus transparency—are frequently irreducible and do **not** collapse into a mandatory XOR synthesis.
4. **Cultural and Linguistic Pluralism versus Structural Classifications:** Informal analogies mapping seven coordinates to languages, cognitive networks, or social categories remain open and untested ([`CHANGES.md`](CHANGES.md)). Cultural, linguistic, and epistemic diversity are enduring strengths and independent ways of knowing, never deficits or noisy encodings of a single canonical grid.
5. **Human Agency and Contingency versus Parameter Uniqueness:** The uniqueness of `[7,4,3]` given `(n = 7, k = 4, d = 3)` is a combinatorial fact about binary vectors. It **never** implies biological, social, economic, or historical determinism or fatalism.

---

## 4. Future Concerns Past the Crossing

As automated verification, AI-assisted research, and high-throughput coding pipelines mature, four ongoing risks require active stewardship:

- **AI–human epistemic accountability:** AI coding and writing assistants can amplify single-lens overconfidence, sycophancy, and hall-of-mirrors self-echo if their outputs are treated as independent confirmation. Human authors and reviewers remain solely accountable for claims, verification, and real-world deployment.
- **Responsible disclosure and community cryptographic review:** Small-distance linear codes (`[7,4,3]`, `[8,4,4]`) are linear over `F_2` and provide **zero** cryptographic confidentiality, authenticity, or adversarial tamper resistance on their own. Never deploy raw small-distance linear codes as cryptographic primitives; any security-adjacent use requires independent community cryptographic review and responsible disclosure.
- **Anti-monopolization and open commons stewardship:** Foundational relational methods, error-correcting routines, biological modeling frameworks, and machine-learning verification tools should remain in the open public commons rather than being enclosed by single-actor patent capture (see [`NOTICE`](NOTICE)).
- **Differentiated multi-community review cadences and open-access release:** Mathematicians, domain scientists, engineers, and impacted communities operate on different review timescales and resource budgets. Responsible release rejects paywall gatekeeping and rushed unilateral deployment in favor of open-access documentation, reproducible stdlib-only code, and accessible review pathways (see [`ACCESSIBILITY.md`](ACCESSIBILITY.md)).
