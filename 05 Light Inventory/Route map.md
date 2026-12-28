---
title: Route map
type: migration
status: active
owner: Runtime
products: ["runtime"]
source: amaru#606:packages/contracts/openapi/runtime.yaml
---

# Route map

Each route of Amaru Light and the Runtime operation that takes its place. The two
APIs are not compatible (ADR-0112): bodies, ids and errors differ. The Runtime
operations are in `packages/contracts/openapi/runtime.yaml` of `amaru`, which
prefixes them with `/v1`.

A match by purpose is not proof that every field has a place. The Console work
(E1) checks each request and answer while it moves a screen.

| Light route | Runtime operation | Path | Note |
|---|---|---|---|
| `GET /api/tickets` | `listTickets` | `GET /tickets` |  |
| `POST /api/tickets` | `claimTicket` | `POST /tickets` |  |
| `GET /api/tickets/counts` | `listTickets` | `GET /tickets` | Counts come with the list |
| `GET /api/tickets/{id}` | `getTicket` | `GET /tickets/{ticketId}` |  |
| `GET /api/tickets/{id}/events` | `listEvents` | `GET /events` |  |
| `GET /api/tickets/{id}/pending` | `listTicketFeedback` | `GET /tickets/{ticketId}/feedback` |  |
| `POST /api/tickets/{id}/unblock` | `unblockTicket` | `POST /tickets/{ticketId}/unblock` |  |
| `POST /api/tickets/{id}/guide` | `guideTicket` | `POST /tickets/{ticketId}/guidance` |  |
| `POST /api/tickets/{id}/skip-checks` | `skipTicketChecks` | `POST /tickets/{ticketId}/skip-checks` |  |
| `POST /api/tickets/{id}/publish` | `publishTicket` | `POST /tickets/{ticketId}/publish` |  |
| `POST /api/tickets/{id}/retry` | `retryTicket` | `POST /tickets/{ticketId}/retry` |  |
| `POST /api/tickets/{id}/cancel` | `cancelTicket` | `POST /tickets/{ticketId}/cancel` |  |
| `POST /api/tickets/{id}/agent` | `updateTicket` | `PATCH /tickets/{ticketId}` |  |
| `POST /api/tickets/{id}/effort` | `updateTicket` | `PATCH /tickets/{ticketId}` |  |
| `GET /api/tickets/{id}/runs` | `listExecutions` | `GET /executions` |  |
| `POST /api/tickets/{id}/runs` | `startExecution` | `POST /executions` |  |
| `DELETE /api/prs/{owner}/{name}/{number}/adopt` | `cancelTicket` | `POST /tickets/{ticketId}/cancel` | An adopted pull request is a ticket |
| `GET /api/resolve` | `resolveReference` | `POST /references/resolve` |  |
| `GET /api/runs` | `listExecutions` | `GET /executions` |  |
| `POST /api/runs` | `startExecution` | `POST /executions` |  |
| `GET /api/runs/{id}` | `getExecution` | `GET /executions/{executionId}` |  |
| `POST /api/runs/{id}/cancel` | `cancelExecution` | `POST /executions/{executionId}/cancel` |  |
| `GET /api/runs/{id}/steps/{step}` | `listStepAttempts` | `GET /executions/{executionId}/steps/{stepId}/attempts` |  |
| `POST /api/runs/{id}/steps/{step}/retry` | `retryStep` | `POST /executions/{executionId}/steps/{stepId}/retry` |  |
| `GET /api/interventions` | `listInterventions` | `GET /interventions` |  |
| `POST /api/interventions/{id}/answer` | `answerIntervention` | `POST /interventions/{interventionId}/answer` |  |
| `GET /api/workflows` | `listWorkflows` | `GET /workflows` |  |
| `POST /api/workflows` | `createWorkflow` | `POST /workflows` |  |
| `GET /api/workflows/{id}` | `getWorkflow` | `GET /workflows/{workflowId}` |  |
| `PATCH /api/workflows/{id}` | `updateWorkflow` | `PUT /workflows/{workflowId}` |  |
| `DELETE /api/workflows/{id}` | `deleteWorkflow` | `DELETE /workflows/{workflowId}` |  |
| `GET /api/workflows/{id}/versions/{v}` | `getWorkflowVersion` | `GET /workflows/{workflowId}/versions/{version}` |  |
| `POST /api/workflows/{id}/versions/{v}/publish` | `publishWorkflowVersion` | `POST /workflows/{workflowId}/versions/{version}/publish` |  |
| `PUT /api/workflows/{id}/draft` | `saveWorkflowDraft` | `PUT /workflows/{workflowId}/draft` |  |
| `POST /api/workflows/validate` | `validateWorkflowGraph` | `POST /workflow-graphs/validate` |  |
| `GET /api/projects/workflows` | `getWorkflowMappings` | `GET /projects/{projectId}/workflow-mappings` |  |
| `PUT /api/projects/workflows` | `setWorkflowMappings` | `PUT /projects/{projectId}/workflow-mappings` |  |
| `GET /api/projects/events` | `listEvents` | `GET /events` |  |
| `POST /api/projects` | `createProject` | `POST /projects` |  |
| `PUT /api/projects/{owner}/{name}` | `updateProject` | `PUT /projects/{projectId}` |  |
| `DELETE /api/projects/{owner}/{name}` | `deleteProject` | `DELETE /projects/{projectId}` |  |
| `POST /api/projects/{owner}/{name}/access` | `checkProjectAccess` | `POST /projects/{projectId}/access-check` |  |
| `POST /api/projects/agent` | `updateProject` | `PUT /projects/{projectId}` |  |
| `GET /api/settings/policy` | `getPolicy` | `GET /policy` |  |
| `PUT /api/settings/policy` | `updatePolicy` | `PUT /policy` |  |
| `GET /api/secrets` | `listSecrets` | `GET /secrets` |  |
| `PUT /api/secrets/{name}` | `setSecret` | `PUT /secrets/{secretName}` |  |
| `DELETE /api/secrets/{name}` | `deleteSecret` | `DELETE /secrets/{secretName}` |  |
| `GET /api/runtimes` | `listAgentDrivers` | `GET /agent-drivers` |  |
| `POST /api/runtimes` | `createAgentDriver` | `POST /agent-drivers` |  |
| `GET /api/runtimes/{name}` | `getAgentDriver` | `GET /agent-drivers/{driverId}` |  |
| `PUT /api/runtimes/{name}` | `updateAgentDriver` | `PUT /agent-drivers/{driverId}` |  |
| `DELETE /api/runtimes/{name}` | `deleteAgentDriver` | `DELETE /agent-drivers/{driverId}` |  |
| `GET /api/runtimes/{name}/install` | `getOperation` | `GET /operations/{operationId}` |  |
| `POST /api/runtimes/{name}/install` | `installAgentDriver` | `POST /agent-drivers/{driverId}/install` |  |
| `POST /api/runtimes/{name}/install/cancel` | `cancelOperation` | `POST /operations/{operationId}/cancel` |  |
| `POST /api/runtimes/{name}/uninstall` | `uninstallAgentDriver` | `POST /agent-drivers/{driverId}/uninstall` |  |
| `GET /api/accounts` | `listAccounts` | `GET /accounts` |  |
| `POST /api/accounts` | `createAccount` | `POST /accounts` |  |
| `GET /api/accounts/{id}` | `getAccount` | `GET /accounts/{accountId}` |  |
| `PATCH /api/accounts/{id}` | `updateAccount` | `PUT /accounts/{accountId}` |  |
| `DELETE /api/accounts/{id}` | `deleteAccount` | `DELETE /accounts/{accountId}` |  |
| `PUT /api/accounts/{id}/projects` | `updateAccount` | `PUT /accounts/{accountId}` |  |
| `GET /api/accounts/{id}/status` | `getAccount` | `GET /accounts/{accountId}` |  |
| `GET /api/accounts/{id}/login` | `getOperation` | `GET /operations/{operationId}` |  |
| `POST /api/accounts/{id}/login` | `signInAccount` | `POST /accounts/{accountId}/sign-in` |  |
| `POST /api/accounts/{id}/login/input` | `sendOperationInput` | `POST /operations/{operationId}/input` |  |
| `POST /api/accounts/{id}/login/cancel` | `cancelOperation` | `POST /operations/{operationId}/cancel` |  |
| `POST /api/accounts/{id}/logout` | `signOutAccount` | `POST /accounts/{accountId}/sign-out` |  |
| `GET /api/roles` | `listRoles` | `GET /roles` |  |
| `POST /api/roles` | `createRole` | `POST /roles` |  |
| `GET /api/roles/{id}` | `getRole` | `GET /roles/{roleId}` |  |
| `PUT /api/roles/{id}` | `updateRole` | `PUT /roles/{roleId}` |  |
| `DELETE /api/roles/{id}` | `deleteRole` | `DELETE /roles/{roleId}` |  |
| `PUT /api/roles/{id}/resources` | `updateRole` | `PUT /roles/{roleId}` |  |
| `PUT /api/roles/{id}/mcp-servers` | `updateRole` | `PUT /roles/{roleId}` |  |
| `GET /api/resources` | `listResources` | `GET /resources` |  |
| `POST /api/resources` | `createResource` | `POST /resources` |  |
| `GET /api/resources/{id}` | `getResource` | `GET /resources/{resourceId}` |  |
| `PUT /api/resources/{id}` | `updateResource` | `PUT /resources/{resourceId}` |  |
| `DELETE /api/resources/{id}` | `deleteResource` | `DELETE /resources/{resourceId}` |  |
| `GET /api/resources/{id}/versions` | `listResourceVersions` | `GET /resources/{resourceId}/versions` |  |
| `GET /api/profiles` | `listProfiles` | `GET /profiles` |  |
| `POST /api/profiles` | `createProfile` | `POST /profiles` |  |
| `GET /api/profiles/{id}` | `getProfile` | `GET /profiles/{profileId}` |  |
| `PUT /api/profiles/{id}` | `updateProfile` | `PUT /profiles/{profileId}` |  |
| `DELETE /api/profiles/{id}` | `deleteProfile` | `DELETE /profiles/{profileId}` |  |
| `GET /api/mcp-servers` | `listMcpServers` | `GET /mcp-servers` |  |
| `POST /api/mcp-servers` | `createMcpServer` | `POST /mcp-servers` |  |
| `GET /api/mcp-servers/{id}` | `getMcpServer` | `GET /mcp-servers/{serverId}` |  |
| `PUT /api/mcp-servers/{id}` | `updateMcpServer` | `PUT /mcp-servers/{serverId}` |  |
| `DELETE /api/mcp-servers/{id}` | `deleteMcpServer` | `DELETE /mcp-servers/{serverId}` |  |
| `PUT /api/mcp-servers/{id}/roles` | `updateRole` | `PUT /roles/{roleId}` |  |
| `POST /api/mcp-servers/{id}/test` | `testMcpServer` | `POST /mcp-servers/{serverId}/test` |  |
| `POST /api/mcp-test` | `testMcpServer` | `POST /mcp-servers/{serverId}/test` | Save the server switched off, then test it |
| `GET /api/mcp-catalog` | none |  | Dropped: the Console ships the short list |
| `POST /api/mcp-catalog/{key}` | `createMcpServer` | `POST /mcp-servers` | The Console fills in the entry |
| `GET /api/cron` | `listSchedules` | `GET /schedules` |  |
| `POST /api/cron` | `createSchedule` | `POST /schedules` |  |
| `GET /api/cron/{id}` | `getSchedule` | `GET /schedules/{scheduleId}` |  |
| `PUT /api/cron/{id}` | `updateSchedule` | `PUT /schedules/{scheduleId}` |  |
| `DELETE /api/cron/{id}` | `deleteSchedule` | `DELETE /schedules/{scheduleId}` |  |
| `POST /api/cron/{id}/run` | `runSchedule` | `POST /schedules/{scheduleId}/run` |  |
| `GET /api/cron/{id}/logs` | `listScheduleRuns` | `GET /schedules/{scheduleId}/runs` |  |
| `GET /api/costs` | `getUsage` | `GET /usage` |  |
| `GET /api/costs/tickets/{id}` | `getUsage` | `GET /usage` |  |
| `GET /api/worktrees` | `listWorkspaces` | `GET /workspaces` |  |
| `GET /api/worktrees/size` | `listWorkspaces` | `GET /workspaces` |  |
| `POST /api/worktrees/clean` | `cleanWorkspaces` | `POST /workspaces/clean` |  |
| `GET /api/setup` | `getSetup` | `GET /setup` |  |
| `GET /api/setup/checks` | `getDiagnostics` | `GET /diagnostics` |  |
| `GET /api/setup/repo` | `resolveReference` | `POST /references/resolve` |  |
| `POST /api/setup/complete` | `completeSetup` | `POST /setup/complete` |  |
| `GET /api/health` | `getRuntimeHealth` | `GET /health` |  |
| `GET /api/info` | `getRuntimeInfo` | `GET /info` |  |
| `GET /{*path}` | none |  | Static files, outside the API |

