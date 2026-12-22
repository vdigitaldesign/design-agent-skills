<img src="assets/design-agent-skills-hero.svg" alt="Design Agent Skills. Design work for agents. Authority for humans." width="100%">

# Design Agent Skills

[![Version: 0.2.1](https://img.shields.io/badge/version-0.2.1-00632E)](CHANGELOG.md) ![Format: Markdown](https://img.shields.io/badge/format-Markdown-f4f0e6) [![License: MIT](https://img.shields.io/badge/license-MIT-c9f24a)](LICENSE)

[Skills](#choose-a-skill) · [Install](#install) · [First task](#start-a-task) · [Workflow](#how-the-work-flows) · [Docs](#documentation)

With **Design Agent Skills (DAS)** in Codex or Claude Code, you can set priorities, compare designs, and hand approved decisions to engineering. The agent works from your product rules, design system, and evidence. You decide what changes.

<a name="additional-skills-in-codex"></a>

**[New in 0.2.1](CHANGELOG.md#021)**

In Codex, you can [test how people recover from a mistake](docs/skills.md#prototype-design-directions), [check what someone expects before tapping](docs/skills.md#assess-design-reuse), and [record when to reconsider a design choice](docs/skills.md#maintain-design-knowledge). In Claude Code, [check a build](docs/skills.md#verify-design-implementation) against the approved behavior and keep optional improvements separate.

Both clients support [design strategy](docs/skills.md#shape-design-strategy). Codex also covers [user research](docs/skills.md#investigate-user-needs), [service journeys](docs/skills.md#design-service-journeys), [stakeholder reviews](docs/skills.md#facilitate-design-decisions), and [outcome metrics](docs/skills.md#evaluate-design-outcomes).

## Why DAS exists

A support team asks for a faster callback. If customers miss calls while they’re at work, calling sooner may change nothing. Before building a new booking screen, the team needs to know which problem to solve.

A coding agent can invent missing behavior, overlook an existing component, or treat the current interface as approved. Passing engineering tests won’t tell you whether the team chose the right design.

DAS helps you spot those choices, compare alternatives, and carry the parts you approve into implementation. The [worked example](packages/codex/docs/worked-example.md) follows a fictional ticket reassignment from three options to a developer handoff.

## Choose a skill

[![Skills: 17 shared and 4 more in Codex](https://img.shields.io/badge/skills-17%20shared%20%2B%204%20in%20Codex-62d9ff)](docs/skills.md)

**Codex has 21 skills. Claude Code has 17.** Select a skill for an example and links to its instructions. If you’re unsure where to begin, try `design-router`. You can also go straight to a specialist.

[Understand](#understand-the-task) · [Review](#review-what-exists) · [Explore](#create-and-explore) · [Decide](#carry-decisions-forward) · [Deliver](#deliver-and-check)

### Understand the task

| Design task | Skill and clients |
| --- | --- |
| Find a starting point and continue with the right skills. | [`design-router`](docs/skills.md#design-router)<br>Both clients |
| Set the goal, constraints, and open questions. | [`frame-design-task`](docs/skills.md#frame-design-task)<br>Both clients |
| Decide which problem to fund. See who benefits and who waits. | [`shape-design-strategy`](docs/skills.md#shape-design-strategy)<br>Both clients |
| Check product facts, assumptions, gaps, and conflicting sources. | [`reconstruct-design-context`](docs/skills.md#reconstruct-design-context)<br>Both clients |
| Plan user research or test an interpretation of the evidence. | [`investigate-user-needs`](docs/skills.md#investigate-user-needs)<br>**Codex only** |

### Review what exists

| Design task | Skill and clients |
| --- | --- |
| Find usability, content, layout, state, and accessibility issues. | [`audit-design-surface`](docs/skills.md#audit-design-surface)<br>Both clients |
| Find gaps and inconsistencies across the design system. | [`audit-design-system`](docs/skills.md#audit-design-system)<br>Both clients |
| Decide whether to reuse, adapt, or build a component. | [`assess-design-reuse`](docs/skills.md#assess-design-reuse)<br>Both clients |

### Create and explore

| Design task | Skill and clients |
| --- | --- |
| Compare different ways to solve the problem and weigh the tradeoffs. | [`explore-design-directions`](docs/skills.md#explore-design-directions)<br>Both clients |
| Trace a service across teams and plan how to recover from a missed handoff. | [`design-service-journeys`](docs/skills.md#design-service-journeys)<br>**Codex only** |
| Define hierarchy, typography, color, imagery, and motion. | [`develop-visual-direction`](docs/skills.md#develop-visual-direction)<br>Both clients |
| Try a decision in a wireframe, mockup, or working prototype. | [`prototype-design-directions`](docs/skills.md#prototype-design-directions)<br>Both clients |

### Carry decisions forward

| Design task | Skill and clients |
| --- | --- |
| Prepare a review when stakeholders disagree. Identify who can decide. | [`facilitate-design-decisions`](docs/skills.md#facilitate-design-decisions)<br>**Codex only** |
| Record what someone approved, where it applies, and what stays open. | [`record-design-decision`](docs/skills.md#record-design-decision)<br>Both clients |
| Propose a change to tokens, components, patterns, or guidance. | [`evolve-design-system`](docs/skills.md#evolve-design-system)<br>Both clients |
| Publish the approved system revision to its authorized destination. | [`publish-design-system-canon`](docs/skills.md#publish-design-system-canon)<br>Both clients |

### Deliver and check

| Design task | Skill and clients |
| --- | --- |
| Give engineering the approved behavior, exceptions, and remaining choices. | [`write-design-contract`](docs/skills.md#write-design-contract)<br>Both clients |
| Find missing requirements or contradictions before implementation. | [`validate-design-contract`](docs/skills.md#validate-design-contract)<br>Both clients |
| Compare a working interface with its approved requirements. | [`verify-design-implementation`](docs/skills.md#verify-design-implementation)<br>Both clients |
| Choose a metric or decide whether the change helped after launch. | [`evaluate-design-outcomes`](docs/skills.md#evaluate-design-outcomes)<br>**Codex only** |
| Keep reusable decisions, sources, and exceptions easy to find. | [`maintain-design-knowledge`](docs/skills.md#maintain-design-knowledge)<br>Both clients |

See [how to invoke a skill](docs/skills.md#invoke-a-skill) or compare typical results in [Codex](packages/codex/docs/skills.md) and [Claude Code](packages/claude/docs/skills.md).

## Install

[![Codex: app and CLI](https://img.shields.io/badge/Codex-app%20%2B%20CLI-ff6846)](packages/codex/docs/codex.md) [![Claude Code](https://img.shields.io/badge/Claude-Code-f4f0e6)](packages/claude/docs/claude-code.md)

Pick one route per client. Plugins and project-local copies include the same skills for that client. If both clients share a project, prefer native plugins to avoid conflicts in the shared lock file.

Already installed DAS? Check [how to replace or restore it](docs/update.md) first.

### Codex plugin

Run in your terminal.

```sh
codex plugin marketplace add vdigitaldesign/design-agent-skills --ref v0.2.1 &&
codex plugin add design-agent-skills@design-agent-skills &&
codex plugin list
```

Open a new Codex session in your project. Select **Design Agent Skills: Design Router** or type `$design-agent-skills:design-router`. See [Codex app and CLI](packages/codex/docs/codex.md).

### Claude Code plugin

Run from your project directory.

```sh
claude plugin marketplace add 'vdigitaldesign/design-agent-skills#v0.2.1' --scope project &&
claude plugin install design-agent-skills@design-agent-skills --scope project &&
claude plugin list
```

Open a new Claude Code session and type `/design-agent-skills:design-router`. See [using Claude Code](packages/claude/docs/claude-code.md). This package supports Claude Code. Claude Desktop and Cowork are outside its scope.

### Project-local skills

Follow the [Codex](INSTALL.md#codex-project-local-skills) or [Claude Code](INSTALL.md#claude-project-local-skills) instructions. The source URL selects the instructions. The agent flag selects where they go. Keep the complete folders, including supporting files.

In a new session, use `$design-router` in Codex or `/design-router` in Claude Code.

## Start a task

Give the agent access to the files or preview you want it to inspect. State what must stay the same and where the agent can save its work.

```text
Review our checkout flow.

Read the existing screens, product rules, and design system guidance.
Show where customers can get stuck. Recommend what to change.
Keep pricing, eligibility, and payment behavior unchanged.

Save the findings in design/checkout/. Ask me to choose a direction
before you prepare a handoff there. Leave product code untouched.
```

For a review, you can stop at the findings. If you need a prototype or a handoff, ask for that result. See [task examples for Codex](packages/codex/docs/getting-started.md) and [invocation in Claude Code](packages/claude/docs/claude-code.md).

**Still deciding what to fund?** Try `shape-design-strategy` in either client.

> We can fund one change to customer support. Some customers wait too long for a callback. Others miss the call while they’re at work. Should we call sooner or let people choose a time? What would change your recommendation?

Look for a specific check. If the recommendation depends on people being free to answer, how often do they pick up an unexpected call?

## How the work flows

Start wherever the design question arises. A routine fix covered by an approved rule can go straight to a focused handoff.

| Stage | What you can take into the next conversation |
| --- | --- |
| Understand | The priority, the people affected, and the facts and assumptions behind it |
| Review | Evidence of a problem and what the existing system can already do |
| Explore | Distinct options, their consequences, and a recommendation you can challenge |
| Decide | The exact choice, who approved it, and what remains open |
| Deliver | Requirements, checks against the build, and evidence of what changed for people |

### Where your decisions fit

**Observed → Proposed → Approved → Implemented → Verified**

Seeing behavior in code tells you what exists. A recommendation or prototype shows what could change. Approval covers exactly what you agreed to. Choosing a layout leaves pricing rules untouched.

Before engineering starts, confirm the revision and what the team can implement. Carry unresolved questions and source files into the next chat. Check that the next person or agent can open them.

For a change to a token, component, pattern, or migration, distinguish a local exception from a system rule. See the workflow guides for [Codex](packages/codex/docs/how-das-works.md) and [Claude Code](packages/claude/docs/how-das-works.md).

## Scope and limitations

- **Design quality.** DAS works with your visual language. You still need product judgment, research, and tests with users.
- **Implementation.** DAS can produce prototypes and specifications. Your engineering tools handle production code and architecture. Check the running interface and the outcome after launch separately.
- **Claude Code handoffs.** Some replies have omitted required behavior or treated readiness for review as approval. Check exact copy, permissions, failure and recovery paths, and acceptance criteria against your sources. Evidence for the full handoff workflow in Claude Code remains limited.
- **Tools.** Results depend on context, settings, and available tools. Your environment supplies model access and any browser, design files, image tools, or runtime the task needs.

## Documentation

| I need to | Open |
| --- | --- |
| Set up or change an installation | [Install](INSTALL.md) · [Update or roll back](docs/update.md) · [Changelog](CHANGELOG.md) |
| Choose a skill and try it | [Examples](docs/skills.md) · [Codex](packages/codex/docs/getting-started.md) · [Claude Code](packages/claude/docs/claude-code.md) |
| Follow a decision into engineering | [Worked example](packages/codex/docs/worked-example.md) · [Codex workflow](packages/codex/docs/how-das-works.md) · [Claude Code workflow](packages/claude/docs/how-das-works.md) |
| Check client support | [Codex](packages/codex/docs/advanced-installation.md#support-and-evidence) · [Claude Code](packages/claude/SUPPORT.md) |
| Get help or propose a change | [Support](SUPPORT.md) · [Private security reports](SECURITY.md) · [Contributing](CONTRIBUTING.md) |

## Repository layout

```text
.agents/plugins/           Codex marketplace catalog
.claude-plugin/            Claude marketplace catalog
packages/codex/            Complete Codex package, skills, references, and guides
packages/claude/           Complete Claude package, skills, references, and guides
assets/                    README, plugin, and repository artwork
docs/                      Client skill links and update guidance
scripts/manage.py          Check, synchronize, and build the client packages
tests/                     Common repository maintenance checks
.github/                   Contribution forms and automated checks
```

Each package contains the original instructions, shared references, and complete skill folders for project-local installation. Keep each client’s files together. `VERSION` and `MANIFEST.json` describe the repository. Each package also has its own source and integrity records. See [contributing](CONTRIBUTING.md) for maintenance commands.

## License

[MIT](LICENSE). Copyright (c) 2026 Volodymyr Onishchenko.
