---
title: Decisions and development documents live in the amaru-docs vault
type: adr
status: accepted
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
related: ["0001", "0083"]
---

# 0129. Decisions and development documents live in the amaru-docs vault

## Context

Decisions about five products were kept in one code repository, and Amaru Light had its own documents. Five ADR numbers were used twice with different meanings on two branches, because a number was only unique within a branch.

## Decision

1. `amaru-oss/amaru-docs` holds every ADR, architecture note, product definition, transition and delivery plan, and the development documents of every Amaru repository.
2. Code repositories keep only what their readers or tools need in place: `README`, `CONTRIBUTING`, `SECURITY`, `LICENSE`, CLA files, agent instructions, skills, package READMEs, and files that code or CI reads.
3. Schemas, OpenAPI, Protobuf and fixtures stay in `amaru/packages/contracts` ([ADR-0083](0083-contracts-owns-cross-product-schemas-and-governance.md)). The vault explains them and never copies them.
4. ADR numbers are given out by the vault only. Its checks reject a duplicate.
5. When code makes a note wrong, the vault pull request is opened before the code pull request merges, and they link to each other.
6. Each repository carries a small skill, `amaru-kb`, that tells agents how to find and change knowledge here.

## Consequences

- Code and its documentation no longer change in one commit, so they can drift. Engineering notes name the commit they were checked against, and pull request templates ask for the vault link.
- A repository checked out alone needs the skill, or a browser, to find its documents.

## Migration impact

`docs/` leaves `amaru` and `amaru-light` in one cutover pull request each. Until that pull request merges, the repository's own `docs/` is authoritative for its content. This moves the location set by [ADR-0001](0001-record-architecture-decisions.md); its rules about status and supersession stay.

## Alternatives considered

- **Only cross-product documents in the vault.** Rejected by the product owner: development documents should not live in code repositories.
- **A documentation folder in `amaru`.** Rejected: it ties four other products to one repository's branches.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.
