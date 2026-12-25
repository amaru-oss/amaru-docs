---
title: Architecture Decisions
type: index
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
source: amaru@511de5295c202ebe12028f729f0bb59748f6c912:docs/architecture/DECISIONS.md
---

# Architecture Decisions

Amaru records significant decisions as Architecture Decision Records (ADRs) in this folder. This file is the convention; the [index](Index.md) is generated. The convention itself is [ADR-0001](0001-record-architecture-decisions.md).

## Convention

- **File:** `NNNN-lowercase-title.md`, numbered sequentially, never renumbered or reused. Create it with `scripts/new.py adr "Title"`.
- **Frontmatter** (single-line `key: value` pairs, checked by `scripts/validate.py`):
  - `title`: the decision, as a short phrase
  - `status`: one of the statuses below
  - `date`: `YYYY-MM-DD` of the last status change
  - `deciders`: who approved it — **required when `accepted`**
  - optional: `supersedes`, `superseded_by` and `amended_by` (JSON lists of ADR numbers)
- **Statuses:**
  | Status | Meaning |
  |---|---|
  | `proposed` | Written and recommended; not approved. Nothing may be built *only* on its authority. |
  | `under-investigation` | Evidence is being gathered (spike, research). |
  | `accepted` | Approved by a named human decider. Recorded where and when. |
  | `rejected` | Considered and declined; kept for the record. |
  | `superseded` | Replaced by a later ADR (`superseded_by`). |
  | `deprecated` | No longer applies, not replaced. |
- **Acceptance rule:** an ADR becomes `accepted` only with an explicit, recorded human approval (who, when, where). An agent never marks its own proposal accepted. Asking for an investigation is not approval of its outcome.
- **Change rule:** an accepted ADR is not edited in substance; write a new ADR that supersedes it. Typos and links may be fixed.
- **Index:** run `scripts/index.py` after you add an ADR or change its metadata. CI fails when the index is out of date.
- **Scope:** significant, hard-to-reverse choices (boundaries, contracts, dependencies on infrastructure, security model, licensing). Unresolved questions live in [OPEN_QUESTIONS](OPEN_QUESTIONS.md) until there is enough evidence for an ADR. Procedure: the `adr-authoring` Skill (`.agents/skills/adr-authoring/SKILL.md`).

## Index

The index is generated: [Decision index](Index.md).

| [0064](0064-project-discovery-settings-live-in-platform-state.md) | Store Project discovery settings in Platform state | superseded | 2026-11-12 |

| [0065](0065-tool-native-skill-discovery-remains-m7.md) | Keep tool-native Skill discovery and import in M7 | accepted | 2026-11-12 |

| [0066](0066-platform-owned-active-project-clone.md) | Persist the active Project clone in Platform state | accepted | 2026-11-12 |

| [0067](0067-public-project-inspection-and-error-mapping.md) | Define public Project inspection and failure mapping | accepted | 2026-11-13 |

| [0068](0068-platform-process-readiness-and-bounded-shutdown.md) | Gate Platform process readiness and bound shutdown with one lifecycle owner | accepted | 2026-11-13 |

| [0070](0070-project-scoped-work-command-contract.md) | Define Project-scoped Work ownership, keys, reopening and command concurrency | accepted | 2026-11-14 |
| [0072](0072-compact-linux-discovery-uses-one-per-user-state-directory.md) | Resolve compact Linux discovery from one per-user state directory | accepted | 2026-11-20 |
| [0073](0073-serve-the-compact-platform-from-one-composition-root.md) | Serve the compact Platform with amaru serve from one composition root | accepted | 2026-11-30 |
| [0074](0074-project-change-events-for-work-workflows-and-agents.md) | Record Work, Workflow and Agent changes as typed Events in the Project journal | accepted | 2026-11-30 |
| [0075](0075-serve-the-project-event-stream-over-websocket.md) | Serve the Project event stream over WebSocket from the committed journal | accepted | 2026-11-30 |
| [0076](0076-map-work-workflow-links-delivery-loop-and-dependency-regression.md) | Map Work Workflow links, the delivery-loop policy and dependency regression for the first Work API | accepted | 2026-12-01 |

