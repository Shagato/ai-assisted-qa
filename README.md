# AI-assisted QA case study

Test a fictional retailer's return eligibility policy. The shopper can request a return up to and including day 30 after delivery. Final-sale items and items already returned are ineligible. The case study focuses on deadline accuracy, rejection reasons and input validation.

**Local evidence.** All 15 checks passed against the intended policy. The same suite caught two deliberately introduced return-window errors. [Execution results](docs/test-results.md)

**Ownership.** The owner commissioned the exercise. Codex designed the case study, wrote the reference function and tests, and ran them. The owner’s independent review and rerun are pending. [Contribution record](docs/ai-contribution.md)

## Reproduce locally

Use Python 3.10 or later and run these commands from the repository root. The recorded run used Python 3.14.4.

```bash
python3 -B -m unittest -v
python3 -B verify_boundaries.py
```

The first command checks the reference policy. The second temporarily substitutes 29-day and 31-day windows in memory. It succeeds only if each substitution produces its expected test failures. The run uses the standard library and fictional inputs.

## Review the evidence

- [Specification](docs/return-policy.md) defines the rule order and date boundary.
- [Test cases](docs/test-cases.md) trace each requirement to an executable check.
- [AI contribution and review](docs/ai-contribution.md) explains what Codex authored and which suggestions were narrowed or deferred.
- [Execution results](docs/test-results.md) record actual outcomes and the limits of the exercise.

Practice walkthrough. Explain why April 1 to May 1 is eligible, why May 2 is expired, and how you can tell the suite would catch either an early or late denial threshold.
