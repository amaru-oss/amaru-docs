---
title: Environment Host
type: product
status: active
owner: Environment Host
products: ["host"]
---

# Environment Host

## Purpose

A Host does authorized work on a machine that has what the Runtime's machine lacks: another operating system, a GPU, a GUI application or a device.

## What it does

| Capability | Milestone |
|---|---|
| Enrolls once and proves its identity on each connection [0096](../03%20Decisions/0096-machine-identity-enrollment-and-proof-of-possession.md), [0130](../03%20Decisions/0130-machines-enroll-against-a-pinned-authority-and-use-short-lived-certificates.md) | H1 |
| Says what the machine can do | H1 |
| Runs an Assignment in a container, with limits [0109](../03%20Decisions/0109-runtime-standalone-and-podman-first-environment-workers.md) | H2 |
| Renews the Lease, reports events, returns the result and artifacts | H2 |
| Survives lost connections and cleans up after itself | H3 |

## What it does not do

It has no queue, schedule or workflow. It never contacts the Platform. It takes no Assignment that is not addressed to it and does not extend its own authority: what it says about its abilities is information, not permission.

## Interfaces

WebSocket client to one Runtime, `amaru.worker.v2`. HTTPS client for artifacts, with a credential for one transfer. It has no API of its own [0133](../03%20Decisions/0133-each-product-has-its-own-http-contract-and-the-host-has-none.md).

## Rules it must keep

1. It checks every repeated identity, the audience, the expiry and the digests before it starts.
2. When the Lease ends it stops the workload, and only then forgets the secrets.
3. It refuses an Assignment whose isolation it cannot provide. It does not run it natively instead.
4. The workload sees no engine socket, no other workspace and no Host credential.
5. The same code executes containers for the local Runtime and for a Host.

## Done when

H1 to H3 pass, and I1 shows the same workflow with the same result on both.

## Risks

- A Windows Host has no design for containers with a GUI. The Unreal pilot (amaru #28, #153) needs an approved native exception or another isolation. Decide with a prototype before H2 promises Windows.
- An agent account signed in on a Host stays there. Work with that account cannot move.
