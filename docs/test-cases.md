# Return eligibility test cases

The normal delivery date is April 1, 2026. Use both flags as false unless listed otherwise. Dates are calendar dates. The expected results come from the [specification](return-policy.md) and are stated as concrete outcomes in the [test code](../test_return_policy.py).

| ID | Rule | Input or setup | Expected result |
| --- | --- | --- | --- |
| R01 | POL-02, POL-05 | April 1 request | Eligible on day 0 |
| R02 | POL-05 | April 30 request | Eligible on day 29 |
| R03 | POL-05 | May 1 request | Eligible on day 30 |
| R04 | POL-05 | May 2 request | Window expired on day 31 |
| R05 | POL-05 | Delivered February 29, 2024, requested March 30, 2024 | Eligible on day 30 across the leap-day boundary |
| R06 | POL-02 | March 31 request with final-sale flag set | ValueError before business-rule rejection |
| R07 | POL-04 | April 15 request for a final-sale item | Final sale |
| R08 | POL-03 | April 15 request for an already-returned item | Already returned |
| R09 | POL-03, POL-04 | April 15 request with both flags true | Already returned |
| R10 | POL-04, POL-05 | May 2 request for a final-sale item | Final sale |
| R11 | POL-03, POL-05 | May 2 request for an already-returned item | Already returned |
| R12 | POL-01 | Delivery supplied as the string “2026-04-01” | TypeError |
| R13 | POL-01 | Request supplied as a timestamp | TypeError |
| R14 | POL-01 | Final-sale flag supplied as the string “false” | TypeError |
| R15 | POL-01 | Already-returned flag supplied as integer 1 | TypeError |
| R16 | POL-03, POL-04, POL-05 | May 2 request for an already-returned final-sale item | Already returned |

## Rejection decision table

This table assumes valid input and a request on or after delivery. Each cell references an executed case.

| Already returned | Final sale | Within the window | Past the window |
| --- | --- | --- | --- |
| No | No | Eligible (R02) | Window expired (R04) |
| No | Yes | Final sale (R07) | Final sale (R10) |
| Yes | No | Already returned (R08) | Already returned (R11) |
| Yes | Yes | Already returned (R09) | Already returned (R16) |

See [recorded results](test-results.md) for the baseline and the two deliberate regressions.
