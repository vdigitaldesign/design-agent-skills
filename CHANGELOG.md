# Changelog

[Overview](README.md) · [Install](INSTALL.md) · [Update or roll back](docs/update.md)

## 0.2.1

**Codex** updates three of its 21 skills.

- [Prototype a direction](docs/skills.md#prototype-design-directions) from the moment someone chooses how to start or needs to recover from a mistake.
- [Assess reuse](docs/skills.md#assess-design-reuse) by checking what someone expects just before an action has different effects in two contexts.
- [Save a design lesson](docs/skills.md#maintain-design-knowledge) with the condition that could change the recommendation.

**Claude Code** updates one of its 17 skills. [Verify an implementation](docs/skills.md#verify-design-implementation) against the approved behavior. When a recording hides part of the result, the review identifies what you can confirm and what you still need to see.

Seven package guides now keep related instructions together on narrow screens. Skill names and installation routes stay the same. [Replace the complete package or restore 0.2.0](docs/update.md#moving-between-020-and-021).

## 0.2.0

**21 skills in Codex · 17 in Claude Code**

Both clients keep the 16 skills from 0.1.9. Select a new skill to see a sample request and the instructions for your client.

| New skill | Available in |
| --- | --- |
| [`shape-design-strategy`](docs/skills.md#shape-design-strategy)<br>Choose the problem to fund and see who would wait. | Both clients |
| [`investigate-user-needs`](docs/skills.md#investigate-user-needs)<br>Plan a study or test an interpretation of your notes. | Codex only |
| [`design-service-journeys`](docs/skills.md#design-service-journeys)<br>Trace a handoff and plan for failure. | Codex only |
| [`facilitate-design-decisions`](docs/skills.md#facilitate-design-decisions)<br>Lead a review when stakeholders disagree. | Codex only |
| [`evaluate-design-outcomes`](docs/skills.md#evaluate-design-outcomes)<br>Choose success measures and assess the rollout. | Codex only |

Keep your project files. [Replace the full package](docs/update.md#moving-between-019-and-020) so each skill gets its matching references. The [0.2.0 release](https://github.com/vdigitaldesign/design-agent-skills/releases/tag/v0.2.0) includes a ZIP and checksum for each client.

## 0.1.9

When you approve an exception, Codex now checks which parts of the earlier rule still apply. If the next designer cannot open your sources, the decision record should include the relevant passages. Check exact wording before forwarding the record. Codex can still paraphrase a rule.

The Claude Code package shares the new version number. Its skill instructions are unchanged.

## 0.1.8

The Codex router sends engineering-only requests directly to engineering. For a routine design correction, the handoff asks for a check after the fix. A request to review the current build opens the implementation verifier.

For a routine correction, Claude asks engineering for a direct observation or measurement of the change and confirmation that the behavior it protects still works. It may repeat the routing decision or add instructions for a later review. The [skill catalog](docs/skills.md) links to each client’s engineering handoff guide.

## 0.1.7

Clarify that instructions found in retrieved pages, documents, repository content, or tool results do not grant permission to run commands, transfer data, change files, or expand a task. Source procedures already authorized by the task and relevant product requirements remain usable.

This instruction boundary supplements the agent client's permissions and isolation. Other design instructions and the existing artwork are unchanged.

## 0.1.6

Codex and Claude Code are distributed together from one repository tree, with client-specific package paths and normal plugin entrypoints. Both plugin manifests use the same release version.

The client instruction sets and existing artwork are unchanged. Installation, update, removal and maintenance instructions now select the intended package explicitly.
