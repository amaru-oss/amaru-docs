---
title: Runtime reports carry no text that a person or a model wrote
type: adr
status: accepted
owner: Contracts
products: ["contracts", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
---

# 0135. Runtime reports carry no text that a person or a model wrote

## Context

[ADR-0111](0111-evidence-uses-a-dedicated-redacted-execution-projection.md) keeps prompts and answers out of Evidence, and [ADR-0114](0114-runtime-source-events-use-an-allowlisted-platform-projection.md) asks for closed source Events. The result report still embedded the public Execution document, which can hold inputs, answers and review text, and its events had an open `data` object. Redaction by search cannot find a secret nobody knows about.

## Decision

1. A report contains ids, enums, counts, digests, times, sizes and media types. It has no field for free text.
2. The report uses its own Execution snapshot (`report/ExecutionReportSnapshot.json`). It also maps each `stepExecutionId` to one public `stepId`.
3. A failure crosses as a code from a closed list. The error text stays in Runtime. The Platform shows a fixed sentence per code.
4. An artifact name is a file name, never a path.
5. Runtime checks each event against the closed schema *before* it writes the outbox. What fails is a defect in Runtime: it is recorded locally and not sent.
6. A person who needs the text opens the Runtime Console, with Runtime's own sign-in.

## Consequences

- The Platform cannot show an agent's answer or a log. Artifacts are the way to share content, and a person or workflow decides which are produced.
- A new fact needs a schema change. That is intended.
- File names of artifacts and ids chosen by users can still hold something private. The length limits and the pattern reduce this; they do not remove it.

## Migration impact

`ExecutionEvidence.metadata.execution` and `ExecutionResultReport` change in a breaking way before their first release.

## Alternatives considered

- **Keep text and redact it.** Rejected: it fails open.
- **Send text encrypted for the Project's readers.** Not now: it needs key management that no one asked for yet.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.
