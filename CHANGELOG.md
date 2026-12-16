# Changelog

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