| [0069](0069-durable-evidence-capture-and-authorized-bundle-reads.md) | Durable Evidence capture and authorized bundle reads | accepted | 2026-11-13 |
| [0071](0071-project-scoped-evidence-read-contract.md) | Project-scoped Evidence reads use a bounded metadata envelope | accepted | 2026-12-01 |
| [0077](0077-multi-product-ecosystem-and-authority-boundaries.md) | Amaru is a multi-product ecosystem with explicit authority boundaries | accepted | 2026-12-19 |
| [0078](0078-platform-issued-bounded-authorization-context.md) | Runtime enforces bounded authorization context issued by Platform | accepted | 2026-12-19 |
| [0079](0079-runtime-result-handoff-to-platform-evidence-and-project-journal.md) | Runtime hands execution results to Platform through an idempotent outbox | accepted | 2026-12-19 |
| [0080](0080-platform-owns-approval-decisions-runtime-owns-execution-gates.md) | Platform owns Approval decisions; Runtime owns execution gates | accepted | 2026-12-19 |
| [0081](0081-platform-project-work-ownership-and-runtime-workflow-snapshots.md) | Platform owns Project/Work authority; Runtime pins Workflow revisions | accepted | 2026-12-19 |
| [0082](0082-runtime-owns-execution-host-assignment-and-lease.md) | Runtime owns Execution Host coordination, Assignments and Leases | accepted | 2026-12-19 |
| [0083](0083-contracts-owns-cross-product-schemas-and-governance.md) | Contracts owns cross-product schemas, compatibility and release governance | accepted | 2026-12-19 |
| [0084](0084-rust-platform-modular-monolith-and-dependency-boundaries.md) | Rust Platform is a modular monolith with explicit domain and adapter boundaries | accepted | 2026-12-19 |
| [0085](0085-platform-governs-delivery-loop-runtime-owns-orchestration.md) | Platform governs the supervised Delivery Loop; Runtime owns orchestration | accepted | 2026-12-19 |
| [0086](0086-platform-governs-audit-runtime-owns-operational-events.md) | Platform owns governance audit; Runtime owns operational event facts | accepted | 2026-12-19 |
| [0087](0087-runtime-owns-durable-execution-and-restart-recovery.md) | Runtime owns durable Execution state and restart recovery | accepted | 2026-12-19 |
| [0088](0088-nats-remains-platform-infrastructure-runtime-owns-host-delivery.md) | NATS remains Platform infrastructure; Runtime owns Host delivery | accepted | 2026-12-19 |
| [0089](0089-platform-governs-plugins-runtime-executes-non-ui-components.md) | Platform governs plugin packages; Runtime executes non-UI components | accepted | 2026-12-19 |
| [0090](0090-platform-resolves-configuration-runtime-pins-execution-snapshots.md) | Platform resolves configuration; Runtime pins immutable execution snapshots | accepted | 2026-12-19 |
| [0091](0091-cross-product-contracts-use-explicit-versioned-envelopes.md) | Cross-product contracts use explicit trust, dispatch, report and receipt envelopes | accepted | 2026-12-19 |
| [0092](0092-platform-authorization-contexts-use-ed25519-and-revocable-records.md) | Platform authorization contexts use short-lived Ed25519 signatures and revocable records | accepted | 2026-12-19 |
| [0093](0093-platform-work-dispatch-binds-immutable-execution-inputs.md) | Platform Execution Dispatch binds immutable inputs and is signed, scoped and revocable | accepted | 2026-12-19 |
| [0094](0094-worker-v2-carries-scoped-assignment-authority.md) | Worker v2 carries canonical Project scope and attenuated Assignment authority | accepted | 2026-12-20 |
| [0095](0095-platform-owns-runtime-registration-and-versioned-trust-projections.md) | Platform owns Runtime registration and distributes versioned trust projections | accepted | 2026-12-19 |
| [0096](0096-machine-identity-enrollment-and-proof-of-possession.md) | Machine identities enroll with one-time proof of possession and separate key lifecycles | accepted | 2026-12-20 |
| [0097](0097-execution-dispatch-is-the-sole-platform-runtime-authority.md) | Execution Dispatch is the sole Platform-to-Runtime execution authority envelope | accepted | 2026-12-20 |
| [0098](0098-platform-project-journal-ingests-runtime-facts.md) | Platform Project journal ingests Runtime facts without sharing Execution transactions | accepted | 2026-12-20 |
| [0099](0099-evidence-reads-use-platform-captured-runtime-snapshots.md) | Evidence reads use Platform-captured Runtime snapshots, not live cross-product joins | accepted | 2026-12-20 |
| [0100](0100-runtime-result-report-streams-are-partitioned-per-execution.md) | Runtime result-report streams are partitioned per Execution | accepted | 2026-12-20 |
| [0101](0101-platform-selects-a-stable-runtime-audience-before-dispatch.md) | Platform selects a stable Runtime audience before issuing Execution Dispatch | accepted | 2026-12-20 |
| [0102](0102-experience-hosts-ui-plugin-components-with-scoped-platform-authority.md) | Experience hosts UI plugin components with scoped Platform authority | accepted | 2026-12-20 |
| [0103](0103-plugin-supervisor-and-plugin-instance-identities-are-distinct.md) | Plugin supervisor and plugin instance identities are distinct | accepted | 2026-12-20 |
| [0104](0104-rust-is-the-target-language-for-amaru-backend-services.md) | Rust is the target implementation language for Amaru backend services | accepted | 2026-12-21 |
| [0105](0105-openapi-is-the-canonical-contract-for-http-apis.md) | OpenAPI is the canonical contract for Amaru HTTP APIs | accepted | 2026-12-20 |
| [0106](0106-event-integration-is-broker-neutral-and-outbox-backed.md) | Ecosystem event integration is broker-neutral and backed by durable producer state | accepted | 2026-12-20 |
| [0107](0107-desktop-and-general-purpose-cli-surfaces-are-deferred.md) | Desktop and general-purpose CLI clients are deferred product surfaces | accepted | 2026-12-21 |
| [0108](0108-runtime-supports-first-class-sqlite-and-optional-postgresql.md) | Runtime keeps SQLite first-class and supports PostgreSQL as an option | accepted | 2026-12-20 |
| [0109](0109-runtime-standalone-and-podman-first-environment-workers.md) | Runtime remains standalone; Podman-first execution and optional remote Workers do not require Platform. Partially amends ADR-0095 and ADR-0094 for standalone Worker trust/Assignment authority. | accepted | 2026-12-20 |
| [0110](0110-standalone-runtime-issues-bounded-assignment-authority-to-remote-workers.md) | Standalone Runtime issues bounded Assignment authority to remote Workers | accepted | 2026-12-21 |
| [0111](0111-evidence-uses-a-dedicated-redacted-execution-projection.md) | Evidence uses a dedicated redacted Execution projection | accepted | 2026-12-21 |
| [0112](0112-greenfield-rewrites-do-not-inherit-legacy-compatibility-obligations.md) | Greenfield rewrites do not inherit legacy compatibility obligations | accepted | 2026-12-20 |
| [0113](0113-platform-runtime-transport-uses-outbound-mutual-tls-grpc.md) | Platform Runtime integration uses outbound mutual TLS gRPC | accepted | 2026-12-21 |
| [0114](0114-runtime-source-events-use-an-allowlisted-platform-projection.md) | Runtime source Events use an allowlisted Platform projection | accepted | 2026-12-21 |
| [0115](0115-governance-audit-remains-platform-owned-and-internal-until-read-contract.md) | Governance Audit remains Platform-owned and internal until its read contract is approved | accepted | 2026-12-21 |
| [0116](0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md) | Plugin execution is gated by versioned host authority contracts | accepted | 2026-12-21 |
| [0117](0117-delivery-loop-is-a-post-foundation-runtime-capability.md) | Delivery Loop is a post-foundation capability with Platform governance and Runtime control | accepted | 2026-12-21 |
| [0118](0118-authored-binary-assets-remain-outside-the-initial-artifact-lifecycle.md) | Authored binary assets remain outside the initial generated Artifact lifecycle | accepted | 2026-12-21 |
| [0119](0119-work-owner-remains-display-only-until-principal-assignment.md) | WorkOwner remains display-only; principal-linked assignment is deferred | accepted | 2026-12-20 |
| [0120](0120-use-sqlx-migrations-with-service-private-histories.md) | Platform and Runtime use SQLx migrations with service-private histories | accepted | 2026-12-20 |
| [0121](0121-brain-owns-external-inference-providers.md) | Brain owns external inference providers; Runtime consumes advisory decisions | accepted | 2026-12-20 |

