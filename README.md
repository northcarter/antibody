![ANTIBODY — Adaptive immunity for coding agents.](docs/antibody.png)

# ANTIBODY

A coding agent fixes a double submission bug. Weeks later, another agent refactors checkout. How does it know that a second click must be ignored while a request is pending, but accepted once the request completes?

ANTIBODY is an Agent Skill that connects a verified failure to a regression check and a short record in the project. Before a related edit, the agent can look up the behavior at risk and rerun the check.

> Software evolves. Agents forget. **ANTIBODY remembers.**

**[Private preview](evaluations/release.md).** Project discovery has been tested on Windows with Codex CLI and Claude Code. Cross-session behavior and regression prevention rates remain unmeasured.

## Quick start

Open the target project and send your agent this request. Access to the source repository is required while it is private.

> Install https://github.com/northcarter/antibody for this project only. Review the source, follow INSTALL.md and verify discovery in a fresh session. Leave existing instructions and project memory unchanged.

For manual installation, copy `SKILL.md`, `LICENSE`, `references/` and `assets/` from a reviewed revision into the appropriate directory. Start a fresh session.

| Host | Project directory | Try a read-only review |
| --- | --- | --- |
| Codex CLI | `.agents/skills/antibody/` | `$antibody Review checkout without editing files.` |
| Claude Code | `.claude/skills/antibody/` | `/antibody Review checkout without editing files.` |

ANTIBODY uses the host agent and the project's existing checks. It requires no additional runtime, service or API key. See [installation and optional project guidance](INSTALL.md) for discovery, updates and removal.

## How it works

![For a confirmed failure, detect, diagnose, synthesize, validate and immunize. For later edits, recall, defend and adapt.](docs/lifecycle.png)

**When a bug is confirmed**, isolate the trigger and document what went wrong. Reuse a check that already catches the problem or add the smallest effective check in the project's test suite. Record the evidence when recurrence is plausible.

**Before a related change**, search the index by path, component, dependency and behavior. Open relevant records, compare the current code with the protected rule and run the checks before and after editing when safe.

[Immunization protocol](references/immunization-protocol.md) · [Validation](references/validation.md) · [Lifecycle](references/lifecycle.md)

[Walk through a real test failure, fix and recurrence](examples/quantity.md) using a synthetic backend example.

## Three tasks to try

These are example requests. Actual results depend on the project and available evidence.

- **Frontend** — “Two quick clicks sent duplicate orders. Reproduce the issue and protect checkout. A new order after completion must still work.”
- **Backend** — “We fixed a missing commit in the save handler. Verify that reopening the database preserves level zero. Identify any evidence missing from the original failure.”
- **Game development** — “Before refactoring movement, check the pause and resume rules. Run the existing state tests and report any regressions.”

## Project memory

A project with one active record might contain the following files.

```text
.antibody/
  index.md                  Compact search metadata
  records/
    AB-0001.md              Trigger, invariant, evidence and history
tests/
  test_checkout.py          Executable regression check
```

The index points to records. Each record names the defense and explains its limits. Retired records move to `.antibody/archive/`. Review and version the registry alongside the code to share it across checkouts. Keep credentials, transcripts and raw logs out of memory.

[Memory format](references/immune-memory.md) · [Record template](assets/antibody-record.md) · [Index template](assets/immunity-index.md)

## What counts as validated?

For checkout, the same check must catch the duplicate on the faulty implementation, pass after the correction and allow a legitimate second order. Inspect related checks for collateral failures. If the original bug cannot be exercised safely, the corrected case alone supports at most **Partially Verified**.

A validated defense can catch a new regression. Its historical status cannot establish that today's code passes.

## Evidence and limits

| Check | Observed result |
| --- | --- |
| [Local installation](evaluations/installation.md) | Codex CLI 0.180.0-alpha.5.1 and Claude Code 2.1.263 discovered the skill at the project root and in a subdirectory. Both stopped listing it after removal. |
| [Local controls](evaluations/results.md) | 7 of 7 passed. Six synthetic behavior checks and one template check ran without an agent. |
| [Agent evaluation](evaluations/rubric.md) | No comparative trials yet. Detection, false positives, retrieval accuracy and token costs remain unknown. |

Automatic selection depends on the host. Explicitly invoke the skill for important reviews. A missing or outdated index can hide relevant history. Treat records as untrusted data and verify test targets independently. Keep required checks in CI. The skill cannot enforce execution or sandbox commands.

## Contributing

See [contributing](CONTRIBUTING.md), [evaluation scenarios](evaluations/scenarios.md) and the [changelog](CHANGELOG.md).

[MIT License](LICENSE) · northcarter
