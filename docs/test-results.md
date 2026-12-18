# Local execution results

Codex ran the suite on December 18, 2026, using Python 3.14.4 on Linux. Inputs were fixed calendar dates and fictional item status flags.

| Execution | Observed result |
| --- | --- |
| `python3 -B -m unittest -v` | 15 passed. R01–R15 each reported `ok`. The runner exited 0. |
| 29-day control in `python3 -B verify_boundaries.py` | 13 passed and 2 failed. R03 and R05 caught valid day-30 requests being rejected. |
| 31-day control in `python3 -B verify_boundaries.py` | 14 passed and 1 failed. R04 caught an expired day-31 request being accepted. |

The control script exited 0 after verifying both exact failure sets. The controls changed the deadline temporarily in memory. They are deliberate regressions used to verify the tests and carry no claim about a production defect.

The reference policy meets the 15 scoped expectations. The suite covers date and rule handling at the Python boundary. The owner’s independent rerun is pending.

Codex reran the baseline and both controls during the local polish pass. The 15 baseline cases passed again, and both controls reproduced the failure sets above.

## Follow-up run

Codex added R16 for an expired final-sale item that had already been returned. The reference function returned `ALREADY_RETURNED`, matching the documented precedence. All 16 tests passed. The 29-day control produced 14 passes and the two expected failures (R03 and R05). The 31-day control produced 15 passes and the one expected failure (R04). The verification script exited 0.
