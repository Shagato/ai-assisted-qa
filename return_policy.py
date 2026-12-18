"""Eligibility decisions for a fictional retailer's standard return policy."""

from datetime import date
from enum import Enum

RETURN_WINDOW_DAYS = 30


class Decision(Enum):
    ELIGIBLE = "eligible"
    ALREADY_RETURNED = "already_returned"
    FINAL_SALE = "final_sale"
    WINDOW_EXPIRED = "window_expired"


def evaluate_return(
    delivered_on: date,
    requested_on: date,
    *,
    final_sale: bool,
    already_returned: bool,
) -> Decision:
    """Apply the policy to calendar dates and the item's return status."""
    if type(delivered_on) is not date or type(requested_on) is not date:
        raise TypeError("Delivery and request must be calendar dates")
    if type(final_sale) is not bool or type(already_returned) is not bool:
        raise TypeError("Item status flags must be booleans")

    elapsed_days = (requested_on - delivered_on).days
    if elapsed_days < 0:
        raise ValueError("Request date cannot precede delivery")
    if already_returned:
        return Decision.ALREADY_RETURNED
    if final_sale:
        return Decision.FINAL_SALE
    if elapsed_days > RETURN_WINDOW_DAYS:
        return Decision.WINDOW_EXPIRED
    return Decision.ELIGIBLE
