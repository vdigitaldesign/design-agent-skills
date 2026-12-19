# Get help with DAS

[Install](INSTALL.md) · [Update or roll back](docs/update.md) · [Skill examples](docs/skills.md)

**Suspect a vulnerability?** Use [private security reporting](SECURITY.md). Keep credentials, customer information, and private project material out of public issues.

## Find the right guide

| What happened | Where to look |
| --- | --- |
| A skill is missing or the client can’t load it. | [Codex troubleshooting](packages/codex/docs/advanced-installation.md#troubleshooting) · [Claude Code troubleshooting](packages/claude/docs/advanced-installation.md#troubleshooting) |
| A skill opens, but the result misses a requirement. | [Example requests and checks](docs/skills.md) · [Review a handoff](README.md#scope-and-limitations) |
| You see an old version or two copies. | [Check the source and scope](docs/update.md) |
| You can’t sign in or reach a model or tool. | Check the provider and client setup. Record which service was unavailable. |

## Report a problem

[Open a bug report](https://github.com/vdigitaldesign/design-agent-skills/issues/new?template=bug_report.yml). Include what you know.

- **Setup.** Give the DAS release, client and version, installation route, and model or settings if relevant.
- **Task.** Give the exact invocation with sensitive details removed. For design work, name the requirement the result should satisfy.
- **Result.** Compare what you expected with what happened. Include the smallest example that reproduces it, or explain what prevents reproduction.

## Request a capability

[Open a feature request](https://github.com/vdigitaldesign/design-agent-skills/issues/new?template=feature_request.yml). Describe the decision you need to make, what you tried, and what a useful result would let you do.
