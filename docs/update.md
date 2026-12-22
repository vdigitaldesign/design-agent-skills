# Update or remove DAS

[Overview](../README.md) · [Install](../INSTALL.md) · [Release changes](../CHANGELOG.md)

Record the installed version, source, and scope. Back up local edits outside the folders your client scans. Keep the original release or backup until the replacement works.

| Installation | Where to start |
| --- | --- |
| Codex plugin | [Inspect the plugin and marketplace](#codex-plugin) |
| Claude Code plugin | [Check the project scope](#claude-code-plugin) |
| Project copies | [Identify folders and lock entries](#project-local-skills) |

## Moving between 0.2.0 and 0.2.1

Both versions include the same 21 Codex skills and 17 Claude Code skills. You can keep your project files. Replace the whole package so its instructions and references stay together.

1. Check which installation route and scope you use. Remove that installation as described below.
2. Follow the [0.2.1 installation guide](../INSTALL.md) or [restore 0.2.0](#restore-a-previous-release).
3. Open a new session. Check the plugin version and scope, or check the copied skill folders and lock entries.

## Moving between 0.1.9 and 0.2.0

Version 0.2.0 keeps all 16 earlier skill names. Both clients add [design strategy](skills.md#shape-design-strategy). Codex also adds [research](skills.md#investigate-user-needs), [service journeys](skills.md#design-service-journeys), [facilitation](skills.md#facilitate-design-decisions), and [outcome metrics](skills.md#evaluate-design-outcomes).

1. Remove the installed version using the instructions for its route below.
2. Install the complete [0.2.0 package](https://github.com/vdigitaldesign/design-agent-skills/blob/v0.2.0/INSTALL.md) or [restore the earlier version](#restore-a-previous-release). Keep each skill together with its references.
3. Start a new session. Check the source, version, and enabled state for plugins, or the folders and lock entries for copies.

Keep your design documents. They need no conversion. If you only want to remove DAS, stop after removal and check that the targeted entries are gone.

## Native plugins

Inspect other scopes before removing a marketplace. Another project may still rely on it.

### Codex plugin

Run `codex plugin list` and `codex plugin marketplace list`. After confirming the DAS plugin and its marketplace, remove them.

```sh
codex plugin remove design-agent-skills@design-agent-skills &&
codex plugin marketplace remove design-agent-skills
```

To reinstall, use the [Codex plugin instructions](../INSTALL.md#codex-plugin).

### Claude Code plugin

For a project installation, run this command from the project directory.

```sh
claude plugin uninstall design-agent-skills@design-agent-skills --scope project --keep-data
```

Remove the project’s marketplace declaration only if no other installation needs it.

```sh
claude plugin marketplace remove design-agent-skills --scope project
```

To reinstall, use the [Claude Code plugin instructions](../INSTALL.md#claude-plugin).

## Project-local skills

1. Identify the DAS folders in `.agents/skills/` or `.claude/skills/`. Check for symlinks and matching entries in `skills-lock.json`.
2. Check which agents use each folder. If another agent still uses a folder, keep it and its lock entry.
3. Remove only the intended copies and their matching lock entries. When names overlap, see the [Codex example of removal by path](../packages/codex/docs/advanced-installation.md#selective-removal-from-a-mixed-client-project).
4. For a replacement, use the exact package URL for [Codex](../INSTALL.md#codex-project-local-skills) or [Claude Code](../INSTALL.md#claude-project-local-skills).

In an isolated project containing only disposable DAS copies, Skills CLI can remove the selected names. Review any proposed bulk update first. It may affect unrelated skills.

## Restore a previous release

To return to 0.2.0, use the [0.2.0 installation commands](https://github.com/vdigitaldesign/design-agent-skills/blob/v0.2.0/INSTALL.md) for your client. The [previous release](https://github.com/vdigitaldesign/design-agent-skills/releases/tag/v0.2.0) includes both archives and checksums.

Use the [0.1.9 installation commands](https://github.com/vdigitaldesign/design-agent-skills/blob/v0.1.9/INSTALL.md) to return to 16 skills. For copies, confirm that the added names are absent from both the skill folders and the lock file.

For another version, use the source and commands listed for that [release](https://github.com/vdigitaldesign/design-agent-skills/releases). Reinstalling the same version refreshes the files. To check the design behavior you rely on, try a familiar task in a new session.
