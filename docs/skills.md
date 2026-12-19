# Design skill examples

[Overview](../README.md) · [Install](../INSTALL.md) · [Invocation](#invoke-a-skill)

A support team wants fewer missed callbacks. Each request below asks a different question about that service. Choose the question closest to yours and replace the details with your own sources and constraints.

Each example pairs a request with a way to check the answer. The client links open the skill instructions. See typical results for all [21 Codex skills](../packages/codex/docs/skills.md) and [17 Claude Code skills](../packages/claude/docs/skills.md).

[Understand](#understand-the-task) · [Review](#review-what-exists) · [Explore](#create-and-explore) · [Decide](#carry-decisions-forward) · [Deliver](#deliver-and-check)

## Understand the task

### design-router

> Help me work out why customers miss callbacks and what we could try.

If all you have is a call log, the agent can identify when calls go unanswered. The reason still needs investigation.

[Codex](../packages/codex/skills/design-router/SKILL.md) · [Claude Code](../packages/claude/skills/design-router/SKILL.md)

### frame-design-task

> What can we change if staffing and opening hours are fixed?

A pilot could change how people book an existing slot. Extending service into the evening would exceed the brief.

[Codex](../packages/codex/skills/frame-design-task/SKILL.md) · [Claude Code](../packages/claude/skills/frame-design-task/SKILL.md)

### shape-design-strategy

> Should we call sooner or let people pick a time? What evidence would change your recommendation?

Would the choice still help someone who can’t answer an unexpected call?

[Codex](../packages/codex/skills/shape-design-strategy/SKILL.md) · [Claude Code](../packages/claude/skills/shape-design-strategy/SKILL.md)

### reconstruct-design-context

> Compare the help page, booking form, and staff guide. What exactly have we promised?

Check that each promise points to a source. A line in the app might conflict with a staffing rule.

[Codex](../packages/codex/skills/reconstruct-design-context/SKILL.md) · [Claude Code](../packages/claude/skills/reconstruct-design-context/SKILL.md)

### investigate-user-needs

> The logs say “no answer.” How could we tell whether people were busy or distrusted the number?

Ask people about the last missed call before suggesting either reason. Would a different time or a recognizable caller ID have helped?

[Codex only](../packages/codex/skills/investigate-user-needs/SKILL.md)

## Review what exists

### audit-design-surface

> Can a keyboard user find and change a booked time? Show where the flow breaks.

If focus disappears when the time picker closes, check where the next Tab press takes the user.

[Codex](../packages/codex/skills/audit-design-surface/SKILL.md) · [Claude Code](../packages/claude/skills/audit-design-surface/SKILL.md)

### audit-design-system

> Which patterns cover a time slot becoming unavailable? Where do their rules conflict?

Does the shared pattern explain what happens to the previous booking, or does each screen decide separately?

[Codex](../packages/codex/skills/audit-design-system/SKILL.md) · [Claude Code](../packages/claude/skills/audit-design-system/SKILL.md)

### assess-design-reuse

> Can our appointment picker handle a callback window that spans two hours?

Check what reaches the confirmation screen. A picker that displays a range might still save only its start time.

[Codex](../packages/codex/skills/assess-design-reuse/SKILL.md) · [Claude Code](../packages/claude/skills/assess-design-reuse/SKILL.md)

## Create and explore

### explore-design-directions

> Compare a scheduled call with a return call that keeps my place in line. Who loses out in each?

If the customer misses the next call, do they keep their place, choose another time, or start over?

[Codex](../packages/codex/skills/explore-design-directions/SKILL.md) · [Claude Code](../packages/claude/skills/explore-design-directions/SKILL.md)

### design-service-journeys

> The app confirms a time, but the call queue still shows the old one. Who can fix it before the call?

Compare when the app sent the change with when the agent received the call list. Which team could still intervene?

[Codex only](../packages/codex/skills/design-service-journeys/SKILL.md)

### develop-visual-direction

> How would you make the booked time easy to spot without relying on color?

Compare the booked time with the next available time. Can you tell which one is yours in grayscale?

[Codex](../packages/codex/skills/develop-visual-direction/SKILL.md) · [Claude Code](../packages/claude/skills/develop-visual-direction/SKILL.md)

### prototype-design-directions

> Let me try changing the time when another customer takes the last slot.

After the conflict, try again. Can you still see the original booking and the remaining options?

[Codex](../packages/codex/skills/prototype-design-directions/SKILL.md) · [Claude Code](../packages/claude/skills/prototype-design-directions/SKILL.md)

## Carry decisions forward

### facilitate-design-decisions

> Support wants a time range. Sales wants an exact time. What can we agree on in this meeting?

The group may be able to agree on wording today. Who can commit the staffing needed for an exact time?

[Codex only](../packages/codex/skills/facilitate-design-decisions/SKILL.md)

### record-design-decision

> We approved a time range for the pilot. Record that choice and leave the reminder text open.

Could another team tell that the pilot decision leaves both the reminder text and a wider rollout open?

[Codex](../packages/codex/skills/record-design-decision/SKILL.md) · [Claude Code](../packages/claude/skills/record-design-decision/SKILL.md)

### evolve-design-system

> Three teams show uncertain times differently. Should we change the shared pattern?

Check what would happen to appointments with guaranteed start times if every team had to show a range.

[Codex](../packages/codex/skills/evolve-design-system/SKILL.md) · [Claude Code](../packages/claude/skills/evolve-design-system/SKILL.md)

### publish-design-system-canon

**Publication changes shared guidance.** Use this request only with approval to publish the exact revision to the specified destination.

> Publish the approved time-range guidance from [revision] to [system guide]. Leave the picker unchanged.

Compare the published change with the approved text. Check that the picker stayed the same.

[Codex](../packages/codex/skills/publish-design-system-canon/SKILL.md) · [Claude Code](../packages/claude/skills/publish-design-system-canon/SKILL.md)

## Deliver and check

### write-design-contract

> We agreed that a failed time change must preserve the original booking. Write the handoff and leave storage details to engineering.

An engineer should know what the customer keeps without having to adopt a particular storage method.

[Codex](../packages/codex/skills/write-design-contract/SKILL.md) · [Claude Code](../packages/claude/skills/write-design-contract/SKILL.md)

### validate-design-contract

> Could two engineers read this spec and keep different bookings after an error?

What if the app times out after the server accepts the new slot? Make any missing decision explicit.

[Codex](../packages/codex/skills/validate-design-contract/SKILL.md) · [Claude Code](../packages/claude/skills/validate-design-contract/SKILL.md)

### verify-design-implementation

> Simulate a failed change in the preview. Check whether the original booking survives.

A message saying “booking saved” tells you what the screen displayed. Reopen the booking to check which time persisted.

[Codex](../packages/codex/skills/verify-design-implementation/SKILL.md) · [Claude Code](../packages/claude/skills/verify-design-implementation/SKILL.md)

### evaluate-design-outcomes

> Missed calls fell, but fewer people booked. Did more people get help? Who took on extra work?

Check whether the count includes people who could no longer book. Look for work that shifted to another team.

[Codex only](../packages/codex/skills/evaluate-design-outcomes/SKILL.md)

### maintain-design-knowledge

> Link the pilot decision to the current pattern. Make it clear which exceptions have expired.

Can the next team find why the rule changed without applying an expired exception?

[Codex](../packages/codex/skills/maintain-design-knowledge/SKILL.md) · [Claude Code](../packages/claude/skills/maintain-design-knowledge/SKILL.md)

## Invoke a skill

Open a new session in your project. Start with `design-router` if you want help choosing. To call a specialist directly, use its name with the prefix for your installation. For example, ask which callback problem to address first.

| Installation | Type before your request |
| --- | --- |
| Codex plugin | `$design-agent-skills:shape-design-strategy` |
| Codex project copies | `$shape-design-strategy` |
| Claude Code plugin | `/design-agent-skills:shape-design-strategy` |
| Claude Code project copies | `/shape-design-strategy` |

If the answer would change product behavior, name the choice you approve before handing it to engineering. A local pilot decision applies only to that pilot.

For an approved change, see the [Codex handoff guide](../packages/codex/references/engineering-integration.md) or [Claude Code handoff guide](../packages/claude/references/engineering-integration.md).
