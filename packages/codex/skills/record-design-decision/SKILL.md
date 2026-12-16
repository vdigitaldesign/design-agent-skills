---
name: record-design-decision
description: Turn an authorized human selection, combination, rejection, or request for another round into a scoped design decision record. Use after material alternatives are presented; do not infer approval or fill details the human did not decide.
---

# Record Design Decision

Give the next designer enough evidence to apply the owner's choice and recognize where it stops.

## Packet mode

- With a valid **carried** Design Work Packet, update that packet. Avoid repeating intake or rereading pinned authority merely to confirm it.
- For a **direct single-skill** request ending with the decision, return the Owner Decision Record without creating a packet.
- **Direct expansion** applies when recording grows into a material or uncertain multi-skill chain. Before the first downstream handoff, create exactly one [Design Work Packet](references/packet-projections.md#design-work-packet). Use [governed-view assembly](references/packet-projections.md#governed-view-assembly) with the existing sources and native records.

Refresh a carried packet only when a required field is missing, a source is stale or conflicting, scope or authority changes, or genuinely new evidence appears.

Without a valid packet, read [authority and status](references/authority-and-status.md). Use the [Owner Decision Record template](references/audit-exploration-templates.md#owner-decision-record) for the native decision.

## Workflow

Interpret the response once in the Owner Decision Record. Reuse any exact decision that already governs this scope. Required packets and briefs copy or locate the same decision and evidence.

Verify the scope, authority source, options actually shown and exact human response. Follow stricter consumer policy. Otherwise, accept the commissioning user's explicit selection within its stated scope.

Preserve the response verbatim. Tie each selection, combination, rejection or request for another round to the artifact revisions the owner saw. Record explicit edits, stated reasons, accepted trade-offs, protected boundaries and unchanged facts.

Mark each part `approved`, `rejected` or `proposed` according to the response. Distinguish an unselected alternative from an explicit rejection. Separate open material choices from implementation freedoms.

### What the recipient can recover

Resolve “keep the rest” against the original sources. Carry the selected text and the applicable rules it changes or leaves in force. Preserve each rule's owner, revision, exceptions and conditions for replacement. For an approved exception, identify its trigger and keep the earlier rule everywhere else.

If the message must stand alone or the recipient lacks access, quote each necessary passage verbatim once. Otherwise, point to the controlling passage in the exact revision. Cut repeated explanations. If a source remains unavailable, identify the missing text and the work that depends on it. Keep settled choices intact.

Where a condition matters, check both outcomes using only what the recipient receives.

For example, receipt policy R3 says “Show prices except on gift receipts. Only Finance can change this rule.” The layout owner approves “Put prices beside item names.” On a regular receipt, each price moves beside its item. On a gift receipt, R3 still hides prices. A message giving only the new placement loses both the exception and Finance's authority.

## Ambiguous selections

When the scope is unclear, reactions, silence, vague praise and agent rankings cannot establish approval. Ask only about the unresolved material difference. Give the current findings, viable interpretations, recommendation and trade-offs. If keeping the current behavior remains an option, allow that answer.

Leave missing interaction, content, state and system decisions open. If combining or modifying options creates an undecided material choice, seek explicit approval for that part alone. Preserve exact authorized selections without asking again.

## Next step

If commissioned, derive the non-normative [Human Decision Brief](references/packet-projections.md#governed-view-assembly) from the exact decision and evidence. Pin it to the source packet revision or, without a packet, the exact decision and evidence revisions. For any such brief, check for matching artifact revisions and material additions or omissions against the record.

If the request ends with a decision message, make that message the complete record. Approval covers only the recorded choice. It grants no architecture or implementation authority.

When specification is in scope, send the approved decision and lineage to [write-design-contract](related/write-design-contract.md). If the owner requests another round, return to [explore-design-directions](related/explore-design-directions.md) with the feedback preserved. Continue authorized work in the same turn.

In carried or direct-expansion mode, update the packet from the native decision and actual workflow events. Preserve the packet's source context and authority over routing and gates.

- Update the current step, active sequence, next step and stop.
- Pin the Owner Decision Record and any Human Decision Brief by locator and revision.
- Carry the selected and rejected evidence, findings and trade-offs.
- Record any resolved selection gate and any new gate.
