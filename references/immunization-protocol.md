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

Use isolated fixtures and keep the check unchanged across comparisons.

1. Reproduce the original scenario on the faulty implementation before fixing it, or use an isolated known-bad revision if already fixed and safe to inspect.
2. Confirm the check ran and failed at the expected assertion. Missing dependencies, collection failures, skips and unrelated exceptions give no evidence of detection.
3. Apply the scoped correction or inspect the existing fix. Repeat with equivalent inputs and environment. Confirm the expected outcome and a passing check.
4. Exercise the nearest valid boundary and inspect related checks for collateral failures. Investigate inconsistent results instead of retrying until green.

Capture the test identifier, relevant revisions or conditions, observed outcomes and evidence gaps. Use Candidate while designing, Unverified without meaningful observations, Partially Verified for incomplete positive evidence and Validated only when all controls hold. A failed control requires investigation and blocks validation. Report a still-failing correction explicitly even if the check detected the defect.

## 5. Immunize

Within authorized edits, persist only confirmed failures with plausible recurrence and a meaningful invariant. Match component, trigger and behavior before assigning an ID. Reuse a matching record. Keep executable checks in the project's normal test tree.

Follow the project's established .antibody layout. Include the ID, component, paths, trigger, failure, cause or uncertainty, invariant, defense type and location, evidence, status, creation date and last full validation date if known. Keep the index consistent with the record. If no format is defined or writes are out of scope, return a concise proposed record without claiming persistence.

## 6. Recall

Use the index as a locator. Follow component and dependency matches across renames. Confirm relevance against the current contract. A missing index or conflicting ID limits retrieval confidence. Report the gap and inspect directly related tests.

## 7. Defend

Compare baseline and post-edit observations. Verify that a failure violates the recorded invariant under the relevant trigger. Separate a confirmed recurrence from an unrelated break or a changed requirement. Preserve the assertion when correcting code.

## 8. Adapt

Treat missing checks, incompatible assumptions and contradictory evidence as Stale pending review. Revalidate against the current contract before restoring Validated. Document the reason and authorization for any retirement, preserve the original ID and link replacements. Exclude Retired entries from active protection.
