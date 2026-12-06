# Accessibility and Open Reproduction Commitments

Verification should not depend on proprietary tools, institutional paywalls, or a single sensory modality. This repository adopts four practical accessibility commitments from day zero:

1. **Plain-language narrative alongside formal verifiers:** Every formal verification step in [`verify_rubicon.py`](verify_rubicon.py) is paired with plain-English prose and explicit tables in [`README.md`](README.md), [`HORIZON_AND_EVERSION.md`](HORIZON_AND_EVERSION.md), [`ETHICAL_USE.md`](ETHICAL_USE.md), [`CHANGES.md`](CHANGES.md), and [`CHECKED.md`](CHECKED.md). Readers can audit the claims conceptually without reading Python, or audit the Python directly without relying on the prose.
2. **Epistemic justice beyond code and visualization alone:** Core arguments, counts, and epistemic boundaries are written in plain UTF-8 text and structured Markdown tables rather than locked inside color-coded figures, slides, or opaque notebooks. Screen readers, refreshable braille displays, terminal tools, and low-bandwidth environments receive the complete argument with nothing hidden in images.
3. **Sensory, cognitive, and economic access:**
   - Claims are explicitly separated into numbered tiers (exact arithmetic, measured data, conceptual synthesis, and ethics/governance) so readers never have to guess which statements are proved and which are interpretive.
   - All documents and code are released into the public domain ([`LICENSE`](LICENSE)) with zero paywalls, zero registration gates, and no institutional affiliation required to read, fork, critique, or reproduce.
4. **Zero-dependency standard-library reproduction:**
   - `python3 -I verify_rubicon.py` and `python3 -I isw_prediction.py` run offline on any standard Python 3 installation with zero third-party packages, zero compiled extensions, zero GPU requirements, and zero paid APIs.
   - Running `python3 -O verify_rubicon.py` or setting `PYTHONOPTIMIZE=1` deliberately fails closed so stripped-assertion runs can never be mistaken for verified passes.
