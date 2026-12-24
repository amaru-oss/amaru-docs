---
title: Container image and release
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Operations
disposition: adapt
current_owner: Amaru Light, packaging and workflows
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env AMARU_RIPWIRE_SKILLS"]
issues: ["amaru-light#71", "amaru-light#243"]
---

# Container image and release

## What it does

Ships binaries, an image and an installer.

## Evidence

- [`Containerfile`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/Containerfile)
- [`packaging/install.sh`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/packaging/install.sh)
- [`packaging/launch.sh`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/packaging/launch.sh)
- [`packaging/container-entrypoint.sh`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/packaging/container-entrypoint.sh)
- [`.github/workflows/release.yml`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/.github/workflows/release.yml)
- [`.github/workflows/image.yml`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/.github/workflows/image.yml)

## Current behavior

One image holds the daemon, Wanaku and tools for many languages. State is on a volume. Releases, nightly and early-access builds are automated.

## Rationale

A user has to be able to install the target the same easy way.

## Dependencies

All capabilities.

## Migration impact

The image gets smaller: tools move into workload images. The old image and the new product have different names and state folders, so both can be installed. Windows needs the decision of amaru-light#71.

## Regression plan

Install the last Light release, import into Runtime, and go back to Light with its untouched data.

## Acceptance gate

Install, upgrade, backup, restore and going back are each tested in CI (R4).
