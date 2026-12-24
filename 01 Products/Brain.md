---
title: Brain
type: product
status: active
owner: Brain
products: ["brain"]
---

# Brain

## Purpose

Brain answers questions that need judgment, such as how hard a task is or whether a result looks complete. Its answer is advice.

## What it does

| Capability | Milestone |
|---|---|
| Takes an `AdviceRequest`, returns `Advice` or declines | B1 |
| Estimates effort, scores relevance, suggests a role, checks completeness | B2 |
| Hides model providers and keeps their keys [0121](../03%20Decisions/0121-brain-owns-external-inference-providers.md) | B2 |
| Measures its own quality against a simple baseline | B2 |

## What it does not do

It cannot start, stop, approve, grant or change anything. It reads no store of another product. It gets only what the caller sends and has no tool to fetch more. An answer has no field that grants something.

## Interfaces

HTTP: `openapi/brain.yaml`. Runtime calls it. The Platform has no use for it in the foundation.

## Rules it must keep

1. Each answer names its sources, confidence, limits, model and expiry.
2. The caller checks every answer as untrusted input and applies its own limits.
3. Slow, absent or malformed advice changes nothing: the caller uses its default.
4. The request states what may be kept. By default Brain keeps no request content.
5. A provider is adopted only if it beats the baseline in an evaluation. That holds for JEV too.

## Done when

B1 to B3 pass, and I4 shows Runtime working the same with Brain switched off.

## Risks

- No measurement shows yet that advice improves results. Amaru Light's rules and triage agent are the baseline. If B2 does not beat them, stop there.
- Requests can contain private code. Retention and provider terms need a privacy review before B2 leaves a test installation.
