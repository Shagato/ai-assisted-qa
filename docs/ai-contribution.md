# AI contribution and review

The project owner requested a local AI-assisted QA case study with executable tests and observed evidence. Codex chose the fictional return workflow, drafted its specification, designed the test cases, implemented the reference function and ran the suite. The owner has yet to review the decisions or rerun the suite. The idea review below records Codex’s decisions during implementation.

| Candidate idea | Disposition and reason |
| --- | --- |
| Try requests just before, on and just after the deadline. | Kept as R02–R04. Each case has a fixed date pair and a specific expected decision. |
| Test leap-year date handling. | Narrowed to a leap-day delivery with a day-30 request in R05. A leap-day example without a deadline assertion would provide weaker evidence. |
| Check blocked items. | Expanded into individual reasons and explicit precedence in R07–R11. A generic “ineligible” assertion could pass even if the wrong reason were returned. |
| Check malformed inputs. | Scoped to inputs the Python boundary actually receives in R06 and R12–R15. Browser forms, refund amounts and payment exceptions sit outside this target. |
| Use the green baseline as evidence. | Added two isolated deadline changes. The controls show whether the tests catch both rejecting a valid day-30 return and accepting an expired day-31 return. |

Codex checked expectations against the written rule table and used fixed dates in the tests. The expected answers are independent of the implementation's deadline constant, so replacing the constant can reveal an error. The same assistant authored both the implementation and the tests. An independent review of policy and coverage is still useful.

## Follow-up coverage review

Codex mapped the rejection reasons across both item flags and the deadline. This exposed one missing combination where all three rejection conditions apply together. Codex added R16 and ran the 16-case suite and deadline controls. The existing policy still takes the already-returned reason first. The [decision table](test-cases.md#rejection-decision-table) shows the complete set of combinations.

## Owner review pending

| Review item | Evidence to record after completing it |
| --- | --- |
| Calculate R03 and R04 by hand | The elapsed days and expected decision for each date pair |
| Review R09 | Whether the chosen rejection reason is clear when both flags apply, and what you would change if needed |
| Rerun the baseline and controls | Your command output and the case IDs that catch each deliberate deadline change |

Codex did the local polish verification. The review items above remain open for the owner.
