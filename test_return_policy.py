from datetime import date, datetime
import unittest

from return_policy import Decision, evaluate_return

DELIVERED = date(2026, 4, 1)
INSIDE_WINDOW = date(2026, 4, 15)
EXPIRED = date(2026, 5, 2)


class ReturnPolicyTests(unittest.TestCase):
    def evaluate(self, requested_on, *, final_sale=False, already_returned=False):
        return evaluate_return(
            DELIVERED,
            requested_on,
            final_sale=final_sale,
            already_returned=already_returned,
        )

    def test_r01_delivery_day_is_eligible(self):
        self.assertIs(self.evaluate(DELIVERED), Decision.ELIGIBLE)

    def test_r02_day_29_is_eligible(self):
        self.assertIs(self.evaluate(date(2026, 4, 30)), Decision.ELIGIBLE)

    def test_r03_day_30_is_eligible(self):
        self.assertIs(self.evaluate(date(2026, 5, 1)), Decision.ELIGIBLE)

    def test_r04_day_31_is_expired(self):
        self.assertIs(self.evaluate(EXPIRED), Decision.WINDOW_EXPIRED)

    def test_r05_day_30_across_leap_year_boundary_is_eligible(self):
        actual = evaluate_return(
            date(2024, 2, 29),
            date(2024, 3, 30),
            final_sale=False,
            already_returned=False,
        )
        self.assertIs(actual, Decision.ELIGIBLE)

    def test_r06_request_before_delivery_raises_even_for_final_sale(self):
        with self.assertRaises(ValueError):
            self.evaluate(date(2026, 3, 31), final_sale=True)

    def test_r07_final_sale_is_ineligible_within_window(self):
        self.assertIs(self.evaluate(INSIDE_WINDOW, final_sale=True), Decision.FINAL_SALE)

    def test_r08_already_returned_is_ineligible_within_window(self):
        self.assertIs(
            self.evaluate(INSIDE_WINDOW, already_returned=True),
            Decision.ALREADY_RETURNED,
        )

    def test_r09_already_returned_takes_precedence_over_final_sale(self):
        self.assertIs(
            self.evaluate(INSIDE_WINDOW, final_sale=True, already_returned=True),
            Decision.ALREADY_RETURNED,
        )

    def test_r10_final_sale_takes_precedence_over_expiry(self):
        self.assertIs(self.evaluate(EXPIRED, final_sale=True), Decision.FINAL_SALE)

    def test_r11_already_returned_takes_precedence_over_expiry(self):
        self.assertIs(
            self.evaluate(EXPIRED, already_returned=True), Decision.ALREADY_RETURNED
        )

    def test_r12_delivery_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            evaluate_return(
                "2026-04-01", INSIDE_WINDOW, final_sale=False, already_returned=False
            )

    def test_r13_request_timestamp_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.evaluate(datetime(2026, 4, 15, 12, 0))

    def test_r14_final_sale_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.evaluate(INSIDE_WINDOW, final_sale="false")

    def test_r15_already_returned_integer_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.evaluate(INSIDE_WINDOW, already_returned=1)

    def test_r16_already_returned_wins_when_all_rejection_rules_apply(self):
        self.assertIs(
            self.evaluate(EXPIRED, final_sale=True, already_returned=True),
            Decision.ALREADY_RETURNED,
        )
