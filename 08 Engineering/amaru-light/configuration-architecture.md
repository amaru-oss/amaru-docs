---
title: Configuration architecture
type: engineering
status: active
owner: Runtime
products: ["runtime"]
source: amaru-light@82ae7508c3eaf7cca619052cbed4627bbf73dc99:docs/configuration-architecture.md
---

# Configuration architecture

Who owns each setting, where it is stored and how a change reaches the
running daemon. For the components around it, see
[architecture.md](architecture.md).

The design began as a proposal, "Configuration Architecture Review &
Installation Wizard Proposal", and is implemented. The proposal and the
state of the code before it are in the history of this file; this page
describes the code as it is.

## Layers

| Layer | Needed for | Settings |
| --- | --- | --- |
| Start the daemon | Open the database, bind the port | The config path, `state_dir`, `web.*` |
| Initialize Amaru | Have something to work on | At least one ready runtime, GitHub access, at least one project |
| Operate Amaru | Run tickets | Projects, runtimes, profiles, workflows, the policy |
| Lifecycle-managed by users | Change over time | Everything in "Operate" except infrastructure |

A daemon with no projects and no runtimes starts, and the web page's setup
helps with the rest. The scheduler has nothing to run until a project and a
signed-in runtime exist.

## Where a setting lives

| Kind | Examples | Owner |
| --- | --- | --- |
| Bootstrap | `state_dir`, `web.enabled`, `web.listen`, `github_host`, the config path | The optional daemon file and the environment: `AMARU_CONFIG`, `AMARU_STATE_DIR`, `AMARU_LISTEN`, `AMARU_GITHUB_HOST`; environment over file over default |
| Gateway | `wanaku.enabled`, `wanaku.api_url`, `wanaku.mcp_url`, `wanaku.ui_port`, `wanaku.ui_url`, `wanaku.namespace` | The daemon file and the environment: `AMARU_WANAKU` (set by the container's entrypoint, `0` turns Wanaku off) `AMARU_WANAKU_UI_PORT` and `AMARU_WANAKU_UI_URL`; environment over file over default (off) |
| Infrastructure | `gh`, `guard.command`, `guard.config`, `prompts/` | The daemon file, or the image's defaults |
| Application | Projects (repository, intake, checks, review, Jira, fork), runtimes, `guard` inputs | The database: the web page, or `amaru config apply` |
| Operational | `poll_interval`, `max_parallel`, timeouts, retention, `guard.on_error`, fix rounds | The database: the policy and the projects |
| Defaults | `base_branch`, `branch_prefix`, timeouts, a runtime's install and uninstall commands | Code defaults in `src/settings.rs`; a setting overrides them, and the setup prefills `base_branch` from the repository's default branch |
| Secrets | The GitHub token, the Jira token, a runtime's secret variables, the web token | The environment or the secrets table; write only, never returned by an API |
| Agent credentials | `<state>/accounts/<id>` | The agent CLI's own files; never in the database or an API |

Roles, resources, profiles, accounts, workflows and their assignment
live in the database too, and are edited on the web page. Which projects an account may run on is stored with it
(`account_projects`); a project's `own_accounts_only` is a project setting.

Without `-c` or `AMARU_CONFIG`, the daemon reads `./amaru.yaml` when it
exists and otherwise starts empty. `AMARU_STATE_DIR`, `AMARU_LISTEN` and
`AMARU_GITHUB_HOST` override the file. The container image starts with no file at all, with its
state in `/data` and the page on `0.0.0.0:8765`.

## Composition

Settings have one owner each, never a field-level merge.

- The daemon file is optional and holds only what the daemon needs to start.
- Runtimes, projects, the policy and secrets are stored in SQLite (the tables
  `runtimes`, `projects`, `settings` and `secrets`). Runtimes and projects have
  ids. What is referenced or filtered on has its own column; groups such as
  `intake`, `checks` and `review` are typed JSON columns.
- References are foreign keys (migration 16, `src/db/migrate/references.rs`): a
  project's `agent` and `review.reviewer_agent` are profiles, a runtime's
  `instructions` is a resource, and accounts are limited to projects by id. A
  runtime's name given as a project's agent stands for that runtime's plain
  profile. Tickets, workflow steps, `effort` and `pr_review.agents` may still
  name a runtime, and a rename rewrites those names. A rename is refused while
  a job may still start a turn on the runtime.
- `Settings::compose` (`src/settings/stored.rs`) lays the stored settings on the
  daemon file's. A stored entry that does not hold is left out and reported in
  `sources.problems`.
- The same serde types and checks take input from the page and from
  `amaru config apply`, so there is one validator.
- Stored values are JSON, upgraded by migrations (`src/db/migrate.rs`, counted
  by `PRAGMA user_version`) in the way the stored workflow JSON is.

## Files of an earlier version

For one release, a daemon file may still declare runtimes (`agents`),
`projects` and policy keys (`src/settings/declared.rs`). They move into the
database at the first start (`src/configure/adopt.rs`):

- The first time, the file replaces a copy stored from the web page. The file
  was in force until then and the copy was ignored, so the upgrade changes no
  setting in force, such as the prompt guard. The problems say what was replaced.
- After that the database wins. An entry that the file declares differently is
  reported, and one deleted on the page does not come back.
- The log and a banner name what to remove from the file. An entry that could
  not be taken is not among them, and the problems say why.

The next release refuses these keys and removes the adoption (steps 3 and 4 of
the migration in amaru-light#269).

An earlier version does not start on a database that this one has opened: copy
`amaru.db` before the upgrade.

## Export and apply

`amaru config export` writes the runtimes, the projects, the profiles they name
and the policy as one YAML document, and `amaru config apply [--dry-run]` takes
it (`src/configure/transfer.rs`).

- An export has no secrets: a runtime's variables have no values, accounts are
  named by id, and the projects they are limited to are left out.
- An apply is one transaction. It creates and changes what the document names,
  and deletes nothing. A running daemon takes the change on `SIGHUP` or at its
  next start.
- An account that may not run on a project is a warning, not an error: limiting
  one needs the project to be there. The project's tickets block until its
  accounts are set on the page.
- The container applies `/config/amaru-config.yaml` at each start, when there is
  one, so what it names wins over a change on the page. A file that cannot be
  applied stops the start.

## Live changes

`Live` (`src/live.rs`) holds the current services snapshot behind an
`RwLock<Arc<Services>>`.

- A change from the page is validated, committed in one transaction, and
  then rebuilds the snapshot (`src/configure.rs`).
- The scheduler and every request take the current snapshot. A job keeps the
  snapshot it started with, so one turn never sees a mixed configuration.
- `SIGHUP` reads the daemon file and the stored settings again, also after
  `amaru config apply`. `state_dir`
  and `web.listen` keep their values until a restart.

## Secrets

- Values are stored in plaintext in the SQLite file, which is created
  `0600`, inside the state directory. That is the same boundary as the
  agent CLIs' credential directories. There is no crypto dependency.
- The API lists names and whether each is set (`GET /api/secrets`), and sets
  or clears one (`PUT` and `DELETE /api/secrets/{name}`). No endpoint returns
  a value.
- Secrets are environment variables given to every child process
  (`process::share_env`). A variable in the daemon's own environment wins.
  The agents of a pull request review go without the daemon's own tokens (see
  "Reviewing other people's pull requests" in architecture.md).
  Reserved names (`PATH`, `HOME`, `AMARU_*` and the like) are refused.
- The GitHub token may be stored as the secret `GH_TOKEN`. `gh auth login` on
  the host keeps working with no secret.
- A daemon listening beyond loopback without `AMARU_WEB_TOKEN` generates a
  token at its first start, keeps it in `<state>/web-token` (`0600`) and logs
  where it is (`src/web/token.rs`).

## Setup

The setup on the web page checks the machine, stores the bot's GitHub token,
installs and signs in a runtime, adds the first project and sets the
policy. Each step is a normal write to the store.

| Endpoint | Does |
| --- | --- |
| `GET /api/setup` | The setup state |
| `GET /api/setup/checks` | The `amaru doctor` checks (`src/diagnostics.rs`) |
| `POST /api/setup/complete` | Marks the setup done |
| `GET /api/setup/repo?name=` | Reads a repository to prefill a project |

The state is the key `setup` in the `settings` table: `completed_at` and
`how` (`finished`, `skipped` or `existing`). A daemon that already has
projects when it starts is marked `existing`.

Other endpoints for settings: `GET|PUT /api/settings/policy`, answering
`{effective, stored}`; `POST /api/projects`; and
`GET|POST /api/runtimes`. `PUT /api/settings/policy` changes only the keys it
names, and `null` gives a key its default again. `PUT /api/runtimes/{name}` keeps what
it does not name; `command` and `args` only while the driver stays the same. `env` changes only the variables it names, and
`null` removes one; `setup` replaces all steps. No answer has the value of a
variable, only the names, so the page changes one without seeing the others.
The commands that install the CLI and sign it in are set with
`amaru config apply` only.

## Decisions

- **The database owns runtimes, projects and the policy.** Settings as code go
  through `amaru config apply`; nothing on the page is read only because of a
  file.
- **`max_parallel`** stays capped at 4 (`MAX_PARALLEL`).
- **The guard** is on by default. A guard that cannot start no longer stops
  the daemon: it warns, and tickets that need screening block as `on_error`
  says.
- **Every project setting** has an editor on the page.
- **One shared web token.** There are no user accounts or roles.

## Deferred

- `GET /api/runtimes/detect`.
- A `setup_version` banner for decisions a new release adds.
- Retiring the per-project `review.self` in favour of workflows.
