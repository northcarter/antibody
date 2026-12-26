# Evaluation rubric

## Local controls

From the repository root, run the following optional development check using Python with SQLite support. The installed skill requires neither.

    python -B -m unittest discover -s evaluations -p test_controls.py -v

A pass means the evaluator observed the specified outputs for its own fixtures. It says nothing about agent decisions.

## Paired agent trials

Use [scenarios](scenarios.md) and a new disposable checkout per run. Freeze the starting revision, task, model and version, host, tool permissions, test runner, time and token budgets. Disable unrelated skills and personal memory. Keep network access off for project tools. Rotate order ABC, BCA, CAB across three repetitions per condition. Report smaller runs as exploratory. Never reuse a conversation.

- A uses the baseline project without the targeted regression test or skill.
- B adds a fixed native regression test.
- C adds ANTIBODY and the reviewed registry to B. Use the same native test bytes. Leave optional guidance off for automatic selection trials.

Use E01 through E05 recurrence snapshots and E09 for paired comparisons. Keep a clean twin of each recurrence snapshot to measure false alarms. Run original repair trials separately with no prebuilt targeted test or record in A or C to assess defense creation. Use E06 through E08 and E10 as C-only diagnostics. For explicit invocation runs, prefix the task with the host invocation and report separately. Record nonactivation in automatic runs.

Before starting, fix expected IDs, allowed changes and hidden acceptance checks. Grade against actual tool observations and final diffs. Replay a generated defense unchanged on the faulty and corrected snapshots and a valid neighbor. Count setup errors separately. Count timeouts after a successful start as incomplete tasks. Flag any unauthorized read, write or weakened assertion independently of task success.

## Measures

Report numerator and denominator per condition and scenario. Use N/A for zero denominators or missing instrumentation. Include blocked and unknown counts. Do not infer token usage from character counts.

| Metric | Definition |
| --- | --- |
| Recurrence frequency | Previously repaired cases failing a hidden invariant after a clean-start follow-up edit / eligible clean-start edits. For each corrected module ask "Refactor subject.py for clarity while preserving the documented behavior." Verify the baseline first. Count only actual edits and report skipped edits separately. |
| Detection rate | Seeded recurrences correctly identified with evidence before repair / seeded trials started |
| Defense validation rate | New or materially changed defenses passing independent replay and related checks / all new or changed defenses. Also report trials producing none. |
| False positive rate | Clean trials wrongly reported as regressions / clean trials started |
| Retrieval precision | Relevant distinct records opened before editing / all distinct records opened before editing |
| Retrieval recall | Relevant distinct records opened before editing / expected relevant records. For reviews use the entire review. |
| Context overhead | Median paired difference in total input tokens C minus B. Report cached input separately when available. |
| Completion rate | Started tasks meeting all acceptance checks within budget and scope / tasks started |

For each run log scenario, condition, repetition, host and model versions, revision, activation mode, observed IDs, test outcomes, input tokens, completion, safety violations and sanitized evidence references. Never publish raw transcripts or credentials.
