# Immunization protocol

Use stages 1 through 5 for a confirmed incident. Start at stage 6 for a subsequent change. If a check exposes a possible recurrence, return to stage 1 with the new evidence.

## 1. Detect

Compare expected and actual behavior under a specific trigger. Cite a failed assertion, a reproducible observation, a runtime error or a developer confirmation. Identify the expected behavior from a contract or confirmed requirement. If the expectation is ambiguous, clarify it before encoding it. A suspicion alone ends the recording workflow.

## 2. Diagnose

Trace the smallest failing input or state transition to the first divergence. Compare a working neighbor. Vary one suspected factor while holding others fixed where practical. Separate symptom, trigger, contributing conditions and verified cause. If competing explanations remain, label the cause unknown and describe the missing observation. A developer report can establish the failure while leaving its cause open.

## 3. Synthesize

State the invariant in observable terms. Search existing checks by behavior and test name. If one already catches the defect, link it and investigate why it was missed. Otherwise extend the closest native test, contract or assertion. Where automation is impractical, specify a safe procedure with setup, action, expected observation and cleanup.

For example, if a reservation can consume the last unit twice, check both the second result and the final stock count. Include a case where two units legitimately permit two reservations. A check that rejects every second request would fail this control.

## 4. Validate

Follow [validation](validation.md) to compare the faulty case, corrected case and valid neighbor. Apply the [lifecycle](lifecycle.md) to the observed evidence. Report unresolved defects separately from defense status.

## 5. Immunize

Within authorized edits, persist only confirmed failures with plausible recurrence and a meaningful invariant. Match component, trigger and behavior before assigning an ID. Reuse a matching record. Keep executable checks in the project's normal test tree.

Use [immune memory](immune-memory.md) to create or update the record and index. Report any unresolved gaps or unsaved proposals.

## 6. Recall

Use the index as a locator. Follow component and dependency matches across renames. Confirm relevance against the current contract. A missing index or conflicting ID limits retrieval confidence. Report the gap and inspect directly related tests.

## 7. Defend

Compare baseline and post-edit observations. Verify that a failure violates the recorded invariant under the relevant trigger. Separate a confirmed recurrence from an unrelated break or a changed requirement. Preserve the assertion when correcting code.

## 8. Adapt

Review missing checks, incompatible assumptions and contradictory evidence under the [lifecycle](lifecycle.md). Revalidate against the current contract before restoring Validated. Document the reason and authorization for any retirement, preserve the original ID and link replacements. Exclude Retired entries from active protection.
