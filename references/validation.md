# Validating a defense

Use this procedure when creating, replacing or revalidating a defense. For routine edits, run the relevant existing checks and report the current result separately from historical validation.

## Establish the comparison

Define the trigger, expected outcome and nearest legitimate alternative before inspecting results. Identify the check by project-relative path and test name or procedure. Use the same assertion and equivalent setup across both implementations. Control clocks, seeds, state and fixtures where relevant. If the check changes, repeat the comparison.

| Evidence | Required observation |
| --- | --- |
| Incident | A concrete failure contradicts an established expectation. Developer confirmation can establish this alone. |
| Faulty case | Reproduce the incident and observe the check reject the faulty implementation at the intended assertion. |
| Corrected case | Observe the same check accept the corrected implementation with the original trigger. Confirm the actual result independently of the exit code. |
| Valid neighbor | Change the relevant boundary or precondition and show that legitimate behavior still succeeds. |
| Related checks | Inspect applicable nearby checks for collateral failures. Compare to baseline and explain unrelated failures or why no further checks apply. |

For a manual procedure, record the setup, action, observable result and cleanup for each case. A written procedure without observations is unverified. For historical runs, require traceable results tied to the same check, relevant code and setup. Identify which observations came from prior runs. A label or summary alone is insufficient.

## Decide what the evidence supports

- Require every applicable row for Validated. Name any missing evidence. If a faulty revision cannot be exercised safely, successful corrected and neighbor checks support at most Partially Verified.
- A skipped test, unrelated exception, failed setup or empty selection proves nothing about detection. Count only meaningful observations. Never retry until a favorable result appears.
- If the faulty case passes unexpectedly or a valid neighbor is rejected, the defense is ineffective. Stop promotion and investigate the check. If the correction still violates the invariant, report the unresolved defect. A correct detection can coexist with an unfixed bug.
- For inconsistent outcomes, isolate the source of variation. Withhold validation while unexplained. For a timing bug, document the schedule or reproduction conditions and all observed outcomes.
- Keep cause confidence separate. A behavioral check can be validated while the mechanism remains unknown. Leave cause null until supported.

Record a short, sanitized observation per case with date, revision or fixture identity, expected and actual results, and any limitations. Apply the [lifecycle](lifecycle.md) before changing status.