ADRs 0002–0005 and 0008–0039 were accepted by the product owner on 2026-10-25 in the planning session that closed every question in [OPEN_QUESTIONS](OPEN_QUESTIONS.md). Where the owner delegated a question ("you can decide"), the ADR's Approval section says so. ADRs 0040–0043 were accepted the same day under the owner's delegation in a second planning pass that closed the residual questions Q23–Q54; they supersede 0020, 0019, 0014 and 0027 respectively, which stay in the log as `superseded`. ADRs 0044 and 0045 were drafted by an agent from the WP-M1-02 spike and accepted by the product owner on 2026-10-26.

## ADR backlog

[ADR-0047](0047-migrate-the-prototype-protocol-into-packages-contracts.md) (migration of the prototype `protocol/`) was accepted on 2026-10-26. Expected future ADRs are the remaining **migration ADRs**, one per prototype component (M3–M4), each naming the baseline commit of [ADR-0032](0032-migration-baseline-is-a-pinned-commit.md), and **superseding ADRs** if a validation check in the [validation register](OPEN_QUESTIONS.md#validation-register) fails. Implementation work that follows from the accepted ADRs is tracked in the [ROADMAP](../90%20Reference/Go%20Platform/ROADMAP.md).

## Relationship to the prototype ADRs

The earlier internal implementation has its own ADR-001…029 (two files numbered 009). They govern that codebase and are **not** Amaru decisions. They are evidence: an Amaru ADR that keeps, changes or drops a prototype decision cites it.

ART-002 #124 on #19 follows [accepted ADR-0069](0069-durable-evidence-capture-and-authorized-bundle-reads.md), explicitly approved by Ricardo Lüders in the repository task conversation on 2026-11-13 (America/Sao_Paulo). Approval covers Platform-owned durable capture, atomic completion/Usage/outbox before acknowledgement, scoped authorization, consistent metadata reads with separate blob availability, and Usage-first M3 sequencing. It does not approve a new public wire contract, implementation, unrelated proposals or milestone changes. #124/#19 and unmet acceptance criteria remain open; [Q71](OPEN_QUESTIONS.md#q71-durable-evidence-capture-and-authorized-bundle-reads) is closed as a decision only. The ADR records the owner's exact instruction and local article page citations. ADR-0059–0068 are allocated on the #18 API integration branch and are absent from this base; 0069 was selected across fetched origin refs, not just this directory.

Numbering check for ADR-0070 (2026-11-14): fetched origin and inspected all available M3 integration refs and main histories. ADR-0069 is already accepted on #19 at `b9662a8` ([canonical file](https://github.com/rluders/amaru/blob/b9662a8/docs/architecture/adr/0069-durable-evidence-capture-and-authorized-bundle-reads.md)); it is absent from this #18 base. No 0070 or higher was found before this draft. Reserve 0070 here; do not duplicate or renumber 0069. The index lists files present on this branch, so no dangling 0069 row is added. On integration with #19/main, retain both canonical ADR files and both matching rows; reconcile additive index text if Git reports a conflict.
