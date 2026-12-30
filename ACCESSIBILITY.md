# Reading and reproducing the results

The claims, numerical tables and worked comparisons are available as text. The project is open to read, reproduce and critique without registration. The terms are in the [license](LICENSE).

Start with [three short words](README.md#the-rubicon). The [explanation](HORIZON_AND_EVERSION.md#which-places-can-disappear-together) works on paper. To read the table aloud, say one bit per position, including leading zeros. For four positions on a plane, 160 pairs pass. Moving one position off the plane admits all 256 pairs.

Try [choosing which position to watch](README.md#what-does-a-previous-answer-buy). In the C6 output read each pair as “toggle, watch.” After the first three answers, each of the final two questions starts from a fresh valid record with the same rule. For a basis mask, count bits from the right starting at position 1.

Both commands work offline with Python 3.9 or later.

- `python3 -I verify_rubicon.py` requires `README.md` and `isw_prediction.py` beside the verifier. Find the bracketed tag in [the check record](CHECKED.md) or [the corrections](CHANGES.md). A failed check or optimized execution gives a nonzero exit status.
- `python3 -I isw_prediction.py` prints the registered model and writes `experiment_results/isw_prediction.json` next to the program. That directory must be writable. Compare `bins` and `indexed_grid.bins` at redshift 1 to 1.5. Repeated addition gives 101 samples, the indexed calculation 100. [Why do the totals differ?](CHECKED.md#what-the-registered-redshift-expression-actually-implies)

To test [all the Ulysses windows](HORIZON_AND_EVERSION.md#ulysses), download the two linked plasma files, then run `python3 -I verify_rubicon.py --ulysses DIR` with their directory. The magnetic files answer a separate timing question. No data are downloaded by the command.

[When decisions require other evidence](ETHICAL_USE.md)
