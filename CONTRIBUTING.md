# Contributing to Design Agent Skills

[Overview](README.md) · [Support](SUPPORT.md) · [Security reporting](SECURITY.md)

Start with a concrete task and the result someone needs. Identify the client, DAS version, installation route, and files involved. Preserve unrelated work.

## Find the source

| Change | Where to edit |
| --- | --- |
| Shared user guides | [README](README.md), [installation](INSTALL.md), [skill examples](docs/skills.md), or [updates](docs/update.md) |
| Codex instructions or package docs | [Codex sources and checks](packages/codex/CONTRIBUTING.md) |
| Claude Code instructions or package docs | [Claude Code sources and checks](packages/claude/CONTRIBUTING.md) |

The root marketplace files select `packages/codex` and `packages/claude`. Each package owns its instructions and integrity checks. Edit the source and regenerate any supporting copies together. Changing pinned instructions requires a new source identity and evidence for the affected behavior.

## Write for the reader

Use clear US English. Use UX Writing and Humanizer when available. These are contributor tools. Installed skills work without them.

Keep commands, conditions, facts, and known limitations accurate. Help readers find a skill by the task it solves. Link to its example and identify which clients include it.

Keep credentials, customer material, private links, local paths, internal development stages, evaluation grades, and raw logs out of public copy and metadata.

## Check your changes

Use Python 3.9 or later from the repository root. After authorized documentation or metadata changes, refresh the generated files.

```sh
python3 scripts/manage.py sync
```

Run the repository checks and offline tests.

```sh
python3 scripts/manage.py check
python3 -m unittest discover -s tests -v
```

For changes to the README, inspect the rendered page at narrow and desktop widths. Follow the links a reader would use. Check artwork, client labels, tables, and commands.

## Build optional archives

Choose a new directory outside this checkout. Replace the example path with your destination.

```sh
python3 scripts/manage.py build --output-dir /absolute/new/output
```

## Describe the result

In the [pull request](.github/PULL_REQUEST_TEMPLATE.md), explain the user-visible change, what you checked, and what remains untested. Offline package checks establish file integrity. To report model behavior, preserve the original output and distinguish it from any later corrections.
