---
title: Take work from Jira
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Intake
disposition: preserve
current_owner: Amaru Light, amaru-forge
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env JIRA_TOKEN", "setting JiraSettings.comment", "setting JiraSettings.jql", "setting JiraSettings.project", "setting JiraSettings.token_env", "setting JiraSettings.url", "setting JiraSettings.user", "setting ProjectSettings.jira"]
issues: ["amaru-light#232", "amaru-light#486", "amaru-light#487"]
---

# Take work from Jira

## What it does

Reads issues from a Jira project and still ends in a GitHub pull request.

## Evidence

- [`forge/src/jira.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/jira.rs): `Jira`, `Auth`
- [`forge/src/jira/settings.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/jira/settings.rs): `JiraSettings`
- [`forge/src/jira/wiki.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/jira/wiki.rs): `from_wiki`
- [`forge/src/provider.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/provider.rs): `JiraIssues`, `IssueProvider`

## Current behavior

REST API version 2, with a token, basic sign-in or anonymous reading. A JQL query selects issues. Wiki markup becomes Markdown. A Jira that refuses comments does not stop the work.

## Rationale

Large open-source projects keep their issues in Jira. The tracker interface already separates it from pull requests.

## Dependencies

Issue tracker interface, HTTP client, prompt guard.

## Migration impact

The adapter moves behind the target tracker port. Settings keep their meaning.

## Regression plan

Port `takes_a_jira_issue_to_a_merged_pull_request`, `reads_a_public_jira_without_a_token`, `a_jira_that_refuses_comments_does_not_stop_the_work` and `a_jira_issue_is_not_derailed_by_a_github_pull_request`.

## Acceptance gate

The ported scenarios pass, and no code outside the adapter asks whether a project uses Jira.
