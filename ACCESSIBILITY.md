# Reading and reproducing the results

The claims, numerical tables and worked comparisons are available as text. The project is open to read, reproduce and critique without registration. The terms are in the [license](LICENSE).

The [check record](CHECKED.md) connects each numbered claim to its evidence. It distinguishes exact arithmetic, calculations using published measurements, and questions still awaiting observations. The [changes to the March paper](CHANGES.md) explain the decisions about its original claims. The [mathematical examples](HORIZON_AND_EVERSION.md) and [ethical guidance](ETHICAL_USE.md) give the context for those different uses.

From a local copy, both commands run offline with the Python standard library.

- `python3 -I verify_rubicon.py` prints a line for each check. Use its bracketed identifier to find the corresponding claim in the check record. A broken check or a refusal to run exits with a failure status. The verifier refuses optimized execution because its assertions must be active.
- `python3 -I isw_prediction.py` prints the predictions by redshift interval and saves the same calculation in `experiment_results/isw_prediction.json` beside the script. That directory must be writable. Each JSON row contains its lower and upper redshift, model values, ratio and percentage change. The program reproduces the registered model calculation. Testing it against measurements requires their survey response and covariance. The [analytical behavior of the formula](CHECKED.md#what-the-registered-redshift-expression-actually-implies) is separate from such a test.
