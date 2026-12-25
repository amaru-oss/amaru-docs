---
title: Provider accounts and sign-in
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agents
disposition: preserve
current_owner: Amaru Light, login and agents modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env BOB_API_KEY", "route DELETE /api/accounts/{id}", "route GET /api/accounts", "route GET /api/accounts/{id}", "route GET /api/accounts/{id}/login", "route GET /api/accounts/{id}/status", "route PATCH /api/accounts/{id}", "route POST /api/accounts", "route POST /api/accounts/{id}/login", "route POST /api/accounts/{id}/login/cancel", "route POST /api/accounts/{id}/login/input", "route POST /api/accounts/{id}/logout", "route PUT /api/accounts/{id}/projects", "setting AgentSettings.login", "setting AgentSettings.login_status", "setting AgentSettings.login_with_key", "setting AgentSettings.logout", "setting ProjectSettings.own_accounts_only", "table account_projects", "table accounts"]
issues: ["amaru-light#329", "amaru-light#355", "amaru-light#407", "amaru-light#513"]
---

# Provider accounts and sign-in

## What it does

Signs agent CLIs in from the page, keeps several accounts apart and limits them to projects.

## Evidence

- [`src/login.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/login.rs): `Logins`, `SignIns`, `readiness`
- [`src/agents.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agents.rs): `Account`, `account_dir`
- [`src/lifecycle/resolve.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/resolve.rs): `account_refusal`, `use_account`

## Current behavior

Runs the CLI's own sign-in and passes the code back. Each account has its own directory. A project can refuse accounts that are open to every project. A default sign-in belongs to the runtime's name, not to the login itself.

## Rationale

Keeps private and work subscriptions apart.

## Dependencies

Agent CLI drivers, web page.

## Migration impact

The account directory becomes a credential that is mounted only into Assignments of an allowed account. Directories can be moved, not converted. A signed-in account stays on its Host.

## Regression plan

Port `a_refused_account_blocks_the_ticket_before_any_turn`. Add: a workload cannot see another account's directory.

## Acceptance gate

An Assignment sees one account at most.
