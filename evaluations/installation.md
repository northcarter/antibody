# Project installation checks

Windows, skill revision `d451ca3`. Each host used its own disposable Git repository and isolated configuration directory. No model prompt was submitted.

| Host | Before | Project root | Nested src directory | After removal |
| --- | --- | --- | --- | --- |
| Codex CLI 0.180.0-alpha.5.1 | Absent | Enabled, repo scope | Enabled, repo scope | Absent |
| Claude Code 2.1.263 | Absent | Command listed | Command listed | Absent |

## Reproduce

1. Start with a new Git repository, no parent skills and an empty host configuration directory. Set CODEX_HOME or CLAUDE_CONFIG_DIR for the test process only.
2. Start a fresh CLI process for every observation. Confirm that antibody is absent.
3. Follow the [project installation procedure](../INSTALL.md) for one host. Check the eight files from the tested revision byte for byte against the source.
4. Check discovery from the root and again from a new src subdirectory. Move the installed directory outside the project and confirm absence from the root. Repeat in a separate fixture for the other host.

For Codex the probe initialized the local app server over stdio and requested `skills/list` with the working directory and forceReload enabled. For Claude Code the probe used print mode with stream-json input and output, verbose logging mode, strict MCP configuration and session persistence disabled. It inspected the commands returned by the initialize control request. These interfaces can change between releases. The interactive pickers provide a manual alternative.

This checks local file installation and discovery only. Remote retrieval, automatic activation, interactive invocation, cross-session recall, enforcement of security guidance and other hosts remain unverified.
