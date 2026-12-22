---
name: assess-design-reuse
description: Compare existing product patterns, official platform solutions, trusted libraries, and custom design before choosing a UI/UX approach. Use when reuse versus adaptation or custom work is open; do not let popularity or availability substitute for product fit.
---

# Assess Design Reuse

Find the strongest suitable existing solution before proposing custom design. Show the designer what to keep, what to change and why.

## Workflow

Reuse a valid Design Work Packet without repeating intake or rereading pinned sources just to confirm them. Otherwise, read [authority and status](references/authority-and-status.md).

State the required behavior, material states, constraints, protected boundaries and current design-system posture. Apply that posture within its approved scope. Distinguish a requirement from the earlier design that met it. Approval of the behavior can leave the layout open.

Look first for an effective product pattern, then an approved design system primitive. Next consider official platform solutions, then trusted libraries or established patterns. Skip irrelevant candidates.

Where practical, verify candidates against primary or authoritative sources. Record provenance, freshness, known non-fit, supersession and relevant license concerns. Popularity, screenshots and matching names confer no design authority.

Compare functional and interaction fit, full state coverage, accessibility, responsive behavior, localization, design system compatibility and customization costs that affect design. Identify material gaps.

## Test the interaction

When an action could have different effects, vary one condition that matters and trace the same action again. Work back from each result to the last moment the person can change their choice. What tells them which result to expect then? A valid result can still be the wrong one.

A photo viewer shows one image. Another photo remains selected in a different album. If Send clearly shares only the visible image, keep the preview. If Send shares both, that same preview hides an outgoing photo. Let people inspect and change the set before sending. A receipt comes too late to prevent a mistake.

If several explanations fit, distinguish evidence from assumptions. Suggest a check that could change your recommendation.

For example, ask which photos people expect to send before revealing the set. Then see whether they can send just the visible photo. If they expect both but removing one clears both, let them remove one without losing the other. A clearer count would leave them stuck.

## Decision rules

Reuse what fits the product outcome and constraints. If a bounded adaptation closes a gap, explain its benefit and cost. Consider custom design when nothing fits or when custom work would be clearer and safer than extensive adaptation. Apply the same exploration, state design, accessibility, validation and owner decision to any material custom direction.

Recommend a choice when supported. Give the evidence, trade-offs, residual decisions and a fallback. If evidence is incomplete, compare the viable options and identify the missing fact that matters. Send open material choices to [explore-design-directions](related/explore-design-directions.md).

## Packet mode

For a direct assessment alone, return the Reuse Assessment without creating a packet. Use the [assessment template](references/audit-exploration-templates.md#reuse-assessment) only for a durable or complex comparison.

Refresh a carried packet only for missing required fields, stale or conflicting sources, changed scope or authority, or new candidate evidence.

If direct work expands into a material or uncertain multi-skill task, create exactly one [Design Work Packet](references/packet-projections.md#design-work-packet) before the first downstream handoff.

Update a carried or new packet with the current step, assessment locator and revision, candidate evidence, recommendation and residual decisions. Include findings to preserve, the active sequence, next gate and stop.

Inspecting code, an API or a data contract for fit provides evidence. It does not start an operational workflow without mutation, implementation, diagnosis or a stronger consumer rule.

Use the [Design Knowledge Index](references/design-knowledge-index.md) only when candidates or findings matter across tasks. Send only reusable provenance, non-fit, rejection or supersession evidence to [maintain-design-knowledge](related/maintain-design-knowledge.md). Skip a registry or permanent entry for a one-off comparison.
