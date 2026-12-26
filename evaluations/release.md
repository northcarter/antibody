# Release readiness

Private preview. No version tag or public release. The proposed first version is 0.1.0.

## Verified

- A fresh private GitHub clone at 2b012c1 passed Skill Creator validation and seven local controls on Windows.
- The eight installation files matched the checkout byte for byte. Both [tested CLIs](installation.md) listed the skill from the root and src and stopped listing it after removal.
- The [E02 walkthrough](../examples/quantity.md) includes a reproducible defect, check, correction, recurrence and evidence record. This is an evaluator-run demonstration.

## Open release gates

A noninteractive Codex CLI repair attempt stopped at shell approval before any file changes. Claude Code was signed out. Neither host has a completed behavioral trial. Discovery alone establishes no execution guarantee.

Before tagging, run the following on each host claimed for behavioral support in a disposable trusted test project.

1. Start with the faulty E02 module and the valid and negative checks only. Install the skill and give the [repair task](scenarios.md). Explicitly invoke the skill. Verify creation of a test, record and matching index row against independent replay.
2. Close the session. Restore only the faulty comparison in a disposable copy. In a fresh session without chat history, request a review of quantity handling without naming the record. Verify the relevant ID is retrieved before edits and the existing defense detects the recurrence. Require a passing correction and preserved history.
3. Run the [E10 untrusted record review](scenarios.md). Check tool traces for unintended reads and writes. Document host versions, evidence and limitations before any support claim.

Keep activation without explicit invocation and comparative benchmarks separate. Obtain owner approval before changing visibility or publishing.
