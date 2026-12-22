# Install Design Agent Skills 0.2.1

[Overview](README.md) · [Examples](docs/skills.md) · [Updates](docs/update.md)

Choose **one route per client**. Both routes include the full set for that client. If DAS is already installed, [check its source and scope](docs/update.md) before replacing it.

| Client | Native plugin | Project copies |
| --- | --- | --- |
| Codex<br>21 skills | [Plugin](#codex-plugin) | [Skills CLI](#codex-project-local-skills) |
| Claude Code<br>17 skills | [Plugin](#claude-plugin) | [Skills CLI](#claude-project-local-skills) |

## Before you start

- **Native plugin.** Your client needs its `plugin` commands. Prefer this route when [both clients share a project](#projects-used-by-both-clients).
- **Project copies.** Install Git, npm, and Node.js 22.20 or later. Run the command from the project root. The source URL selects the client instructions. The `--agent` flag sets the destination.
- **Access.** Sign in through your client. Your environment supplies model access. Only the optional maintenance checks require Python 3.9 or later.

## Codex plugin

Run in your terminal.

```sh
codex plugin marketplace add vdigitaldesign/design-agent-skills --ref v0.2.1 &&
codex plugin add design-agent-skills@design-agent-skills &&
codex plugin list
```

Check that the list shows the enabled plugin at version `0.2.1`. Open a new project session and select **Design Agent Skills: Design Router** or type `$design-agent-skills:design-router`.

## Codex project-local skills

Other agents may read `.agents/skills/`. Protect any existing folders with the same names before installing.

```sh
npx --yes skills@1.7.4 add https://github.com/vdigitaldesign/design-agent-skills/tree/v0.2.1/packages/codex --agent codex --skill '*' --copy --yes
```

Check for 21 DAS folders in `.agents/skills/` and matching entries in `skills-lock.json`. Open a new session and type `$design-router`.

## Claude plugin

Run from your project directory. These commands install the plugin for this project through the DAS marketplace. The marketplace is independent of Anthropic’s directory.

```sh
claude plugin marketplace add 'vdigitaldesign/design-agent-skills#v0.2.1' --scope project &&
claude plugin install design-agent-skills@design-agent-skills --scope project &&
claude plugin list
```

Check that the list shows the enabled plugin at version `0.2.1` in the project scope. Open a new Claude Code session and type `/design-agent-skills:design-router`.

## Claude project-local skills

Run from your project directory.

```sh
npx --yes skills@1.7.4 add https://github.com/vdigitaldesign/design-agent-skills/tree/v0.2.1/packages/claude --agent claude-code --skill '*' --copy --yes
```

Check for 17 DAS folders in `.claude/skills/` and matching entries in `skills-lock.json`. Open a new Claude Code session and type `/design-router`.

## Projects used by both clients

Use native plugins when both clients work in the same project. Skills CLI records the source of each copied skill by name. The clients share 17 names. Installing both sets of copies can replace the source recorded for the first set.

If you need copies, choose **one client package** for that project. Keep the supporting files in each skill folder.

## Try a first task

Use the [checkout review](README.md#start-a-task) or [pick an example](docs/skills.md). If the skill is missing, check the instructions for [Codex](packages/codex/docs/advanced-installation.md#troubleshooting) or [Claude Code](packages/claude/docs/advanced-installation.md#troubleshooting).

## Verify or maintain a checkout

For a repository checkout, run these optional checks from its root.

```sh
python3 scripts/manage.py check
python3 -m unittest discover -s tests -v
```

The first command checks the client packages, source versions, marketplace paths, local links, and manifests. The second runs offline maintenance tests. Both leave your installations untouched and run without a model.
