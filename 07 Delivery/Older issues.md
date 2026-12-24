---
title: Older issues
type: delivery
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Older issues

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
