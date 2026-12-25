---
title: The Go Platform is reference material and its adaptation decisions end
type: adr
status: accepted
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
supersedes: ["0009", "0011", "0049", "0050", "0051", "0052", "0053", "0054", "0056", "0059", "0060"]
---

# 0128. The Go Platform is reference material and its adaptation decisions end

## Context

[ADR-0009](0009-modular-monolith-platform-with-separate-worker-role.md), [ADR-0049](0049-adapt-the-prototype-domain-and-ports-into-services-platform.md), [ADR-0050](0050-reimplement-the-prototype-stores-as-postgresql-adapters.md), [ADR-0051](0051-migrations-run-with-goose-over-an-embedded-directory-with-a-sha256-manifest.md) and [ADR-0052](0052-adapt-the-prototype-execution-manager-into-the-execution-coordinator.md) say how to build the Platform in Go from an earlier prototype, with execution inside it. [ADR-0082](0082-runtime-owns-execution-host-assignment-and-lease.md) and [ADR-0087](0087-runtime-owns-durable-execution-and-restart-recovery.md) gave execution to Runtime, [ADR-0104](0104-rust-is-the-target-language-for-amaru-backend-services.md) chose Rust, [ADR-0112](0112-greenfield-rewrites-do-not-inherit-legacy-compatibility-obligations.md) removed the duty to stay compatible and [ADR-0120](0120-use-sqlx-migrations-with-service-private-histories.md) chose SQLx. Those ADRs amended the older ones without ending them, so a reader still finds two accepted answers to "who runs a Step".

The Provider ADRs 0122 to 0126 were accepted for the Go Worker on a branch that is not merged.

## Decision

1. ADRs 0009, 0049, 0050, 0051 and 0052 are superseded by this one. So are 0011, 0053, 0054, 0056, 0059 and 0060, which say how to take prototype Go code over.
2. The Go code in `amaru/services/platform` is reference material. It gets no new features. A fix is allowed only to keep its evidence reproducible.
3. ADRs 0122 to 0126 stay as a record of what was learned about Claude Code, Codex and OpenCode. Their findings about confinement, refusal before start, usage parsing and Codex's nested sandbox are requirements input for Runtime's drivers. Their Go structure binds nobody.
4. These guarantees survive and bind the Rust products: a module boundary checked by a test, transactional state with its outbox, immutable and checksummed migrations, fenced results, no unsafe replay, and reported confinement with no silent fallback.
5. [ADR-0127](0127-audit-reasons-and-scope-for-authority-changes-in-m3.md) stays accepted. Its rule that every change of authority records a reason and a scope binds the Platform whatever its language.
6. ADRs 0058, 0061, 0062, 0066, 0067, 0068, 0072 and 0073 describe behavior and Go structure together. The behavior that a caller can see binds the Rust Platform, as far as the compact Platform is built. The Go packages, files and startup order bind nobody.

## Consequences

- One accepted owner for execution: Runtime.
- Open work on the Go Platform (M3 to M10 in `amaru`) is closed or rewritten for the target products.
- Behavior tests of the Go coordinator are worth reading before the Rust state machine is written, since they name the edge cases.

## Migration impact

No released product or data depends on the Go Platform. Nothing is converted.

## Alternatives considered

- **Leave the older ADRs accepted and amended.** Rejected: the reader has to reconstruct the answer from six documents.
- **Delete the Go code now.** Rejected: contract fixtures and evidence still refer to it. Its removal is a step of the transition plan.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.
