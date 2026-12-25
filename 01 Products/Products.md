---
title: Products
type: index
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Products

Amaru is five products and one set of contracts. Each can be used, released and replaced by itself [0077](../03%20Decisions/0077-multi-product-ecosystem-and-authority-boundaries.md).

| Product | In one line | Needed? |
|---|---|---|
| [Runtime](Runtime.md) | Runs work: takes it in, coordinates agents and tools, verifies and delivers | Yes, and enough by itself |
| [Platform](Platform.md) | Governs work: people, projects, policy, approvals, records, many Runtimes | Only for organizations |
| [Brain](Brain.md) | Gives advice about work | Never required |
| [Environment Host](Environment%20Host.md) | Does authorized work on another machine | Only when the Runtime's machine lacks something |
| [Contracts and SDKs](Contracts%20and%20SDKs.md) | Defines what they say to each other | Yes |

The web clients are the Runtime Console, which belongs to Runtime, and the Platform's own web client. Both are clients and hold no authority.

## Who owns what

Each row has one owner. "Uses" means: reads it, or enforces it within limits the owner set.

| Concern | Owner | Uses |
|---|---|---|
| Execution, Steps, attempts, retries, timers, recovery | Runtime | Platform sees reports |
| Assignment, Lease, fencing | Runtime | Host works under them |
| Where a Step runs; which agent driver runs it | Runtime | |
| Container, limits, mounts, cleanup | Runtime on its own machine, Host on another | |
| Local projects, tickets, intake, Git and pull requests | Runtime | |
| Local operators and standalone Hosts | Runtime | |
| Organizations, people, roles, Teams | Platform | |
| Policy, Grants, Approvals | Platform | Runtime enforces them |
| Projects, Work Packages, Work Items in managed mode | Platform | Runtime executes |
| Choice of the Runtime for a dispatch | Platform | |
| Project journal, Evidence, Artifact versions | Platform | Runtime supplies facts and bytes |
| Trust in managed Runtimes and Hosts | Platform | Runtime enforces the projection |
| Estimates, relevance, completeness, suggestions | Brain | Runtime decides whether to use one |
| Model provider keys for advice | Brain | |
| Schemas, compatibility rules, fixtures | Contracts | All |

## Two modes of Runtime

| | Standalone | Managed |
|---|---|---|
| Who starts work | A local person, schedule or intake | A signed dispatch from the Platform |
| Who approves | The local operator | The Platform |
| Who trusts Hosts | The local operator | The Platform |
| What leaves the machine | Pull requests and comments | Also reports without free text [0135](../03%20Decisions/0135-runtime-reports-carry-no-text-that-a-person-or-a-model-wrote.md) |
| When the other side is away | Nothing changes | Accepted work goes on while its authority is valid; new work waits |

A credential of one mode never works in the other [0096](../03%20Decisions/0096-machine-identity-enrollment-and-proof-of-possession.md), [0110](../03%20Decisions/0110-standalone-runtime-issues-bounded-assignment-authority-to-remote-workers.md).