## Runtime operations without a Light route

- `abandonArtifactTransfer`: `DELETE /artifact-transfers/{transferId}`
- `completeArtifactTransfer`: `POST /artifact-transfers/{transferId}/complete`
- `createHostEnrollment`: `POST /hosts/enrollments`
- `createOperatorToken`: `POST /auth/tokens`
- `getArtifactTransfer`: `GET /artifact-transfers/{transferId}`
- `getExecutionWorkflow`: `GET /executions/{executionId}/workflow`
- `getHost`: `GET /hosts/{hostId}`
- `getProject`: `GET /projects/{projectId}`
- `getSession`: `GET /auth/session`
- `listHosts`: `GET /hosts`
- `listOperatorTokens`: `GET /auth/tokens`
- `listProjects`: `GET /projects`
- `listWorkflowVersions`: `GET /workflows/{workflowId}/versions`
- `openArtifactTransfer`: `POST /artifact-transfers`
- `openHostSession`: `GET /hosts/session`
- `putArtifactChunk`: `PUT /artifact-transfers/{transferId}/chunks/{offset}`
- `readArtifact`: `GET /artifact-reads/{grantId}`
- `resumeHost`: `POST /hosts/{hostId}/resume`
- `revokeHost`: `POST /hosts/{hostId}/revoke`
- `revokeOperatorToken`: `DELETE /auth/tokens/{tokenId}`
- `signIn`: `POST /auth/session`
- `signOut`: `DELETE /auth/session`
- `streamEvents`: `GET /events/stream`
- `suspendHost`: `POST /hosts/{hostId}/suspend`
