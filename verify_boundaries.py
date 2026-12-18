"""Check that the suite detects two deliberate return-window regressions."""

import unittest
from unittest.mock import patch

from return_policy import RETURN_WINDOW_DAYS
from test_return_policy import ReturnPolicyTests

CONTROLS = {
    29: {
        "test_r03_day_30_is_eligible",
        "test_r05_day_30_across_leap_year_boundary_is_eligible",
    },
    31: {"test_r04_day_31_is_expired"},
}


def main():
    if RETURN_WINDOW_DAYS != 30:
        raise SystemExit("The control assumes a 30-day reference policy.")

    for window, expected_failures in CONTROLS.items():
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReturnPolicyTests)
        result = unittest.TestResult()
        with patch("return_policy.RETURN_WINDOW_DAYS", window):
            suite.run(result)

        failures = {test.id().rsplit(".", 1)[-1] for test, _ in result.failures}
        print(f"{window}-day window | {result.testsRun} tests | failures: {', '.join(sorted(failures))}")
        if (
            result.testsRun != suite.countTestCases()
            or failures != expected_failures
            or result.errors
            or result.skipped
        ):
            raise SystemExit(f"Unexpected results for the {window}-day control.")


if __name__ == "__main__":
    main()
