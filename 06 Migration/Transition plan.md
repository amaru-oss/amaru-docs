---
title: Transition plan
type: migration
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Transition plan

How people and code get from Amaru Light to the target products. It replaces the order in the older [roadmap](MIGRATION_ROADMAP.md), which stays for its reasoning. The parts of Light are in the [inventory](../05%20Light%20Inventory/Index.md).

## Approach

Runtime grows next to the Light daemon in the same repository [0137](../03%20Decisions/0137-runtime-and-host-are-built-in-the-amaru-light-repository.md). Light stays usable the whole time. A user moves once, when Runtime does everything they use. No release changes a running Light installation into something else.

## Order of releases

| Step | What a user gets | Needs |
|---|---|---|
| L | Light, with fixes and small features | Now |
| M0 | Nothing. Contracts are tagged `contracts-v1.0.0-rc.1` | The contract pull requests merged |
| R1 | A preview that starts, signs in and keeps projects and workflows. It runs no work | M0 |
| R2 | A preview that runs workflows, natively and only in tests | R1 |
| R3 | A preview that does real tickets in containers | R2 |
| R4 | **Runtime 1.0.** Light goes to fixes only | R3, the importer, all gates below |
| I1 | Work on other machines | R4, H2 |
| I2 | A Platform that manages Runtimes | R4, P3 |
| I4 | Advice from Brain | R4, B2 |
| End of Light | The daemon is removed | Two minor releases after R4 |

Platform and Brain do not wait for R4 to start. They wait for it to be integrated.

## Gates for each kind of capability

| Disposition | Before Light may lose it |
|---|---|
| Preserve | Its scenarios pass on Runtime with no change to what they expect |
| Adapt | Its scenarios pass, and each changed expectation is listed in the release notes with the reason |
| Replace | The new way covers the listed user need, has its own scenarios, and the old settings are imported or reported |
| Defer | It has an issue with an owner and a phase, and the release notes say it is missing |
| Remove | A search of the importer's test databases shows no use, or the importer says what to do instead |

A gate is passed when the note of the capability links to the test run.

## Data

Runtime has a new schema. `amaru-runtime import --from <light.db>` fills an empty Runtime from a copy.

| Light data | Import |
|---|---|
| Projects, policy, settings | Yes. Each key is imported, renamed or reported |
| Workflows and versions, label mappings | Yes, published versions and the draft |
| Roles, resources and their versions, profiles, agent choices | Yes. A runtime used directly as an agent becomes an Agent |
| Runtimes | Yes, as agent drivers. Install commands are not taken over; an image is chosen |
| Accounts | The record and, if asked, the credential directory |
| Secrets | Yes, encrypted on arrival. The names are printed, never the values |
| MCP servers | Yes, switched off until they have been tested |
| Schedules | Shell and agent jobs, as workflows with one step. `workflow` jobs are reported |
| Finished tickets, events, costs | Yes, as read-only history |
| Unfinished tickets | No. The import stops and lists them. Light finishes or cancels them first |
| Worktrees and mirrors | No. They are made again |

Rules:

1. The source must have the schema version of the last Light release. For an older one, the message names the release to run first.
2. The source is opened read-only. The user passes a copy or a stopped installation.
3. The import is one transaction and can be repeated into an empty Runtime.
4. `--dry-run` prints the same report and writes nothing.
5. After it, the counts of both sides are compared and shown.

## Settings

Light reads a YAML file and its database. The importer reads both, with Light's rule that each key has one owner. Runtime's file has only what is needed to start: state folder, address, database and container engine. An unknown key is an error, as today.

## API

The API of Light has no version and no promise. Runtime starts at `/v1` with another shape. There is no compatibility layer. The [route map](../05%20Light%20Inventory/Route%20map.md) tells script authors what to use. The Console moves screen by screen before R4, never in a mix that a user gets.

## Contracts

- Before the first tag, contracts may break. After it, only additive changes, or a new major [0025](../03%20Decisions/0025-api-and-protocol-versioning-policy.md).
- Worker v1 is never used in production and is removed when the Go code goes.
- A product states the contract release it was built with in its health answer.

## Packaging and installation

- New names: `amaru-runtime` for the program and image, its own state folder and port. Both programs can be installed together. Only one should work on a repository at a time; the importer switches intake off in the new one until the user turns it on.
- A container engine is required. Setup checks it first and explains how to get one.
- Tools for languages move from the image into workload images.
- `amaru-bot` learns to start the new image.

## Going back

| From | Back | What is lost |
|---|---|---|
| Runtime after the import | Stop it, start Light on its untouched data | Work that Runtime did. Pull requests remain; Light can adopt them |
| Runtime 1.x to 1.(x−1) | Restore the backup made by the upgrade | Work since the upgrade |
| Schema of Runtime | No downgrade migration. A newer schema is refused with a clear message | |
| Platform | Restore from backup. Runtimes then send unconfirmed reports again | Decisions since the backup must be made again |

An upgrade makes a backup before it changes the schema, and stops if it cannot.

## Keeping work going

1. Finish or cancel Light's tickets. The importer lists what is left.
2. Stop Light. Import. Look at the report.
3. Run diagnostics and one ticket in a test repository.
4. Turn on intake for one project, then for the others.

Pull requests that Light opened and that wait for review are adopted by Runtime with babysit mode, on the same branch. This path has its own scenario.

## Repositories

| Repository | Now | After R4 |
|---|---|---|
| `amaru-light` | Light; Runtime and Host grow here | `amaru-runtime` |
| `amaru` | Contracts, Go reference code | Contracts, Platform, Brain, Platform web client |
| `amaru-docs` | This vault | The same |

The Go code in `amaru/services` is deleted when P1 passes its gate and Contracts has a Rust validator, because fixtures and evidence refer to it until then [0128](../03%20Decisions/0128-the-go-platform-is-reference-material-and-its-adaptation-decisions-end.md). Further repositories are made only when a product needs its own release or team.

## Contributors to Light

People other than the owner open issues and pull requests in `amaru-light`. Until R2 passes, features are welcome there. Who adds a route, table, setting or command to Light also updates the inventory, and the [coverage check](../AGENTS.md#change-something) shows what is missing. After R2, features go to Runtime.

## Risks

| Risk | Sign | Answer |
|---|---|---|
| Two programs take all the time | Light fixes delay R milestones | Freeze features in Light earlier |
| Containers make first use too hard | People stop at setup | One command per system to install the engine; measure the time to a first pull request |
| Agent CLIs do not work well in containers | Sessions or sign-in fail | Prove all four drivers in R3 before other work there |
| Inventory gets old | Coverage check fails for a newer commit | Repeat the extraction before R4; the gate needs it |
| Import misses something | Counts differ | Dry run against copies of real databases before R4 |

## Done when

- Every capability note has passed its gate or is listed as deferred or removed in the release notes.
- Import, first ticket and going back have been tried on a copy of a real installation, by someone who did not write the importer.
- The release notes list every changed expectation.
