# Defense lifecycle

Status describes evidence for a specific defense. Track the current product outcome separately. A known check that correctly catches a recurrence can remain Validated while the product is failing.

## Allowed transitions

Choose one destination justified by current evidence. A new record starts as Candidate for a confirmed incident and may advance immediately. The table lists all permitted changes. Staying in the same state requires no transition.

| From | Allowed destinations |
| --- | --- |
| Candidate | Unverified, Partially Verified, Validated, Retired |
| Unverified | Candidate, Partially Verified, Validated, Stale, Retired |
| Partially Verified | Candidate, Unverified, Validated, Stale, Retired |
| Validated | Stale, Retired |
| Stale | Candidate, Unverified, Partially Verified, Validated, Retired |
| Retired | Stale |

## Evidence for entry

- **Candidate** requires a verified incident and no usable defense yet. Returning to design requires a recorded reason and preservation of earlier work.
- **Unverified** requires an identifiable check or procedure with no usable validation observations, or demonstrated failure of the check itself. Preserve contrary results.
- **Partially Verified** requires at least one meaningful observation of the check, an explicit gap and no known counterexample to its effectiveness.
- **Validated** requires the complete [validation comparison](validation.md). Set last_validated to the date full evidence was established. A routine passing rerun does not refresh this date.
- **Stale** requires a concrete reason to doubt applicability, such as a missing test, conflicting requirement, changed assertion or unreliable prior evidence. A transient environment outage alone leaves historical status unchanged. Report current execution as blocked.
- **Retired** requires authorization, a reason, impact on coverage and a replacement ID if applicable. Follow the archive procedure in [immune memory](immune-memory.md). Restoring the same ID requires authorization, an unused active slot and a documented reason. Return through Stale and reassess.

## Preserve the audit trail

When a validated check changes materially, record Stale before assessing the replacement. Leave it Stale until the discrepancy is resolved. Apply destination criteria afresh, even when several steps occur in one edit. Keep the last historical full validation date through downgrades, with the old defense identified in history.

Within authorized writes, log date, previous and new status, reason, evidence reference and any required approval. Synchronize the index. In read-only work, report the proposed transition and do not mutate memory. Never remove, disable or weaken a check as part of a status change.
