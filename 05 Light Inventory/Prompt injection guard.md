---
title: Prompt injection guard
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Safety
disposition: preserve
current_owner: Amaru Light, amaru-guard crate
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru-guard check", "setting DaemonSettings.guard", "setting GuardConfig.cache_dir", "setting GuardConfig.endpoint", "setting GuardConfig.model", "setting GuardConfig.overlap_tokens", "setting GuardConfig.source", "setting GuardConfig.threads", "setting GuardConfig.threshold_percent", "setting GuardConfig.token_env", "setting GuardConfig.window_tokens", "setting GuardSettings.command", "setting GuardSettings.config", "setting GuardSettings.enabled", "setting GuardSettings.inputs", "setting GuardSettings.on_error", "setting GuardSettings.timeout", "setting GuardSource.injection_index", "setting GuardSource.model_file", "setting GuardSource.model_sha256", "setting GuardSource.repository", "setting GuardSource.revision", "setting GuardSource.tokenizer_file", "setting GuardSource.tokenizer_sha256"]
issues: ["amaru-light#214", "amaru-light#349", "amaru-light#387", "amaru-light#455"]
---

# Prompt injection guard

## What it does

Checks text from other people with a local model before an agent reads it.

## Evidence

- [`src/guard.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/guard.rs): `Guard`, `Verdict`, `Loaded`
- [`src/lifecycle/screen.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/screen.rs): `screen_or_block`, `screen_issue`, `screen_feedback`
- [`guard/src/classify.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/guard/src/classify.rs)
- [`guard/src/download.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/guard/src/download.rs)

## Current behavior

Runs an ONNX model in the process, pinned by revision and SHA-256. A rejected issue blocks the ticket; a rejected comment is left out. Another command can take its place. It costs a few hundred MB of memory and rejects some harmless text, Amaru's own notices included.

## Rationale

A useful layer, and it works offline. It is not the security boundary: isolation and Capabilities are.

## Dependencies

Context assembly.

## Migration impact

Stays in Runtime as a filter on inputs. Amaru's own comments are recognised by author and marker.

## Regression plan

Port `the_built_in_guard_screens_issues_in_the_daemon`. Keep a set of accepted and rejected texts and report both error rates.

## Acceptance gate

Every path that puts outside text in a prompt goes through the filter; a test lists the paths.
