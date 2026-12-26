# Contributing to ANTIBODY

Start with one observable failure or one decision the skill gets wrong. Include the smallest sanitized reproduction, expected behavior, actual observation and relevant host version. Never post private project records or secrets.

## Make a focused change

- Keep shared routing and safety boundaries in SKILL.md. Put conditional procedures in references and link them from the entry point.
- Keep installation dependency-free. Keep developer checks under evaluations and README images under docs.
- For a registry change, compare both templates with the memory specification and explain how existing records remain readable.
- Preserve existing assertions. For a changed defense, show the faulty case, corrected case and a nearby valid case. List missing observations explicitly.

## Verify before submitting

Run the optional developer suite from the repository root with Python 3 and SQLite support.

    python -B -m unittest discover -s evaluations -p test_controls.py -v

Run `git diff --check` and inspect changed links and images. For discovery changes follow the [installation checks](evaluations/installation.md). For agent behavior changes, identify the relevant [scenario](evaluations/scenarios.md) and follow the [rubric](evaluations/rubric.md). Distinguish measured outcomes from expected behavior.

In the pull request, describe the impact, files changed, checks run and remaining risks. Update the changelog for user-visible changes.
