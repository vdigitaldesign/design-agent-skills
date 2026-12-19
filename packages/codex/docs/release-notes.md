# DAS 0.2.0

## What changed

Use `shape-design-strategy` to decide which problem to tackle first. Ask who would have to wait and what evidence would change the recommendation.

Codex also adds four skills. Use `investigate-user-needs` to interpret research, `design-service-journeys` to trace a service across teams, `facilitate-design-decisions` to lead a review, and `evaluate-design-outcomes` to check the result after launch.

Keep your existing project files. Replace the installed package as a whole so each skill gets the matching references.

## Decision records

When you approve an exception, Codex checks which parts of the earlier rule still apply. If the next designer cannot open your sources, the decision record should include the relevant passages. Check exact wording before forwarding the record. Codex can still paraphrase a rule.

For example, a layout change puts prices beside item names. A rule that hides prices on gift receipts still applies. The record should tell the next designer what to show on each receipt.

## Existing handoffs

The Codex router hands an engineering-only request straight to engineering. When a product rule already determines the fix, the handoff includes a focused check for engineering to perform after the change. Ask the router to review the current build when you want an implementation check now.

The [skill catalog](skills.md) lists the available design tasks. The [engineering guide](../references/engineering-integration.md) explains how to use the handoff with your existing engineering workflow.

## Install or upgrade

Use the [installation guide](../INSTALL.md) for the Codex plugin or project-local skills. To replace an existing installation, use the [upgrade steps](advanced-installation.md#replace-an-earlier-installation). You can restore the [0.1.9 release](https://github.com/vdigitaldesign/design-agent-skills/releases/tag/v0.1.9).

The [Claude Code edition](https://github.com/vdigitaldesign/design-agent-skills/tree/v0.2.0/packages/claude) has its own installation guide and changelog.

## Verification scope

See [supported configurations and known limits](advanced-installation.md#support-and-evidence). Report ordinary problems through [support](../SUPPORT.md) and suspected vulnerabilities through [private reporting](../SECURITY.md). The [MIT license](../LICENSE) applies.
