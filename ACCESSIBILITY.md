# Reading and reproducing the results

The claims, numerical tables and worked comparisons are available as text. The project is open to read, reproduce and critique without registration. The terms are in the [license](LICENSE).

The [check record](CHECKED.md) connects each numbered claim to its evidence. It distinguishes exact arithmetic, calculations using published measurements, and questions still awaiting observations. The [changes to the March paper](CHANGES.md) explain the decisions about its original claims. The [mathematical examples](HORIZON_AND_EVERSION.md) and [ethical guidance](ETHICAL_USE.md) give the context for those different uses.

From a local copy, both commands run offline with the Python standard library.

- `python3 -I verify_rubicon.py` prints a line for each check. Use its bracketed identifier to find the corresponding claim in the check record. A broken check or a refusal to run exits with a failure status. The verifier refuses optimized execution because its assertions must be active.
- `python3 -I isw_prediction.py` prints the registered calculation by redshift interval and writes `experiment_results/isw_prediction.json` beside the script. That directory must be writable. The JSON records the redshift step and, for each bin, its bounds, actual sample count, model values, ratio and percentage change. For example, the interval from 1 to 1.5 uses 101 samples under repeated floating-point addition. An integer-indexed grid uses 100. Both full calculations round to a 1.7% excess. Testing either against observations requires the survey response and covariance. [Formula and sampling comparison](CHECKED.md#what-the-registered-redshift-expression-actually-implies)
