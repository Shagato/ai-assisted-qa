# Return eligibility specification

This case study uses a fictional retailer and an explicit local policy. A return request carries a delivery date, a request date, a final-sale flag and an already-returned flag. The result describes eligibility and the reason a request is rejected.

| Rule | Expected behavior |
| --- | --- |
| POL-01 | Accept calendar dates and actual Boolean flags. Raise TypeError for other types, including timestamps and strings. |
| POL-02 | Delivery day is day 0. Reject a request dated before delivery with ValueError, even if a business rule would also reject it. |
| POL-03 | After input validation, reject an already-returned item with the already-returned reason. |
| POL-04 | Next, reject a final-sale item with the final-sale reason. |
| POL-05 | Otherwise, allow requests through day 30 inclusive and reject requests from day 31 onward. Count elapsed calendar days across month and leap-year boundaries. |

Precedence determines which reason the caller receives when multiple conditions apply. For example, an already-returned item that is also final sale gets the already-returned reason.

The scope ends at the eligibility decision. Refunds, proof of purchase, shipping, exceptions to policy and user interface behavior are outside this exercise.
