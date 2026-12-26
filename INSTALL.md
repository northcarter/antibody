# Install ANTIBODY

Open the target project in your coding agent. Access to the source repository is required while it is private. A URL alone does not install a skill.

## Ask your agent

> Install ANTIBODY from https://github.com/northcarter/antibody for this project only. Review the source and report the revision. Follow INSTALL.md for your host. Stop if the destination exists or installation needs authorization. Verify discovery in a fresh session. Leave project instructions and project memory untouched.

## Project installation

Use a reviewed checkout outside the target project. For a reproducible installation, select a specific commit. No package installation, runtime, server or API key is required by the skill.

| Host | Destination relative to the target repository | Explicit invocation |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/skills/) | `.agents/skills/antibody/` | `$antibody` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/antibody/` | `/antibody` |

1. Check for an existing skill of the same name at project and user scope. Resolve duplicates before installing. Create the selected destination only if absent. Avoid links or junctions.
2. Copy `SKILL.md`, `LICENSE`, `references/` and `assets/` into the destination, preserving relative paths. The entry point must be directly inside `antibody/`. Exclude the source repository's Git metadata. Compare copied files with the reviewed revision.
3. Start a fresh session in the project. In Codex CLI, check the skill picker with `$`. In Claude Code, look for `/antibody` in slash command suggestions. If missing, check the working directory, host policy, skill visibility and any duplicate installations.
4. For a read-only smoke test, prefix the following request with the explicit invocation above.

> Review the current project for existing immunity records. Report the matching IDs or explain why none were found. Do not edit files or run tests.

A fresh project may have no records. Installation alone should never create `.antibody/`. When using both hosts, keep the two skill copies at the same revision. Both use the same project memory.

## Optional project guidance

Automatic selection varies by host and version. Codex CLI 0.176.0 and later omit descriptions from the initial list by default. Use explicit invocation when the check matters. With the project owner's approval, add the following guidance to [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) for Codex or [CLAUDE.md](https://code.claude.com/docs/en/memory) for Claude Code.

> Before behavior changes, search the project immunity index if present. Use the antibody skill for relevant records, confirmed failures, regressions and immunity reviews. Skip unrelated formatting and documentation changes.

This guidance cannot enforce execution. Keep required checks in the project's existing test workflow.

## Update or remove

Review the diff and preserve local changes before replacing a previous copy. Verify the new revision in a fresh session. To uninstall, move only the installed skill directory outside discovery paths, then restart and verify absence. Preserve project records and tests. Review any optional guidance separately.

See [discovery results](evaluations/installation.md) for tested versions and scope.
