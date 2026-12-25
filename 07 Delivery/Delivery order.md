---
title: Delivery order
type: delivery
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Delivery order

What to build, in which order, and what may run at the same time. The [milestones](SERVICE_IMPLEMENTATION_MILESTONES.md) say what each phase must reach. Each issue has the detail and the acceptance criteria.

Generated from the backlog data on 2026-12-24. The issues are the truth for state; this page is the truth for order.

## What can start now

These depend on nothing that is not written yet:

- **R1.1** Runtime crate, process lifecycle and boundary test ([amaru-light#520](https://github.com/amaru-oss/amaru-light/issues/520))
- **R3.1** prove container execution for every way people install ([amaru-light#521](https://github.com/amaru-oss/amaru-light/issues/521))
- **P1.1** Rust workspace and lifecycle of the Platform ([amaru#607](https://github.com/amaru-oss/amaru/issues/607))
- **B3** evaluation set from finished tickets ([amaru-light#336](https://github.com/amaru-oss/amaru-light/issues/336))

R3.1 comes first of all. Its answer can change the architecture.

## Lines of work

After Contracts is tagged (C5), four lines run at the same time and meet only at the integration issues:

| Line | Issues in order | Meets others at |
|---|---|---|
| Runtime | R1, then R2 with R3, then R4 | E2, I1, I2a |
| Host | H1.1 and H1.2, then H2, then H3 | I1 |
| Platform | P1, P2, P3 | I2b |
| Brain | B1 and B3, then B2 | I4 |

R2 and R3 overlap on purpose: the execution interface (R3.2) and workspaces (R3.4) have to exist before checks and publishing (R2.9).

## Gates

| Gate | Passed when | Holds back |
|---|---|---|
| Contracts tagged | C5 closed | R1.4, P1.3, B1, H1.1 |
| Container proof | R3.1 closed with a decision | R3.2 and all that runs workloads |
| Security review | C6 closed | P3.1, I2a, and any Host outside a test |
| Durable core | R2.3 passes its kill test | R2.7, H2.1 |
| Runtime 1.0 | R4.4 closed | I1, I2a, I4, end of features in Light |
| Advice is worth it | B2 report beats the baseline | Any use of a model by default |

## The longest chain

```mermaid
flowchart LR
  M04 --> C3
  M04 --> C5
  C3 --> R1_4
  C5 --> R1_4
  R1_4 --> R1_5
  R1_5 --> R2_1
  R2_1 --> R2_2
  R2_2 --> R3_3
  R3_3 --> R3_5
  R3_4 --> R3_5
  R2_8 --> R2_9
  R3_4 --> R2_9
  R3_5 --> R3_8
  R2_9 --> R2_10
  R2_8 --> E2
  R2_9 --> E2
  R2_10 --> E2
  R3_8 --> E2
  R3_8 --> R4_1
  R2_10 --> R4_4
  R3_5 --> R4_4
  R3_8 --> R4_4
  R4_1 --> R4_4
  E2 --> R4_4
  R4_4 --> I2a
  C3 --> I2a
  I2a --> I2b
```

## All items

| Key | What | Issue | After |
|---|---|---|---|
| M01 | M0.1 | [amaru#597](https://github.com/amaru-oss/amaru/issues/597) |  |
| R1.1 | Runtime crate, process lifecycle and boundary test | [amaru-light#520](https://github.com/amaru-oss/amaru-light/issues/520) |  |
| R3.1 | prove container execution for every way people install | [amaru-light#521](https://github.com/amaru-oss/amaru-light/issues/521) |  |
| P1.1 | Rust workspace and lifecycle of the Platform | [amaru#607](https://github.com/amaru-oss/amaru/issues/607) |  |
| B3 | evaluation set from finished tickets | [amaru-light#336](https://github.com/amaru-oss/amaru-light/issues/336) |  |
| M02 | M0.2 | [amaru#598](https://github.com/amaru-oss/amaru/issues/598) | M01 |
| R1.2 | SQLx migrations and store of Runtime | [amaru#596](https://github.com/amaru-oss/amaru/issues/596) | R1.1 |
| R3.2 | one execution interface for agents and commands | [amaru-light#324](https://github.com/amaru-oss/amaru-light/issues/324) | R3.1 |
| P1.2 | SQLx migrations and store of the Platform | [amaru#595](https://github.com/amaru-oss/amaru/issues/595) | P1.1 |
| M03 | M0.3 | [amaru#599](https://github.com/amaru-oss/amaru/issues/599) | M02 |
| R1.6 | secrets encrypted at rest | [amaru-light#522](https://github.com/amaru-oss/amaru-light/issues/522) | R1.2 |
| R3.4 | prepare workspaces and take results as commits | [amaru-light#325](https://github.com/amaru-oss/amaru-light/issues/325) | R3.2 |
| C6 | Security review of enrollment, sessions and key handling | [amaru#608](https://github.com/amaru-oss/amaru/issues/608) | M03 |
| M04 | M0.4 | [amaru#600](https://github.com/amaru-oss/amaru/issues/600) | M03 |
| C1 | let WorkflowSnapshot carry a WorkflowGraph | [amaru#609](https://github.com/amaru-oss/amaru/issues/609) | M04 |
| C3 | Rust types and validator | [amaru#610](https://github.com/amaru-oss/amaru/issues/610) | M04 |
| C4 | extend the signature vector | [amaru#611](https://github.com/amaru-oss/amaru/issues/611) | M04 |
| C5 | tag the first release candidate | [amaru#612](https://github.com/amaru-oss/amaru/issues/612) | M01, M02, M03, M04 |
| C2 | fail CI on a breaking schema or API change | [amaru#613](https://github.com/amaru-oss/amaru/issues/613) | C5 |
| R1.4 | HTTP server that follows the contract | [amaru-light#523](https://github.com/amaru-oss/amaru-light/issues/523) | R1.2, C3, C5 |
| P1.3 | people, sign-in and sessions | [amaru#614](https://github.com/amaru-oss/amaru/issues/614) | P1.2, C3, C5 |
| B1 | Brain service that answers or declines | [amaru#615](https://github.com/amaru-oss/amaru/issues/615) | C3, C5 |
| R1.3 | local operator sign-in | [amaru-light#524](https://github.com/amaru-oss/amaru-light/issues/524) | R1.2, R1.4 |
| R1.5 | projects, policy and settings | [amaru-light#525](https://github.com/amaru-oss/amaru-light/issues/525) | R1.4 |
| R1.7 | workflow drafts, versions and validation | [amaru-light#526](https://github.com/amaru-oss/amaru-light/issues/526) | R1.4 |
| R1.8 | agents, roles, resources and drivers | [amaru-light#527](https://github.com/amaru-oss/amaru-light/issues/527) | R1.4, R1.6 |
| E4 | base of the Platform web client | [amaru#616](https://github.com/amaru-oss/amaru/issues/616) | P1.3, C5 |
| P1.4 | organizations, roles, Teams and scoped access | [amaru#617](https://github.com/amaru-oss/amaru/issues/617) | P1.3 |
| B2 | model providers and their measurement | [amaru#618](https://github.com/amaru-oss/amaru/issues/618) | B1, B3 |
| R1.9 | setup and diagnostics | [amaru-light#528](https://github.com/amaru-oss/amaru-light/issues/528) | R1.5 |
| R2.1 | Execution state machine and planner | [amaru-light#529](https://github.com/amaru-oss/amaru-light/issues/529) | R1.5, R1.7, R1.8 |
| R3.7 | context package and prompt guard | [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) | R1.8, R3.2 |
| P1.6 | projects, repositories and trust | [amaru#619](https://github.com/amaru-oss/amaru/issues/619) | P1.4 |
| P1.9 | record of every change of authority | [amaru#620](https://github.com/amaru-oss/amaru/issues/620) | P1.4 |
| P1.10 | settings by scope | [amaru#621](https://github.com/amaru-oss/amaru/issues/621) | P1.4 |
| P2.1 | Project journal, cursors and event stream | [amaru#622](https://github.com/amaru-oss/amaru/issues/622) | P1.4 |
| P2.5 | store artifacts and move their bytes | [amaru#623](https://github.com/amaru-oss/amaru/issues/623) | P1.4, C3 |
| R2.2 | store Assignments and Leases, with fencing | [amaru-light#326](https://github.com/amaru-oss/amaru-light/issues/326) | R2.1 |
| R2.5 | requests to people, approvals and guidance | [amaru-light#531](https://github.com/amaru-oss/amaru-light/issues/531) | R2.1 |
| R2.6 | local history and live event stream | [amaru-light#532](https://github.com/amaru-oss/amaru-light/issues/532) | R2.1 |
| P1.5 | policy, Grants and their evaluation | [amaru#624](https://github.com/amaru-oss/amaru/issues/624) | P1.4, P1.10 |
| P1.7 | Work Packages, Work Items and dependencies | [amaru#625](https://github.com/amaru-oss/amaru/issues/625) | P1.6, P2.1 |
| P2.2 | take in reports and send receipts | [amaru#626](https://github.com/amaru-oss/amaru/issues/626) | P2.1, C3 |
| R2.3 | durable timers and restart recovery | [amaru-light#533](https://github.com/amaru-oss/amaru-light/issues/533) | R2.2 |
| R2.4 | scheduler with declared capacity | [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) | R2.2 |
| R3.3 | run every Assignment in a container | [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) | R3.2, R2.2 |
| H1.2 | Runtime accepts, limits and revokes Hosts | [amaru-light#535](https://github.com/amaru-oss/amaru-light/issues/535) | R1.3, R2.2, C3 |
| E1 | Console on a generated Runtime client | [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536) | R1.3, R1.4, R2.6, C5 |
| P1.8 | Approvals bound to Evidence | [amaru#627](https://github.com/amaru-oss/amaru/issues/627) | P1.5, P1.9 |
| P2.3 | turn source events into public events, with quarantine | [amaru#628](https://github.com/amaru-oss/amaru/issues/628) | P2.2 |
| P3.1 | signing keys and trust snapshots | [amaru#629](https://github.com/amaru-oss/amaru/issues/629) | P1.5, C4, C6 |
| R2.7 | report outbox | [amaru-light#537](https://github.com/amaru-oss/amaru-light/issues/537) | R2.3, R2.6, C3 |
| R2.8 | tickets and intake | [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) | R2.4, R2.5 |
| R3.5 | agent drivers in containers, with sessions and accounts | [amaru-light#539](https://github.com/amaru-oss/amaru-light/issues/539) | R3.3, R3.4, R1.8 |
| R3.6 | give an Assignment only the secrets it names | [amaru-light#293](https://github.com/amaru-oss/amaru-light/issues/293) | R3.3, R1.6 |
| R3.9 | workload images and build caches | [amaru-light#540](https://github.com/amaru-oss/amaru-light/issues/540) | R3.3 |
| H1.1 | Host program with enrollment and session | [amaru-light#327](https://github.com/amaru-oss/amaru-light/issues/327) | C3, C5, R3.3 |
| H2.2 | move artifacts between Host and Runtime | [amaru-light#332](https://github.com/amaru-oss/amaru-light/issues/332) | H1.2 |
| E3 | Hosts in the Console | [amaru-light#333](https://github.com/amaru-oss/amaru-light/issues/333) | E1, H1.2 |
| E5 | Platform screens for governance | [amaru#630](https://github.com/amaru-oss/amaru/issues/630) | E4, P1.4, P1.5, P1.7, P1.8, P1.9 |
| P2.4 | capture and read Evidence | [amaru#631](https://github.com/amaru-oss/amaru/issues/631) | P2.3, P1.8 |
| P3.2 | enroll Runtimes and give certificates | [amaru#632](https://github.com/amaru-oss/amaru/issues/632) | P3.1 |
| P3.7 | packages, backup and upgrade of the Platform | [amaru#180](https://github.com/amaru-oss/amaru/issues/180) | P1.2, P2.5, P3.1 |
| I1a | place work by requirements | [amaru-light#330](https://github.com/amaru-oss/amaru-light/issues/330) | R2.4, H1.2 |
| R2.9 | checks, self review and publishing | [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) | R2.8, R3.4 |
| R2.12 | schedules, and analysis and plan steps | [amaru-light#542](https://github.com/amaru-oss/amaru-light/issues/542) | R2.3, R2.8 |
| R3.8 | tools through MCP, limited per Assignment | [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) | R3.5, R3.6 |
| R4.2 | backup, upgrade and restore | [amaru-light#544](https://github.com/amaru-oss/amaru-light/issues/544) | R1.2, R1.6, R2.7 |
| H2.1 | run Assignments on a remote Host | [amaru-light#328](https://github.com/amaru-oss/amaru-light/issues/328) | H1.1, H1.2, R2.3, R3.4, R3.6 |
| P3.3 | control session with Runtimes | [amaru#633](https://github.com/amaru-oss/amaru/issues/633) | P3.2, P2.2 |
| P3.5 | govern Hosts of managed Runtimes | [amaru#634](https://github.com/amaru-oss/amaru/issues/634) | P3.2 |
| R2.10 | follow up on pull request reviews | [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) | R2.9, R3.7 |
| R2.11 | branch upkeep, stacked tickets and adopted pull requests | [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) | R2.9, R2.3 |
| R4.1 | import an Amaru Light installation | [amaru-light#547](https://github.com/amaru-oss/amaru-light/issues/547) | R1.6, R2.12, R3.8, R2.6 |
| R4.3 | packages, image and release | [amaru-light#548](https://github.com/amaru-oss/amaru-light/issues/548) | R1.9, R3.9, R4.2 |
| H2.3 | keep agent sessions and accounts on their Host | [amaru-light#329](https://github.com/amaru-oss/amaru-light/issues/329) | H2.1, R3.5 |
| H3.1 | tools that exist only on a Host | [amaru-light#334](https://github.com/amaru-oss/amaru-light/issues/334) | H2.1, R3.8 |
| P3.4 | issue signed dispatches | [amaru#635](https://github.com/amaru-oss/amaru/issues/635) | P3.3, P1.6, P1.7, P1.8, P1.10, C1 |
| P3.6 | view of all Runtimes | [amaru#636](https://github.com/amaru-oss/amaru/issues/636) | P3.3, P3.5 |
| E2 | move the Console screens to Runtime | [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) | E1, R1.9, R2.8, R2.9, R2.10, R3.8 |
| E6 | Platform screens for Runtimes and Evidence | [amaru#637](https://github.com/amaru-oss/amaru/issues/637) | E4, P2.4, P2.5, P3.6 |
| R4.4 | port the 75 Light scenarios and pass the release gate | [amaru-light#550](https://github.com/amaru-oss/amaru-light/issues/550) | R2.10, R2.11, R2.12, R3.5, R3.8, R4.1, R4.3, E2 |
| I1 | prove local and remote execution together | [amaru-light#335](https://github.com/amaru-oss/amaru-light/issues/335) | H2.1, H2.2, H2.3, I1a, R4.4 |
| I2a | connect Runtime to a Platform | [amaru-light#551](https://github.com/amaru-oss/amaru-light/issues/551) | R2.7, R4.4, C3, C6, P3.3 |
| I4 | use advice in Runtime | [amaru-light#337](https://github.com/amaru-oss/amaru-light/issues/337) | R2.12, B1, R4.4 |
| I2b | prove Platform and Runtime together | [amaru#638](https://github.com/amaru-oss/amaru/issues/638) | I2a, P3.4, P2.4, P2.5, P3.5, P3.7 |

## Older issues

- `amaru` M3 to M10 were written for a Go Platform that also executes [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md). How each one is treated is in [Older issues](Older%20issues.md).
- In `amaru-light` the older issues stay open. The same page says for each if the backlog covers it, and the Runtime issues name the faults of Light that they must not repeat.
- `amaru-light` #322 and #323 asked for the design and protocol of remote execution. Contracts M0.3 and ADRs 0109 to 0133 answer them.
