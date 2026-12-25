---
title: Older issues
type: delivery
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Older issues

This page says what happens to each issue that was open before the backlog was written: first those of `amaru`, then those of [`amaru-light`](#amaru-light).

The issues of `amaru` that were open on 2026-12-24 and were written before the ecosystem was divided into products. Most ask the Go Platform to execute work, which is now the job of Runtime [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md).

Every one of the 177 open issues is in one of these lists, or belongs to the current backlog.

## Replaced and closed

Each was closed with a comment that names its successor. Reopen one if its successor misses something.

| Issue | Title | Replaced by |
|---|---|---|
| [#21](https://github.com/amaru-oss/amaru/issues/21) | WP-M4-01 Web shell and design system | E1 [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536), E4 [amaru#616](https://github.com/amaru-oss/amaru/issues/616) |
| [#22](https://github.com/amaru-oss/amaru/issues/22) | WP-M4-02 Core screens | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549), E5 [amaru#630](https://github.com/amaru-oss/amaru/issues/630) |
| [#24](https://github.com/amaru-oss/amaru/issues/24) | WP-M4-04 Checks, CI and review | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#25](https://github.com/amaru-oss/amaru/issues/25) | WP-M4-05 Forge delivery | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538), R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#26](https://github.com/amaru-oss/amaru/issues/26) | WP-M4-06 Approval inbox, diff and cost | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549), E5 [amaru#630](https://github.com/amaru-oss/amaru/issues/630) |
| [#27](https://github.com/amaru-oss/amaru/issues/27) | WP-M4-07 Packaging and MVP validation | R4.3 [amaru-light#548](https://github.com/amaru-oss/amaru-light/issues/548), R4.4 [amaru-light#550](https://github.com/amaru-oss/amaru-light/issues/550) |
| [#29](https://github.com/amaru-oss/amaru/issues/29) | E5.4 Sandbox Environment (single-level rootless containers) | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#31](https://github.com/amaru-oss/amaru/issues/31) | E5.1 Worker protocol implementation | H1.1 [amaru-light#327](https://github.com/amaru-oss/amaru-light/issues/327), H1.2 [amaru-light#535](https://github.com/amaru-oss/amaru-light/issues/535), H2.1 [amaru-light#328](https://github.com/amaru-oss/amaru-light/issues/328) |
| [#32](https://github.com/amaru-oss/amaru/issues/32) | E5.2 Environment registry and routing | H1.2 [amaru-light#535](https://github.com/amaru-oss/amaru-light/issues/535), I1a [amaru-light#330](https://github.com/amaru-oss/amaru-light/issues/330) |
| [#33](https://github.com/amaru-oss/amaru/issues/33) | E5.3 Leases and partition tests | R2.2 [amaru-light#326](https://github.com/amaru-oss/amaru-light/issues/326), H2.1 [amaru-light#328](https://github.com/amaru-oss/amaru-light/issues/328) |
| [#34](https://github.com/amaru-oss/amaru/issues/34) | E5.6 Retries, parallelism and scheduling | R2.1 [amaru-light#529](https://github.com/amaru-oss/amaru-light/issues/529), R2.3 [amaru-light#533](https://github.com/amaru-oss/amaru-light/issues/533), R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#35](https://github.com/amaru-oss/amaru/issues/35) | M5 Remote execution and execution hardening: exit validation | I1 [amaru-light#335](https://github.com/amaru-oss/amaru-light/issues/335) |
| [#43](https://github.com/amaru-oss/amaru/issues/43) | E7.1 Identity and Organizations | P1.3 [amaru#614](https://github.com/amaru-oss/amaru/issues/614), P1.4 [amaru#617](https://github.com/amaru-oss/amaru/issues/617) |
| [#45](https://github.com/amaru-oss/amaru/issues/45) | E7.3 Packaging, upgrade and restore | P3.7 [amaru#180](https://github.com/amaru-oss/amaru/issues/180) |
| [#86](https://github.com/amaru-oss/amaru/issues/86) | Migration ADR: dashboard/ → apps/web` → `packages/ui | E1 [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536), E4 [amaru#616](https://github.com/amaru-oss/amaru/issues/616) |
| [#88](https://github.com/amaru-oss/amaru/issues/88) | Migration ADR: runtime/internal/provider/github → forge port | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#89](https://github.com/amaru-oss/amaru/issues/89) | Migration ADR: runtime/internal/provider/mcp → Worker providers (MCP gateway) | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#90](https://github.com/amaru-oss/amaru/issues/90) | Migration ADR: runtime/{driver,cli_driver,podman}.go → Sandbox Environment Worker | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#93](https://github.com/amaru-oss/amaru/issues/93) | CLI-001 Web client served by the Platform | E4 [amaru#616](https://github.com/amaru-oss/amaru/issues/616) |
| [#96](https://github.com/amaru-oss/amaru/issues/96) | IAM-002 User accounts and sessions | P1.3 [amaru#614](https://github.com/amaru-oss/amaru/issues/614) |
| [#97](https://github.com/amaru-oss/amaru/issues/97) | IAM-003 Organizations and membership | P1.4 [amaru#617](https://github.com/amaru-oss/amaru/issues/617) |
| [#98](https://github.com/amaru-oss/amaru/issues/98) | API-004 Worker protocol | M03 [amaru#599](https://github.com/amaru-oss/amaru/issues/599), H2.1 [amaru-light#328](https://github.com/amaru-oss/amaru-light/issues/328) |
| [#99](https://github.com/amaru-oss/amaru/issues/99) | IAM-006 Machine identities and API tokens | P1.3 [amaru#614](https://github.com/amaru-oss/amaru/issues/614), P3.2 [amaru#632](https://github.com/amaru-oss/amaru/issues/632), H1.2 [amaru-light#535](https://github.com/amaru-oss/amaru-light/issues/535) |
| [#100](https://github.com/amaru-oss/amaru/issues/100) | ENV-002 Worker process and registration | H1.1 [amaru-light#327](https://github.com/amaru-oss/amaru-light/issues/327) |
| [#101](https://github.com/amaru-oss/amaru/issues/101) | ENV-004 Leases, heartbeats, reassignment | R2.2 [amaru-light#326](https://github.com/amaru-oss/amaru-light/issues/326), H2.1 [amaru-light#328](https://github.com/amaru-oss/amaru-light/issues/328) |
| [#102](https://github.com/amaru-oss/amaru/issues/102) | ENV-008 Container sandbox environment | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#107](https://github.com/amaru-oss/amaru/issues/107) | ADM-001 Instance health and status | R1.9 [amaru-light#528](https://github.com/amaru-oss/amaru-light/issues/528), P3.6 [amaru#636](https://github.com/amaru-oss/amaru/issues/636) |
| [#108](https://github.com/amaru-oss/amaru/issues/108) | ADM-002 User and Organization administration | E5 [amaru#630](https://github.com/amaru-oss/amaru/issues/630) |
| [#115](https://github.com/amaru-oss/amaru/issues/115) | IAM-004 Roles and permissions | P1.4 [amaru#617](https://github.com/amaru-oss/amaru/issues/617) |
| [#116](https://github.com/amaru-oss/amaru/issues/116) | AGT-005 Teams | P1.4 [amaru#617](https://github.com/amaru-oss/amaru/issues/617) |
| [#126](https://github.com/amaru-oss/amaru/issues/126) | ART-004 Artifact store port and object storage | P2.5 [amaru#623](https://github.com/amaru-oss/amaru/issues/623) |
| [#133](https://github.com/amaru-oss/amaru/issues/133) | CAP-006 MCP client provider behind a gateway | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#134](https://github.com/amaru-oss/amaru/issues/134) | CLI-002 Shared design system | E1 [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536), E4 [amaru#616](https://github.com/amaru-oss/amaru/issues/616) |
| [#136](https://github.com/amaru-oss/amaru/issues/136) | CLI-003 Live updates from the event stream | R2.6 [amaru-light#532](https://github.com/amaru-oss/amaru-light/issues/532), E1 [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536), P2.1 [amaru#622](https://github.com/amaru-oss/amaru/issues/622) |
| [#137](https://github.com/amaru-oss/amaru/issues/137) | CLI-004 Navigation and information architecture | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549), E5 [amaru#630](https://github.com/amaru-oss/amaru/issues/630) |
| [#139](https://github.com/amaru-oss/amaru/issues/139) | CLI-005 Workflow text editor with validation | R1.7 [amaru-light#526](https://github.com/amaru-oss/amaru-light/issues/526), E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#140](https://github.com/amaru-oss/amaru/issues/140) | CLI-006 Settings, providers and Policy screens | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#141](https://github.com/amaru-oss/amaru/issues/141) | CLI-007 Accessibility baseline | E1 [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536), E4 [amaru#616](https://github.com/amaru-oss/amaru/issues/616) |
| [#146](https://github.com/amaru-oss/amaru/issues/146) | ENV-003 Environment capability and health manifest | H1.1 [amaru-light#327](https://github.com/amaru-oss/amaru-light/issues/327) |
| [#147](https://github.com/amaru-oss/amaru/issues/147) | ENV-005 Capability and label routing | I1a [amaru-light#330](https://github.com/amaru-oss/amaru-light/issues/330) |
| [#148](https://github.com/amaru-oss/amaru/issues/148) | ENV-006 Project revision delivery to Workers | R3.4 [amaru-light#325](https://github.com/amaru-oss/amaru-light/issues/325), H2.1 [amaru-light#328](https://github.com/amaru-oss/amaru-light/issues/328) |
| [#149](https://github.com/amaru-oss/amaru/issues/149) | ENV-007 Artifact upload from Workers | H2.2 [amaru-light#332](https://github.com/amaru-oss/amaru-light/issues/332) |
| [#151](https://github.com/amaru-oss/amaru/issues/151) | ENV-013 Environment-hosted MCP servers | H3.1 [amaru-light#334](https://github.com/amaru-oss/amaru-light/issues/334) |
| [#159](https://github.com/amaru-oss/amaru/issues/159) | EXE-007 Scheduling queue with priorities and fairness | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#160](https://github.com/amaru-oss/amaru/issues/160) | EXE-008 Provider quota pause honoring reset time | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#161](https://github.com/amaru-oss/amaru/issues/161) | IAM-005 External identity provider (OIDC) | P1.3 [amaru#614](https://github.com/amaru-oss/amaru/issues/614) |
| [#164](https://github.com/amaru-oss/amaru/issues/164) | INT-001 GitHub forge integration | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#165](https://github.com/amaru-oss/amaru/issues/165) | INT-002 Periodic forge reconcile | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538), R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#167](https://github.com/amaru-oss/amaru/issues/167) | INT-003 GitHub issue intake | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#171](https://github.com/amaru-oss/amaru/issues/171) | OBS-002 Token and cost telemetry per Step | R3.5 [amaru-light#539](https://github.com/amaru-oss/amaru-light/issues/539) |
| [#172](https://github.com/amaru-oss/amaru/issues/172) | OBS-003 Execution timeline and logs view | R2.6 [amaru-light#532](https://github.com/amaru-oss/amaru-light/issues/532), E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#175](https://github.com/amaru-oss/amaru/issues/175) | OBS-006 Support diagnostics bundle | R1.9 [amaru-light#528](https://github.com/amaru-oss/amaru-light/issues/528) |
| [#176](https://github.com/amaru-oss/amaru/issues/176) | OPS-001 Local install on Windows, macOS, Linux | R4.3 [amaru-light#548](https://github.com/amaru-oss/amaru-light/issues/548) |
| [#179](https://github.com/amaru-oss/amaru/issues/179) | OPS-004 Compact self-hosted server | P3.7 [amaru#180](https://github.com/amaru-oss/amaru/issues/180) |
| [#181](https://github.com/amaru-oss/amaru/issues/181) | OPS-006 Upgrade with compatibility checks | P3.7 [amaru#180](https://github.com/amaru-oss/amaru/issues/180) |
| [#192](https://github.com/amaru-oss/amaru/issues/192) | PRJ-004 Linked repositories | P1.6 [amaru#619](https://github.com/amaru-oss/amaru/issues/619) |
| [#196](https://github.com/amaru-oss/amaru/issues/196) | REV-002 Approval inbox | E5 [amaru#630](https://github.com/amaru-oss/amaru/issues/630) |
| [#198](https://github.com/amaru-oss/amaru/issues/198) | VAL-001 Commit-bound Local Checks | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#199](https://github.com/amaru-oss/amaru/issues/199) | REV-004 Agent review with structured verdict | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#200](https://github.com/amaru-oss/amaru/issues/200) | REV-005 Draft pull request delivery, human merge | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#202](https://github.com/amaru-oss/amaru/issues/202) | REV-007 Separation of duties | P1.4 [amaru#617](https://github.com/amaru-oss/amaru/issues/617), P1.8 [amaru#627](https://github.com/amaru-oss/amaru/issues/627) |
| [#204](https://github.com/amaru-oss/amaru/issues/204) | SKL-004 Context budget and least-context composition | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#205](https://github.com/amaru-oss/amaru/issues/205) | VAL-002 Hosted CI observation and classification | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#207](https://github.com/amaru-oss/amaru/issues/207) | VAL-004 Sandboxed Local Checks | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541), R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#209](https://github.com/amaru-oss/amaru/issues/209) | VAL-006 Bounded CI repair loop | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541), R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#213](https://github.com/amaru-oss/amaru/issues/213) | WFL-005 Step retries with backoff | R2.3 [amaru-light#533](https://github.com/amaru-oss/amaru-light/issues/533) |
| [#214](https://github.com/amaru-oss/amaru/issues/214) | WFL-006 Parallel branches | R2.1 [amaru-light#529](https://github.com/amaru-oss/amaru-light/issues/529) |
| [#216](https://github.com/amaru-oss/amaru/issues/216) | WFL-008 Visual workflow editor | R1.7 [amaru-light#526](https://github.com/amaru-oss/amaru-light/issues/526), E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#222](https://github.com/amaru-oss/amaru/issues/222) | E5.7 Delivery efficiency (context budget, bounded CI repair) | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545), R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |

## M3, still open

Work on the Go service for these is not finished, so they stay open until the owner stops it. The last column shows where the same need is met in the new products.

| Issue | Title | Met by |
|---|---|---|
| [#16](https://github.com/amaru-oss/amaru/issues/16) | WP-M3-04 Policy, Grants and Approval | P1.5 [amaru#624](https://github.com/amaru-oss/amaru/issues/624), P1.8 [amaru#627](https://github.com/amaru-oss/amaru/issues/627) |
| [#17](https://github.com/amaru-oss/amaru/issues/17) | WP-M3-05 Providers and context assembly | R3.5 [amaru-light#539](https://github.com/amaru-oss/amaru-light/issues/539), R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#18](https://github.com/amaru-oss/amaru/issues/18) | WP-M3-06 Public API, events and local authentication | P1.3 [amaru#614](https://github.com/amaru-oss/amaru/issues/614), P2.1 [amaru#622](https://github.com/amaru-oss/amaru/issues/622) |
| [#19](https://github.com/amaru-oss/amaru/issues/19) | WP-M3-07 Worktrees, configuration scopes, evidence | R3.4 [amaru-light#325](https://github.com/amaru-oss/amaru-light/issues/325), P1.10 [amaru#621](https://github.com/amaru-oss/amaru/issues/621), P2.4 [amaru#631](https://github.com/amaru-oss/amaru/issues/631) |
| [#20](https://github.com/amaru-oss/amaru/issues/20) | M3 Platform core: exit validation | none |
| [#92](https://github.com/amaru-oss/amaru/issues/92) | IAM-001 Local Instance authentication | P1.3 [amaru#614](https://github.com/amaru-oss/amaru/issues/614) |
| [#112](https://github.com/amaru-oss/amaru/issues/112) | AGT-002 Provider preference and resolution | R1.8 [amaru-light#527](https://github.com/amaru-oss/amaru-light/issues/527) |
| [#113](https://github.com/amaru-oss/amaru/issues/113) | AGT-003 Hermetic agent runs and tool scope | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331), R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#124](https://github.com/amaru-oss/amaru/issues/124) | ART-002 Evidence bundle per Execution | P2.4 [amaru#631](https://github.com/amaru-oss/amaru/issues/631) |
| [#125](https://github.com/amaru-oss/amaru/issues/125) | ART-003 Retention and redaction | P2.4 [amaru#631](https://github.com/amaru-oss/amaru/issues/631) |
| [#127](https://github.com/amaru-oss/amaru/issues/127) | CAP-002 Built-in agent providers (Claude, Codex, OpenCode) | R3.5 [amaru-light#539](https://github.com/amaru-oss/amaru-light/issues/539) |
| [#128](https://github.com/amaru-oss/amaru/issues/128) | CAP-003 External provider protocol | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#131](https://github.com/amaru-oss/amaru/issues/131) | CAP-005 Provider health and discovery | R1.9 [amaru-light#528](https://github.com/amaru-oss/amaru-light/issues/528) |
| [#154](https://github.com/amaru-oss/amaru/issues/154) | ENV-010 Worktree isolation per Work Item | R3.4 [amaru-light#325](https://github.com/amaru-oss/amaru-light/issues/325) |
| [#163](https://github.com/amaru-oss/amaru/issues/163) | POL-007 Secrets port and backends | R1.6 [amaru-light#522](https://github.com/amaru-oss/amaru-light/issues/522) |
| [#170](https://github.com/amaru-oss/amaru/issues/170) | OBS-001 Structured logs without secrets | R2.6 [amaru-light#532](https://github.com/amaru-oss/amaru-light/issues/532) |
| [#188](https://github.com/amaru-oss/amaru/issues/188) | POL-003 Audit trail of approvals, grants and policy changes | P1.9 [amaru#620](https://github.com/amaru-oss/amaru/issues/620) |
| [#189](https://github.com/amaru-oss/amaru/issues/189) | POL-005 Workspace command sandbox | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#190](https://github.com/amaru-oss/amaru/issues/190) | POL-006 Provider confinement refusal | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#191](https://github.com/amaru-oss/amaru/issues/191) | PRJ-002 Many Projects per Instance | P1.6 [amaru#619](https://github.com/amaru-oss/amaru/issues/619) |
| [#197](https://github.com/amaru-oss/amaru/issues/197) | REV-003 Evidence-bound approvals | P1.8 [amaru#627](https://github.com/amaru-oss/amaru/issues/627) |
| [#219](https://github.com/amaru-oss/amaru/issues/219) | WRK-003 Change events for Work, Workflows, Agents | P2.1 [amaru#622](https://github.com/amaru-oss/amaru/issues/622) |
| [#533](https://github.com/amaru-oss/amaru/issues/533) | CAP-002 follow-up: report agent output and applied Confinement from agent.run attempts | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331), R3.5 [amaru-light#539](https://github.com/amaru-oss/amaru-light/issues/539) |

## Deferred

Open, and not part of the backlog. Each needs a new look at its text before somebody starts it.

| Issue | Title | Why |
|---|---|---|
| [#23](https://github.com/amaru-oss/amaru/issues/23) | WP-M4-03 Delivery loop migration | The Delivery Loop comes after the foundation. [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md) |
| [#28](https://github.com/amaru-oss/amaru/issues/28) | E5.5 UE5 + MCP pilot on a Windows VM | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#30](https://github.com/amaru-oss/amaru/issues/30) | E6.6 Adapter components | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#36](https://github.com/amaru-oss/amaru/issues/36) | E6.1 Plugin manifest schema and registry | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#37](https://github.com/amaru-oss/amaru/issues/37) | E6.2 Plugin permissions and consent | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#38](https://github.com/amaru-oss/amaru/issues/38) | E6.3 TypeScript plugin SDK | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#39](https://github.com/amaru-oss/amaru/issues/39) | E6.4 UI extension host | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#40](https://github.com/amaru-oss/amaru/issues/40) | E6.5 Logic extension host | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#41](https://github.com/amaru-oss/amaru/issues/41) | M6 Plugin platform: exit validation | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#42](https://github.com/amaru-oss/amaru/issues/42) | E7.4 Team workflows (templates, separation of duties, intake) | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#44](https://github.com/amaru-oss/amaru/issues/44) | E7.2 External PostgreSQL, NATS and S3-compatible configuration | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#46](https://github.com/amaru-oss/amaru/issues/46) | E7.5 Observability and cost attribution | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#47](https://github.com/amaru-oss/amaru/issues/47) | E7.6 Command-line client | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#49](https://github.com/amaru-oss/amaru/issues/49) | E7.8 Environment templates and provisioning | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#50](https://github.com/amaru-oss/amaru/issues/50) | E8.1 Tauri validation spike (ADR-0018) | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#51](https://github.com/amaru-oss/amaru/issues/51) | E8.2 Shared UI extraction and Desktop host | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#52](https://github.com/amaru-oss/amaru/issues/52) | E8.3 Instance and credential management | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#53](https://github.com/amaru-oss/amaru/issues/53) | E8.4 Local Platform supervision and updates | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#54](https://github.com/amaru-oss/amaru/issues/54) | E8.5 Desktop signing and release | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#55](https://github.com/amaru-oss/amaru/issues/55) | M7 Self-hosted: exit validation | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#56](https://github.com/amaru-oss/amaru/issues/56) | E9.1 Threat model and cross-tenant isolation test suite | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#57](https://github.com/amaru-oss/amaru/issues/57) | E9.2 Cloud adapters | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#58](https://github.com/amaru-oss/amaru/issues/58) | E9.4 Cloud operations and SLOs | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#59](https://github.com/amaru-oss/amaru/issues/59) | E9.3 Managed Worker pools | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#61](https://github.com/amaru-oss/amaru/issues/61) | M8 Desktop: exit validation | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#62](https://github.com/amaru-oss/amaru/issues/62) | M9 Cloud: exit validation | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#63](https://github.com/amaru-oss/amaru/issues/63) | PLG-010 Plugin registry, provenance and signing | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#64](https://github.com/amaru-oss/amaru/issues/64) | M10 Ecosystem: exit validation | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#87](https://github.com/amaru-oss/amaru/issues/87) | Migration ADR: runtime/internal/app/autoloop* → Delivery loop | The Delivery Loop comes after the foundation. [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md) |
| [#91](https://github.com/amaru-oss/amaru/issues/91) | Migration ADR: provider/{pandoc,ffmpeg} → example `worker-adapter` plugins | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#94](https://github.com/amaru-oss/amaru/issues/94) | PLG-001 Plugin package and manifest | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#95](https://github.com/amaru-oss/amaru/issues/95) | Migration ADR: runtime/internal/transport/webhook → Platform API (webhooks) | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#103](https://github.com/amaru-oss/amaru/issues/103) | Spike: interactive-session Worker and Unreal MCP coverage (A5, A8) | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#104](https://github.com/amaru-oss/amaru/issues/104) | Spike: Javy + Amaru Javy plugin toolchain and plugin-host process (A10) | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#109](https://github.com/amaru-oss/amaru/issues/109) | ADM-003 Data export and deletion | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#142](https://github.com/amaru-oss/amaru/issues/142) | CLI-009 Desktop supervision of a local Platform | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#143](https://github.com/amaru-oss/amaru/issues/143) | CLI-010 Desktop native host API | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#144](https://github.com/amaru-oss/amaru/issues/144) | CLI-011 Client updates and compatibility checks | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#150](https://github.com/amaru-oss/amaru/issues/150) | ENV-011 Interactive desktop-session tools on Workers | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#153](https://github.com/amaru-oss/amaru/issues/153) | ENV-009 Windows workstation Worker (UE5 + MCP pilot) | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#155](https://github.com/amaru-oss/amaru/issues/155) | PLG-009 Service plugins in self-hosted deployments | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#156](https://github.com/amaru-oss/amaru/issues/156) | ENV-014 Environment provisioning and lifecycle | Needs the managed Runtime and Host first. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#162](https://github.com/amaru-oss/amaru/issues/162) | IAM-007 Instance selection in clients | Desktop and a general command line are deferred. [0107](../03%20Decisions/0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) |
| [#169](https://github.com/amaru-oss/amaru/issues/169) | INT-004 Outbound webhooks | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#173](https://github.com/amaru-oss/amaru/issues/173) | OBS-004 Cost attribution per Work Item, Package, Project | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#174](https://github.com/amaru-oss/amaru/issues/174) | OBS-005 Metrics and tracing | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#182](https://github.com/amaru-oss/amaru/issues/182) | PLG-002 Permission declaration and consent | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#183](https://github.com/amaru-oss/amaru/issues/183) | PLG-005 Sandboxed TypeScript logic host | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#184](https://github.com/amaru-oss/amaru/issues/184) | PLG-006 Worker and local adapter components | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#185](https://github.com/amaru-oss/amaru/issues/185) | PLG-007 Plugin lifecycle (install, update, disable, remove) | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#186](https://github.com/amaru-oss/amaru/issues/186) | PLG-008 Plugin configuration and secrets | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#194](https://github.com/amaru-oss/amaru/issues/194) | PRJ-006 Detach and archive a Project | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#201](https://github.com/amaru-oss/amaru/issues/201) | REV-006 Change diff view | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#203](https://github.com/amaru-oss/amaru/issues/203) | SKL-003 Opt-in import of tool-native Skills | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#206](https://github.com/amaru-oss/amaru/issues/206) | VAL-003 Quality-gate policy per Work Package | The Delivery Loop comes after the foundation. [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md) |
| [#208](https://github.com/amaru-oss/amaru/issues/208) | VAL-005 Artifact Verification Runs | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#215](https://github.com/amaru-oss/amaru/issues/215) | WFL-007 Workflow templates | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#217](https://github.com/amaru-oss/amaru/issues/217) | WFL-009 Inbound webhook trigger | Later Platform work. Not needed for the first release. [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md) |
| [#220](https://github.com/amaru-oss/amaru/issues/220) | WRK-004 Supervised delivery loop | The Delivery Loop comes after the foundation. [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md) |
| [#221](https://github.com/amaru-oss/amaru/issues/221) | WRK-005 Attempt and budget accounting | The Delivery Loop comes after the foundation. [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md) |
| [#576](https://github.com/amaru-oss/amaru/issues/576) | contracts: define Delivery Loop opt-in and Platform–Runtime control protocol | The Delivery Loop comes after the foundation. [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md) |
| [#577](https://github.com/amaru-oss/amaru/issues/577) | contracts: specify per-plugin workload identity and host-function protocol | Plugins wait for their contracts. [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) |
| [#578](https://github.com/amaru-oss/amaru/issues/578) | contracts: define authorized Governance Audit read and export contract | A public read of the audit is deferred. [0115](../03%20Decisions/0115-governance-audit-remains-platform-owned-and-internal-until-read-contract.md) |

## Kept

| Issue | Title | What happens |
|---|---|---|
| [#48](https://github.com/amaru-oss/amaru/issues/48) | E7.7 Security disclosure process | Still valid as it is. It does not depend on the architecture. |
| [#105](https://github.com/amaru-oss/amaru/issues/105) | Security review: local Web authentication (ADR-0034) | Still valid. Do it when R1.3 is built. |
| [#535](https://github.com/amaru-oss/amaru/issues/535) | Architecture: Define Amaru Ecosystem Product Boundaries and Migration Strategy | Close it when #587 is merged. |
| [#575](https://github.com/amaru-oss/amaru/issues/575) | contracts: define Runtime source Event projection into Project journal and Evidence | Answered by #606. Close it when that is merged. |
| [#579](https://github.com/amaru-oss/amaru/issues/579) | architecture: reconcile ADRs against the Amaru ecosystem product model | Answered by the knowledge base. Close it when its import is merged. |
| [#580](https://github.com/amaru-oss/amaru/issues/580) | adr: reconcile legacy Platform-owned execution decisions with Runtime boundary | Answered by ADR-0128. Close it when the import is merged. |
| [#581](https://github.com/amaru-oss/amaru/issues/581) | architecture: reconcile Runtime persistence with Amaru Light standalone baseline | Answered by ADR-0108 and ADR-0120. Close it when #587 is merged. |
| [#582](https://github.com/amaru-oss/amaru/issues/582) | architecture: reconcile Rust implementation strategy, web stack, OpenAPI and event contracts | Answered by ADR-0104, 0105 and 0106. Close it when #587 is merged. |


## amaru-light

The 135 older issues of `amaru-light` stay open, except where the owner closed one. Many belong to other people, so this is a proposal for them.

Closed on 2026-12-24, with the reason on each: [#270](https://github.com/amaru-oss/amaru-light/issues/270) (split into the epics for Runtime and Environment Host), [#322](https://github.com/amaru-oss/amaru-light/issues/322) (answered by decisions) and [#323](https://github.com/amaru-oss/amaru-light/issues/323) (replaced by the shared contracts).

### Faults

A fix in Light is welcome until Runtime 1.0. The named Runtime issue lists the fault too, and needs a test that it does not come back.

| Issue | Title | Runtime issue |
|---|---|---|
| [#162](https://github.com/amaru-oss/amaru-light/issues/162) | Release the worker slot during ticket publication | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#163](https://github.com/amaru-oss/amaru-light/issues/163) | Detect dependencies from full URLs and PR bodies | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#184](https://github.com/amaru-oss/amaru-light/issues/184) | Review: surface a ticket stalled on feedback that could not be addressed | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#185](https://github.com/amaru-oss/amaru-light/issues/185) | Review: partially resolved feedback keeps the addressing guard active | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#186](https://github.com/amaru-oss/amaru-light/issues/186) | Review: find why the address step returns without running an agent (#181 root cause) | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#187](https://github.com/amaru-oss/amaru-light/issues/187) | Review: clear addressing_feedback on guidance and reopen | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#206](https://github.com/amaru-oss/amaru-light/issues/206) | Adopt: carry the original PR's review feedback into a takeover | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#207](https://github.com/amaru-oss/amaru-light/issues/207) | Adopt: a claimed issue with an open PR blocks with no way out | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#214](https://github.com/amaru-oss/amaru-light/issues/214) | Screen PR feedback through the guard before writing it to the context in guidance turns | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#228](https://github.com/amaru-oss/amaru-light/issues/228) | A relative --config path leaves tickets stuck in PREPARING | R1.1 [amaru-light#520](https://github.com/amaru-oss/amaru-light/issues/520) |
| [#232](https://github.com/amaru-oss/amaru-light/issues/232) | Adopted PR tickets in a Jira project send comments and labels to the Jira issue with the same number | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#254](https://github.com/amaru-oss/amaru-light/issues/254) | Adoption ignores PR base branch and never sets stacked_on | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#288](https://github.com/amaru-oss/amaru-light/issues/288) | cron: the API accepts type "workflow" jobs that can never run | R2.12 [amaru-light#542](https://github.com/amaru-oss/amaru-light/issues/542) |
| [#291](https://github.com/amaru-oss/amaru-light/issues/291) | Project settings: the 'Leave without saving?' dialog may be missing from the accessibility tree | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#307](https://github.com/amaru-oss/amaru-light/issues/307) | PR description shows the last turn's summary and is never updated after review rounds | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#308](https://github.com/amaru-oss/amaru-light/issues/308) | Fork mode: stop retrying amaru:working when the account cannot label issues | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#312](https://github.com/amaru-oss/amaru-light/issues/312) | Resume the agent session of a turn interrupted by a daemon restart | R2.3 [amaru-light#533](https://github.com/amaru-oss/amaru-light/issues/533) |
| [#314](https://github.com/amaru-oss/amaru-light/issues/314) | feat: act on all review feedback: offer unanswered comments again, report ignored reviewers, paginate | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#349](https://github.com/amaru-oss/amaru-light/issues/349) | Prompt guard screens Amaru's own issue comments and flags its block notice as injection | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#351](https://github.com/amaru-oss/amaru-light/issues/351) | Unblocked workflow ticket still shows 'Waiting for you · Blocked' until a worker slot is free | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#352](https://github.com/amaru-oss/amaru-light/issues/352) | Review round without a new commit re-runs every check on a commit that already passed | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#354](https://github.com/amaru-oss/amaru-light/issues/354) | Web: a failed turn shows 'true' as its detail, and ticket titles show raw backticks | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#357](https://github.com/amaru-oss/amaru-light/issues/357) | Web: review feedback shows raw HTML instead of rendering or hiding it | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#368](https://github.com/amaru-oss/amaru-light/issues/368) | A ticket keeps working after its pull request merged: runs a turn, pushes and tries to open a second pull request | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#384](https://github.com/amaru-oss/amaru-light/issues/384) | Failed scope turns make Amaru delete needed files from the branch, and checks still pass with them left untracked | R3.4 [amaru-light#325](https://github.com/amaru-oss/amaru-light/issues/325) |
| [#385](https://github.com/amaru-oss/amaru-light/issues/385) | A ticket in error backoff ignores new reviews and comments, and the page does not say it is waiting | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#386](https://github.com/amaru-oss/amaru-light/issues/386) | Waiting-for-slot message lists queued tickets as slot holders | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#387](https://github.com/amaru-oss/amaru-light/issues/387) | Prompt guard rejects ordinary reviews from the project's own reviewer, and the direction is silently lost to the agent | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#393](https://github.com/amaru-oss/amaru-light/issues/393) | Detect a merge or close while a ticket's job is running, and act on it | R2.3 [amaru-light#533](https://github.com/amaru-oss/amaru-light/issues/533) |
| [#417](https://github.com/amaru-oss/amaru-light/issues/417) | Runtimes: the page cannot edit a stored runtime's environment, and six AgentSettings fields have no API | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#446](https://github.com/amaru-oss/amaru-light/issues/446) | An issue left open by a merged "Refs" pull request is claimed again, and the work is done twice | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#447](https://github.com/amaru-oss/amaru-light/issues/447) | A turn that changes nothing still runs all checks and tries to publish an empty pull request | R2.9 [amaru-light#541](https://github.com/amaru-oss/amaru-light/issues/541) |
| [#449](https://github.com/amaru-oss/amaru-light/issues/449) | Web: a ticket blocked on an existing PR offers no babysit/takeover choice on its page | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#452](https://github.com/amaru-oss/amaru-light/issues/452) | A ticket waiting for a worker slot shows PREPARING, so queued work looks like it is running | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#453](https://github.com/amaru-oss/amaru-light/issues/453) | Bot with read-only access fails every label and review-request call; detect the permission once and say what to grant | R1.9 [amaru-light#528](https://github.com/amaru-oss/amaru-light/issues/528) |
| [#455](https://github.com/amaru-oss/amaru-light/issues/455) | Guard flags Amaru's own "stopped working" notices as prompt injection on most tickets | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#462](https://github.com/amaru-oss/amaru-light/issues/462) | With a backlog, ageing makes queued tickets outrank checks: every ticket implements before any is checked | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#479](https://github.com/amaru-oss/amaru-light/issues/479) | Stacked ticket stays on the parent's branch after the parent is squash-merged; the PR conflicts and the ticket loops | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#513](https://github.com/amaru-oss/amaru-light/issues/513) | Readiness reports Vertex and Bedrock Claude runtimes as signed in without cloud credentials | R1.9 [amaru-light#528](https://github.com/amaru-oss/amaru-light/issues/528) |
| [#516](https://github.com/amaru-oss/amaru-light/issues/516) | A bot's placeholder summary comment (CodeRabbit 'review in progress') triggers a full ADDRESSING_REVIEW round | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |

### Covered by the backlog

| Issue | Title | Covered by |
|---|---|---|
| [#101](https://github.com/amaru-oss/amaru-light/issues/101) | SSE event stream | R2.6 [amaru-light#532](https://github.com/amaru-oss/amaru-light/issues/532) |
| [#102](https://github.com/amaru-oss/amaru-light/issues/102) | Manual action trigger API | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |
| [#166](https://github.com/amaru-oss/amaru-light/issues/166) | Screenshot bot for pull requests with UI changes | R4.4 [amaru-light#550](https://github.com/amaru-oss/amaru-light/issues/550) |
| [#205](https://github.com/amaru-oss/amaru-light/issues/205) | Adopt: decide what an adopted ticket with no mode does | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#243](https://github.com/amaru-oss/amaru-light/issues/243) | Nightly live integration run against real GitHub and agents | R4.4 [amaru-light#550](https://github.com/amaru-oss/amaru-light/issues/550) |
| [#244](https://github.com/amaru-oss/amaru-light/issues/244) | Babysit: keep a contributor's commits pushed while the bot works on their PR | R2.11 [amaru-light#546](https://github.com/amaru-oss/amaru-light/issues/546) |
| [#269](https://github.com/amaru-oss/amaru-light/issues/269) | Move runtimes, projects and policy out of YAML into the store; keep YAML for bootstrap only | R1.5 [amaru-light#525](https://github.com/amaru-oss/amaru-light/issues/525) |
| [#274](https://github.com/amaru-oss/amaru-light/issues/274) | Project environments: give each project its own toolchain instead of one image for every project | R3.9 [amaru-light#540](https://github.com/amaru-oss/amaru-light/issues/540) |
| [#278](https://github.com/amaru-oss/amaru-light/issues/278) | test: make simhub refuse replies to replies like GitHub, and pin the follow-up scenario's premise | R4.4 [amaru-light#550](https://github.com/amaru-oss/amaru-light/issues/550) |
| [#287](https://github.com/amaru-oss/amaru-light/issues/287) | Web: replace API polling with a WebSocket that pushes change notices | E1 [amaru-light#536](https://github.com/amaru-oss/amaru-light/issues/536) |
| [#309](https://github.com/amaru-oss/amaru-light/issues/309) | Fix-CI: re-run failed CI jobs once before spending an agent turn | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#310](https://github.com/amaru-oss/amaru-light/issues/310) | Let an agent report an environment problem instead of changing the daemon's environment | R3.3 [amaru-light#331](https://github.com/amaru-oss/amaru-light/issues/331) |
| [#311](https://github.com/amaru-oss/amaru-light/issues/311) | Worker slot order: human feedback and near-done tickets wait behind fresh implementations | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#313](https://github.com/amaru-oss/amaru-light/issues/313) | Handle agent usage limits: keep the session, don't burn review rounds, wait for the reset | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#317](https://github.com/amaru-oss/amaru-light/issues/317) | MCP servers: limit a server to projects and to chosen tools | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#318](https://github.com/amaru-oss/amaru-light/issues/318) | Agents: keep MCP servers that Amaru did not assign out of a turn | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#319](https://github.com/amaru-oss/amaru-light/issues/319) | MCP servers: require a server and check that it answers before a turn | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#320](https://github.com/amaru-oss/amaru-light/issues/320) | MCP servers: identify tool calls in the timeline and settle how their output is treated | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#353](https://github.com/amaru-oss/amaru-light/issues/353) | Let a project ignore bot notices, such as CodeRabbit's rate limit, instead of spending a review round | R2.10 [amaru-light#545](https://github.com/amaru-oss/amaru-light/issues/545) |
| [#371](https://github.com/amaru-oss/amaru-light/issues/371) | Wanaku: discovery credentials for MCP servers that need a secret header | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#381](https://github.com/amaru-oss/amaru-light/issues/381) | Web page: show which build is running, not only the version | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#392](https://github.com/amaru-oss/amaru-light/issues/392) | Serve worker slots by step, put local checks back in them, take discussions out, and allow up to 4 | R2.4 [amaru-light#534](https://github.com/amaru-oss/amaru-light/issues/534) |
| [#407](https://github.com/amaru-oss/amaru-light/issues/407) | Verify OpenCode device sign-in with --standalone on devlab | R3.5 [amaru-light#539](https://github.com/amaru-oss/amaru-light/issues/539) |
| [#409](https://github.com/amaru-oss/amaru-light/issues/409) | Epic: Make effective execution context explicit and composable | R1.8 [amaru-light#527](https://github.com/amaru-oss/amaru-light/issues/527), R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#411](https://github.com/amaru-oss/amaru-light/issues/411) | Engine: Resolve and record effective context for every agent turn | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#412](https://github.com/amaru-oss/amaru-light/issues/412) | Engine: Enforce per-step Resource and MCP narrowing | R3.8 [amaru-light#543](https://github.com/amaru-oss/amaru-light/issues/543) |
| [#413](https://github.com/amaru-oss/amaru-light/issues/413) | UI: Configure and inspect role-aware workflow Agent steps | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#414](https://github.com/amaru-oss/amaru-light/issues/414) | Docs: Explain the execution-context model and migration path | R1.8 [amaru-light#527](https://github.com/amaru-oss/amaru-light/issues/527) |
| [#415](https://github.com/amaru-oss/amaru-light/issues/415) | Design: Define effective execution context and resolution precedence | R1.8 [amaru-light#527](https://github.com/amaru-oss/amaru-light/issues/527) |
| [#416](https://github.com/amaru-oss/amaru-light/issues/416) | Schema: Add optional execution-context bindings to Agent steps | R1.7 [amaru-light#526](https://github.com/amaru-oss/amaru-light/issues/526) |
| [#431](https://github.com/amaru-oss/amaru-light/issues/431) | architecture: disambiguate Amaru Runtime from agent CLI runtimes | E2 [amaru-light#549](https://github.com/amaru-oss/amaru-light/issues/549) |
| [#432](https://github.com/amaru-oss/amaru-light/issues/432) | docs(architecture): define standalone and Platform-managed Runtime modes | R1.1 [amaru-light#520](https://github.com/amaru-oss/amaru-light/issues/520), I2a [amaru-light#551](https://github.com/amaru-oss/amaru-light/issues/551) |
| [#435](https://github.com/amaru-oss/amaru-light/issues/435) | Cleanup: free the build output of worktrees kept for review, without deleting them | R3.9 [amaru-light#540](https://github.com/amaru-oss/amaru-light/issues/540) |
| [#448](https://github.com/amaru-oss/amaru-light/issues/448) | Checks: share dependency build caches across a project's worktrees, and treat check timeouts separately | R3.9 [amaru-light#540](https://github.com/amaru-oss/amaru-light/issues/540) |
| [#486](https://github.com/amaru-oss/amaru-light/issues/486) | Ask the ticket's Subject, not its key, whether to screen an issue again | R3.7 [amaru-light#530](https://github.com/amaru-oss/amaru-light/issues/530) |
| [#487](https://github.com/amaru-oss/amaru-light/issues/487) | Move how a pull request names its issue next to each issue provider | R2.8 [amaru-light#538](https://github.com/amaru-oss/amaru-light/issues/538) |

### After Runtime 1.0

New features. Runtime does not need them to replace Light.

| Issue | Title | Theme |
|---|---|---|
| [#71](https://github.com/amaru-oss/amaru-light/issues/71) | Spike: Windows support for Amaru Light (native, WSL2, or not supported) | R4.3 only says what Windows can do through Podman |
| [#75](https://github.com/amaru-oss/amaru-light/issues/75) | Epic: Interactive Plan Review — Collaborative Human-Agent Document Review | Plan review |
| [#81](https://github.com/amaru-oss/amaru-light/issues/81) | Enhancement plan: signal dispatch, PR actions, and UI APIs | More actions on pull requests |
| [#95](https://github.com/amaru-oss/amaru-light/issues/95) | Refactor issue intake as implement dispatch action | More actions on pull requests |
| [#97](https://github.com/amaru-oss/amaru-light/issues/97) | Review pull requests: a Review workflow that follows a PR round after round | More actions on pull requests |
| [#98](https://github.com/amaru-oss/amaru-light/issues/98) | Backport action | More actions on pull requests |
| [#99](https://github.com/amaru-oss/amaru-light/issues/99) | Fix-CI standalone action | More actions on pull requests |
| [#100](https://github.com/amaru-oss/amaru-light/issues/100) | Issue and PR browsing API | More actions on pull requests |
| [#135](https://github.com/amaru-oss/amaru-light/issues/135) | Discussions: chat with the LLM about a project topic | Discussions stay as Light has them |
| [#161](https://github.com/amaru-oss/amaru-light/issues/161) | Render issue/PR descriptions as markdown in hover tooltips | Small screen change |
| [#249](https://github.com/amaru-oss/amaru-light/issues/249) | Epic: Introduce a Semantic Decision Layer in Amaru Light | Advice. I4 brings effort only |
| [#253](https://github.com/amaru-oss/amaru-light/issues/253) | feat: contributor workflow with fork-first promotion | Workflow for contributors |
| [#271](https://github.com/amaru-oss/amaru-light/issues/271) | Epic: Remote MCP tool access for agents (Unreal, ComfyUI, Blender, Unity…) | Remote tools. R3.8 and H3.1 give the base |
| [#294](https://github.com/amaru-oss/amaru-light/issues/294) | Core: introduce notification lifecycle and event classification | Notifications |
| [#295](https://github.com/amaru-oss/amaru-light/issues/295) | Web: add a global notification center | Notifications |
| [#296](https://github.com/amaru-oss/amaru-light/issues/296) | Web: add contextual real-time feedback and toast notifications | Notifications |
| [#297](https://github.com/amaru-oss/amaru-light/issues/297) | Web: add a real-time activity feed | Notifications |
| [#298](https://github.com/amaru-oss/amaru-light/issues/298) | Epic: HTTP requests as workflow steps | HTTP request step |
| [#299](https://github.com/amaru-oss/amaru-light/issues/299) | Core: outbound HTTP client with a destination policy | HTTP request step |
| [#300](https://github.com/amaru-oss/amaru-light/issues/300) | Workflows: HTTP Request step | HTTP request step |
| [#301](https://github.com/amaru-oss/amaru-light/issues/301) | Workflows: retries and idempotency keys for the HTTP Request step | HTTP request step |
| [#302](https://github.com/amaru-oss/amaru-light/issues/302) | Web: HTTP Request step in the workflow designer and run monitor | HTTP request step |
| [#303](https://github.com/amaru-oss/amaru-light/issues/303) | Epic: Plugin system and extensibility architecture | Plugins |
| [#304](https://github.com/amaru-oss/amaru-light/issues/304) | Plugins: manifest, store and lifecycle | Plugins |
| [#305](https://github.com/amaru-oss/amaru-light/issues/305) | Workflows: plugin step with a pinned version | Plugins |
| [#306](https://github.com/amaru-oss/amaru-light/issues/306) | Web: plugins page and plugin steps in the workflow designer | Plugins |
| [#315](https://github.com/amaru-oss/amaru-light/issues/315) | Plugins: investigate how MCP tool schemas map to plugin step fields | Plugins |
| [#316](https://github.com/amaru-oss/amaru-light/issues/316) | Plugins: investigate the first event list and its delivery guarantees | Plugins |
| [#321](https://github.com/amaru-oss/amaru-light/issues/321) | Docs: set up a remote MCP server safely, with Unreal on Windows as the example | Guide for a remote tool. Follows H3.1 |
| [#339](https://github.com/amaru-oss/amaru-light/issues/339) | Semantic decisions: record decisions and reuse them while their inputs are unchanged | Advice. Detail for I4: reuse of answers and figures |
| [#340](https://github.com/amaru-oss/amaru-light/issues/340) | Semantic decisions: estimate effort and adapt a turn within fixed bounds | Advice. Detail for I4: categories and limits |
| [#341](https://github.com/amaru-oss/amaru-light/issues/341) | Semantic decisions: score optional context by relevance | Advice, after a measured benefit |
| [#342](https://github.com/amaru-oss/amaru-light/issues/342) | Semantic decisions: suggest a role and capabilities among the enabled ones | Advice, after a measured benefit |
| [#343](https://github.com/amaru-oss/amaru-light/issues/343) | Semantic decisions: flag results that look incomplete | Advice, after a measured benefit |
| [#344](https://github.com/amaru-oss/amaru-light/issues/344) | Workflows: keep an agent's plan as a versioned document for approval | Plan review |
| [#345](https://github.com/amaru-oss/amaru-light/issues/345) | Workflows: send a reviewed plan back to the agent and ask again | Plan review |
| [#346](https://github.com/amaru-oss/amaru-light/issues/346) | Web: read a plan as a document, with its version history | Plan review |
| [#347](https://github.com/amaru-oss/amaru-light/issues/347) | Web: edit a plan, comment on it and request changes | Plan review |
| [#355](https://github.com/amaru-oss/amaru-light/issues/355) | Epic: Support multiple authentication strategies | More ways to sign in. R1.3 brings one |
| [#360](https://github.com/amaru-oss/amaru-light/issues/360) | Dispatch rules: adopt pull requests when an event matches a rule | Rules for events |
| [#361](https://github.com/amaru-oss/amaru-light/issues/361) | CEL conditions on dispatch rules | Rules for events |
| [#366](https://github.com/amaru-oss/amaru-light/issues/366) | Wanaku: show its tools, resources, prompts, forwards and audit log in Amaru, and run the headless server | More of the tool gateway |
| [#396](https://github.com/amaru-oss/amaru-light/issues/396) | Let several Amaru installations share a repository without working on the same issue twice | Several installations on one repository |
| [#410](https://github.com/amaru-oss/amaru-light/issues/410) | Workflow: Add a restart-safe Call Workflow node | Call one workflow from another |
| [#437](https://github.com/amaru-oss/amaru-light/issues/437) | List all profiles in one place: a flat Profiles view under Agents | Small screen change |
| [#468](https://github.com/amaru-oss/amaru-light/issues/468) | feat: a plan phase with effort triage before implementation | Effort before the plan. Follows R2.12 |
| [#510](https://github.com/amaru-oss/amaru-light/issues/510) | feat: adaptive self review | Self review that adapts |

### Only for Light, or not work

| Issue | Title | Kind |
|---|---|---|
| [#245](https://github.com/amaru-oss/amaru-light/issues/245) | Design: claim dialog states for babysit and takeover | Design file |
| [#292](https://github.com/amaru-oss/amaru-light/issues/292) | Design: sync the MCP server form in Pencil with #286's review fixes | Design file |
| [#370](https://github.com/amaru-oss/amaru-light/issues/370) | Design: sync the Wanaku link, gateway badges and gateway card in Pencil | Design file |
| [#374](https://github.com/amaru-oss/amaru-light/issues/374) | design: add the OpenCode endpoint fields to amaru-light.pen | Design file |
| [#403](https://github.com/amaru-oss/amaru-light/issues/403) | Design: show the Work select of a tickets_from project in amaru-light.pen | Design file |
| [#427](https://github.com/amaru-oss/amaru-light/issues/427) | AMARU FUTURE: Join the Discussion | Announcement, not work |
| [#430](https://github.com/amaru-oss/amaru-light/issues/430) | design: sync workflow condition edge editor with CEL mode | Design file |
| [#434](https://github.com/amaru-oss/amaru-light/issues/434) | EPIC: Amaru Runtime standalone implementation and evolution | Epic of the Runtime backlog |
| [#445](https://github.com/amaru-oss/amaru-light/issues/445) | Runtime R0: complete source-grounded Light capability and migration inventory | Inventory. Closed when the vault import is merged |
| [#461](https://github.com/amaru-oss/amaru-light/issues/461) | Design: sync the "Merged branches" switch and project-card row in Pencil | Design file |
| [#473](https://github.com/amaru-oss/amaru-light/issues/473) | Design: sync the implement step fields of the workflow designer in Pencil | Design file |
| [#518](https://github.com/amaru-oss/amaru-light/issues/518) | Design: sync the build commit, code in titles and shortened feedback in Pencil | Design file |
