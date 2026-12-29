---
title: Architecture of amaru-runtime
type: engineering
status: active
owner: Runtime
products: ["runtime"]
source: amaru-light@2caa418e1fef57011ba386f44f86e68fd4bc6b53:runtime
---

# Architecture of amaru-runtime

The program `amaru-runtime` is the crate `runtime/` of `amaru-light` ([0137](../../03%20Decisions/0137-runtime-and-host-are-built-in-the-amaru-light-repository.md)). What it will do is in [Runtime](../../01%20Products/Runtime.md). This note says what is built.

Today it starts, lets its operator sign in, keeps secrets, projects, the policy, workflows, roles, resources, agent drivers, accounts and profiles, installs agent CLIs, signs their accounts in, and stops. It has the state machine of an Execution, but nothing starts one yet, so it does no work. It is not released.

## Modules

| Module | Job |
|---|---|
| `domain` | What Runtime is about. No I/O, no framework, no other module |
| `store` | What it keeps: the state folder with its lock, the database, the secrets sealed in it, the projects, the policy, the workflows, the roles, the resources, the agent drivers, the accounts and the profiles, the operations, the Executions, how the first setup ended, the commands it did, and who may act for the operator |
| `graph` | A workflow graph of the contract, and what it means |
| `api` | The HTTP API of `openapi/runtime.yaml` |
| `scheduler` | The tasks of the process, and how they end |
| `adapters` | The log, the programs that operations run, the checks of the machine, GitHub and the issue trackers, and the system's signals. The container engine comes here |
| `settings` | The settings file |
| `compose` | The only place that builds the others and connects them |

`runtime/tests/boundary.rs` checks two borders:

- It compiles `domain` without the rest of the crate, so an import of another module does not compile. It also looks for the names of I/O modules and of the crate's dependencies in it. `domain` may use two crates: `chrono`, and `amaru-workflow`, which does no I/O.
- It follows `Cargo.lock` from `amaru-runtime` and fails when it reaches `amaru-light`.

That `store`, `api`, `scheduler` and `adapters` do not use each other is a rule for reviewers. No test checks it.

## Start and stop

1. Read the settings file. An unknown key is an error. A relative `state_dir` starts at the file's folder and becomes absolute.
2. Lock the state folder. A second process on it ends with an error. The system releases the lock when the process ends, also after a kill.
3. Open the database and apply the migrations. A schema of a newer version, or a migration that was changed after it was applied, ends the start.
4. Read the key of the secrets, and finish a change of the key that was interrupted. A missing or wrong key ends the start.
5. Add the built-in workflows, or publish a new version of those that this build changed.
6. End the operations that the last stop cut off, as failed.
7. Listen, 127.0.0.1:8775 by default. Amaru Light and its Wanaku use 8765 and 8080.
8. Show a code to sign in with in the log, when nobody ever signed in.
9. On SIGTERM or Ctrl-C, take no new connections and finish the running requests, for at most 8 seconds. `podman stop` kills after 10. The programs of operations end at the same time. Then close the database, for at most one second: a statement that waits in PostgreSQL does not hold up the stop. An open transaction is undone, but a single statement that waits for a lock can still take effect later, as after a kill. At the very end Runtime waits half a second for what cannot be cancelled, such as the lookup of a host name.

## Settings

`examples/amaru-runtime.yaml` has every key with its default: `state_dir`, `listen`, `names` (what a browser may reach it by, besides `localhost` and IP addresses), `database` (`sqlite` or `postgres`) and `engine` (`auto`, `podman` or `docker`, not used yet). Everything else is a record in the store.

## Database

| | SQLite | PostgreSQL |
|---|---|---|
| Where | `runtime.db` in the state folder, for its owner only | The address in `AMARU_RUNTIME_DATABASE_URL`. It has to exist |
| Connections | One writes, others only read. Write-ahead log, full sync | A pool |
| Two starts at once | The lock of the state folder decides. SQLx takes none | An advisory lock of SQLx |

- The migrations are in `runtime/migrations/sqlite` and `runtime/migrations/postgres`, with the same numbers and names. An applied file never changes: a correction is a new migration ([0120](../../03%20Decisions/0120-use-sqlx-migrations-with-service-private-histories.md)).
- Each migration runs in one transaction with its entry in the history, so a kill leaves the old or the new schema.
- `StoreError` names a busy database, a full disk, a newer schema and a changed migration.
- The daemon's `rusqlite` and Runtime's `sqlx` have to link the same `libsqlite3-sys`. Both are left out of Dependabot and move together by hand.
- Two Runtimes with different state folders can open one PostgreSQL database. Nothing stops them from working on it together yet.

## Secrets

The table `secrets` has a name, the id of a key, the sealed value and a time. The value is sealed with AES-256-GCM from `ring`, with a random nonce, and bound to its name: a value moved to another name does not open.

- **The key** is 32 random bytes in `secret.key` in the state folder, or in the file that `AMARU_RUNTIME_KEY_FILE` names. The first start makes it. A file that others can read is refused.
- **A missing or wrong key** ends the start with an error that says what to do, and changes nothing. When the key is lost, `amaru-runtime secrets forget-all --yes` deletes the secrets.
- **A change of the key**, `amaru-runtime secrets change-key`, needs a stopped Runtime. It first opens every record, and changes nothing when one is damaged. Then it writes the new key next to the old one, seals every record again in one transaction, and then removes the old key from the file. After an interruption at any point the next start finishes it.
- **Backups.** A copy of the database alone gives no value away. A copy of the whole state folder has the key too, unless `AMARU_RUNTIME_KEY_FILE` puts it elsewhere. After a change of the key, older copies of the database still need the old key.

- **The API** lists, sets and deletes secrets. An answer has the name and the time, never the value. A test sends a value, also in requests that are refused, and then finds it in no answer, no report and no file of the state folder. Setting a secret has no `idempotencyKey`, so nothing stores a digest of the value.

Not built yet: the key store of the system as a place for the key, and the delivery of a secret to a workload. Two Runtimes on one PostgreSQL database need the same key file, and both have to be stopped for a change of the key.

## Projects and the policy

Each project is a row in `projects` with a revision, and the policy is the one row of `policy`. A change names the revision that its caller read, and the same statement checks it: of two changes one gets a conflict. A repository has one project, whatever the case of its name.

- **Stored as given.** The settings are the JSON of the operator, and `getProject` answers with it. `getPolicy` answers with the defaults filled in, because the contract calls it `effective`.
- **The defaults are in the contract**, as `default` in the schemas. `Schemas::complete` of `amaru-contracts` fills them in. A new release of the contract can so change what a stored project means.
- **The digest** of settings is SHA-256 of their canonical JSON (RFC 8785) with every default filled in. It is the same on every machine, and the same whether a default was given or left out. An Execution will name it. Nothing uses it yet.
- **Rules that a schema cannot say** are the table `RULES` in `api/settings.rs`, checked with the defaults filled in: an adaptive plan needs a profile for the triage, and nobody is named twice as a co-author, for example. `Resolved` and these rules are the one place that knows what settings mean.
- **An unknown input of the guard is refused.** The contract allows any word, but one that nothing screens would look like protection.
- **A project without labels and without an assignee is allowed**, unlike in Amaru Light. It takes only what someone hands to it.

`api/tests/light-keys.txt` says where each setting of Amaru Light went. A test compares it with the files in `examples/` on one side and with the contract on the other, so a new setting in the examples fails it until it has a row.

Not built yet: the check of what a project can reach, and that a project with unfinished work stays.

## Workflows

The document of the contract, `WorkflowGraph.json`, is what Runtime stores, hashes and answers ([0136](../../03%20Decisions/0136-the-runtime-workflow-graph-is-the-one-workflow-definition-format.md)). The crate `amaru-workflow` decides whether a graph can run and which step comes next, for the daemon too. `graph.rs` turns one into the other: a few fields have other names, and `profileId` is the agent `profile:<id>`.

- **A workflow has at most one draft.** Saving goes over the draft, or makes the next version when the last one is published. A draft that cannot run is saved. Its issues are found when it is read and not stored, because they can change without the graph.
- **A published version never changes.** Publishing checks the graph again, and stores the digest and what the workflow runs on. The digest is SHA-256 of the canonical graph (RFC 8785), with the positions of the steps.
- **`revision` of a workflow** counts the changes of its versions too, so `expectedRevision` of a draft is the revision of the workflow. The answer has only the version: read the workflow again before the next change.
- **A profile that a graph names** has to be there when the graph is published. In a draft, a missing one is an issue. If someone saves the draft while it is published, the publication is refused, because the profiles are locked before the workflow and those of the new graph are not.
- **The built-in workflows** have the ids 1 to 8, with zeros before it, in every Runtime. The place in the list of `graph::built_in` is the id, so a new one goes to the end. Nobody can change them. A new workflow is a copy of the first one, Default, unless `copyFrom` names another.
- **The rows of a project** say which workflow its items get, in the order they are tried in. They have a revision of their own, apart from the settings. A row is refused when its workflow is archived, has no published version, belongs to another project, or runs on other items than those of the row, and when an earlier row is for the same items.
- **A workflow that a row names** cannot be deleted or archived, and no version of it can be published that runs on other items.
- **A project with workflows of its own**, or one that an account is limited to or that a profile chooses a resource for, cannot be deleted before that changes. The deletion locks the project first and then looks for them: in one statement, PostgreSQL would look with what it saw before it waited.
- **Changes at the same time.** A change first locks the rows of the workflows it is about, with an `UPDATE` that changes nothing, as SQLite has no `FOR UPDATE`. Several are locked in the order of their ids.
- **Limits.** The contract limits a graph to 200 steps, 1000 edges and 4000 characters for each CEL expression. `amaru-workflow` stops an expression after a million iterations.

Not built yet: choosing a workflow for an item and running it (R2).

## Roles and resources

- **A resource** is a skill, instructions, a playbook or a knowledge base. Its kind never changes. Another content or source makes a new version, and another name does not. A version has the SHA-256 of its content and never changes. Nothing is left of a resource that is deleted, so an Execution has to keep what it used.
- **A source** is a path inside the repository or an `https` address, and only a knowledge base has one, as in Amaru Light. Nothing reads it yet.
- **A role** is stored as the JSON of the contract, as the operator gave it. A change says everything: a field that it leaves out is gone. `role_resources` repeats the resources that the JSON names, so that the database can refuse to delete one of them.
- **The eight roles to start with** come from a migration, with the names and descriptions of Amaru Light, and the ids 1 to 8. The operator can change them and cannot delete them. A test compares them with `src/agents.rs`.
- **`abilities` and `capabilities`** are different things. The first is text for the prompt. The second is what the Host will enforce, and nothing does yet.

Not built yet: MCP servers, so a role or a profile that names one is refused.

## Agent drivers and accounts

- **An agent driver** is an agent CLI as the operator set it up: the command, arguments, variables and an endpoint. Amaru Light calls it a runtime. What the operator set is stored as the JSON of the contract, and a change says everything but the name, which never changes.
- **The facts of each CLI** are in the crate `amaru-agent-cli`, for the daemon and Runtime: its word in the contract, its usual command, its package, how it signs in, and whether it takes an endpoint, for example. The code that runs a CLI is not there. A kind that is new in the contract does not compile in the tests before it has its facts.
- **`installed`** is looked up for each answer: whether the command is a program in `PATH`, or at its path. Nothing is started for it.
- **No credential in an answer.** A variable whose name ends in `KEY`, `TOKEN`, `SECRET`, `PASSWORD` or `CREDENTIALS` has to name a secret, and the URL of an endpoint has no user, password, query or fragment. A credential in the arguments, or in a variable with another name, is not recognised. Whether a named secret exists is not checked.
- **An account** belongs to one driver. A driver with accounts cannot be deleted, or made another CLI.
- **An account without projects is for any project.** So a project that an account is limited to cannot be deleted: without its last one, the account would be for all. For the same reason an account and its projects are read in one statement: between two, a deletion could take the projects away.

### Installs

An install or uninstall of an agent CLI is an operation: a program that runs in the background, and a row in `operations` that says how it went.

- **The answer comes at once**, with the operation as running. `getOperation` has the last 32 KB of the output, from memory while the program runs and from the row after it.
- **One at a time for each driver.** A unique index over the running rows decides, and a driver is not deleted while one runs. Other drivers can install at the same time, also two of the same CLI, which npm then puts into one folder. Uninstalling the CLI for one takes it from both.
- **What runs** is npm with the package of the CLI, with the same command line as in Amaru Light (`npm.rs` of `amaru-support`). It installs into `~/.local`, unless a variable sets another prefix.
- **An install that went well** has to leave the command of the driver on the `PATH`. If not, it failed with `not_on_path`. An uninstall has to leave no such command, or it failed with `still_on_path`: npm ends well also when it did not install the CLI. The other codes are `not_started`, `timed_out` (15 minutes), `command_failed` and `interrupted`.
- **Cancelling** ends the program with everything it started. The answer still says running, as the end comes after it.
- **An end that cannot be stored** is tried again every second, until it is or Runtime stops.
- **A stop of Runtime** ends the programs at once, before the running requests are finished, and stores them as `interrupted`. After a kill, the next start stores it, but the program of the killed Runtime can still run: nothing ends it, and another install can start beside it.
- **Secrets.** The program gets the variables of the driver, with the values of the secrets they name. The output hides those values, also one that its limit cuts. The address of the database and the path of the key file are taken away from it.

### Signing an account in and out

Both are operations too, with what is said above. They run the agent CLI of the driver, with the arguments that `amaru-agent-cli` has for it. A CLI without such a command refuses with a conflict.

- **A folder for each account**, `accounts/<id>` in the state folder, for the user of Runtime only. The CLI gets it in the variable that moves its settings, such as `CODEX_HOME`, whatever the driver sets there. It does not get the variables that it would follow before that one, such as `XDG_DATA_HOME` for OpenCode. So the sign-in of one account is not that of another. The agent CLI keeps the credential in that folder as it always does. Runtime does not seal it, and does not read it, so a copy of the state folder has it in the clear.
- **Input.** `awaitingInput` says that the program takes a line. A sign-in with `browser` takes lines, such as a pasted code, and one with `api_key` takes the key and closes the input. A line has no control characters, so nobody can send the keys of a terminal.
- **What the operator types is never stored.** It goes to the program, and the output hides it, but not a line of less than 4 characters: that is a choice in a menu, and hiding each `1` would leave nothing to read. Sending input is not a command with an `idempotencyKey`, as a digest of a short code would tell the code.
- **A sign-in that went well is checked.** The CLI's own command for that has to say that someone is signed in, within 20 seconds. If not, the sign-in failed with `not_signed_in`. A CLI without such a command would be taken at its word, but every CLI that can sign in has one today.
- **`signedIn`** is what the last operation of the account left: `yes` after a sign-in, `no` after a sign-out, and `unknown` when there was none or it failed. Runtime does not ask the CLI for each answer, so it does not see a sign-in that ran out or that someone made outside Runtime.
- **Deleting an account** deletes its folder. It is refused while an operation runs for it. A file `accounts/<id>.deleted` is there from before the account goes until the folder is gone. When the folder could not be deleted, or Runtime was killed in between, the next start finds that file and deletes the folder. A deletion that is refused takes the file away again. A folder without such a file stays, also when the database does not know the account: Runtime may have been started with another database.

Not built yet: a turn that uses the sign-in of an account (R2).

## Profiles

- **A profile** is a role made concrete: an agent driver, a model, how hard it thinks, an account and resources. What the operator wrote is stored as the JSON of the contract, and a change says everything.
- **What it names has to be there**: the role, the driver, the account, the resources and the projects. The account belongs to the profile's driver. None of these is deleted while a profile names it. Columns and two tables next to the JSON hold the ids, so that the database refuses it too.
- **Everyone locks in one order**: the profile, the role, the driver, the account, the resources, the projects, the workflow. A change that names several profiles locks all of them first, in the order of their ids. So a profile that takes a record and the deletion of the record never both succeed, and two changes never block each other for good.
- **A resource** is added, or one of the role is turned off, for every project or only for one. The same resource for the same project twice is refused.
- **The model** becomes an argument of the agent CLI. So it has only the characters of a model name, and does not start with `-`. The models of an endpoint follow the same rule. A driver cannot be made another CLI while a profile runs on it, as the model is one of that CLI.

- **A project names only profiles that are there**: as its default, as a reviewer, for the triage or for a level of effort. The answer says which place in the settings is wrong.
- **The account of a profile has to be for the project that names it**, by the rule of Amaru Light. An account that is limited to projects is only for those. One without projects, and a profile without an account, are for every project but those with `projectAccountsOnly`. This is checked when the project, the profile or the projects of the account change. So a new project with `projectAccountsOnly` names its profiles in a second change, after an account is limited to it.
- **A profile stays while a project or a published version of a workflow names it.** The tables `project_profiles` and `workflow_profiles` hold the ids. A draft holds nothing: when its profile is deleted, it has an issue.

Not built yet: the check that the account of a profile in a workflow is for the project whose item runs. A shared workflow is for any project, so this is known when it runs (R2).

## Executions

An Execution is one run of a published workflow version on a ticket. It and the attempts at its Steps are the only record of how far work is ([0087](../../03%20Decisions/0087-runtime-owns-durable-execution-and-restart-recovery.md)): no state of a ticket is stored.

- **Two parts decide.** The planner of `amaru-workflow`, which the daemon uses too, says what follows a Step. `domain/execution.rs` says which changes of state there are, and refuses the others.
- **A change is one transaction.** It locks the row of the Execution, takes one signal, such as "the Host has it" or "it ended so", and stores all that follows. Two Steps that end at the same moment come one after the other, so a join sees both. The `revision` goes up with each change.
- **What it started with** is a copy in its own row: the graph, when that was published, the project's settings, and the digest of each. The workflow can be changed or deleted meanwhile. The profiles, roles and resources that the graph names are not copied yet.
- **Its state** is calculated from the attempts and stored to find it by. It is `running` while a Host has a Step or can take one, and `waiting` when only a person can go on.
- **Cancelling** ends what no Host has at once. A Step that runs is told to stop, and the Execution is over when it did; until then `stopping` is true. The same goes for the other branches when a graph reaches its end.
- **A Step that nobody knows the end of**, `timed_out` or `interrupted`, waits for a person.
- **A Step that ended in a way that no edge takes** makes the Execution wait for a person, as in Amaru Light. The Go Platform ended it as failed ([0063](../../03%20Decisions/0063-terminal-execution-aggregation-and-failure-drain.md)). Which one Runtime keeps is [open](../../03%20Decisions/OPEN_QUESTIONS.md#q90-a-failed-step-without-a-path-in-runtime).
- **`retryStep`** runs a Step again that stopped in one of these two ways, as a new attempt of the same visit. The old one stays in `listStepAttempts`.
- **A project with an Execution that is not over** cannot be deleted. The ones that are over go with it.
- **Texts are cut** to what the contract has room for when they are read. The database has them whole.

The [domain model](../../90%20Reference/Go%20Platform/DOMAIN_MODEL.md#52-step-execution) of the Go Platform has fewer changes of state. A graph of Runtime needs these too: a join goes from `pending` to `succeeded`, a terminal Step from `queued` to `succeeded`, an answer of a person ends `awaiting_approval`, and an Execution that starts with a question goes from `queued` to `waiting`.

## Leases

A Host works on an attempt while it has a Lease of it ([0044](../../03%20Decisions/0044-restart-semantics-clarifications-from-the-m1-spike.md)). This machine is a Host too, with an id that stays, and follows the same rules as a remote one.

- **The number of a Lease** rises with each Lease of the Step in an Execution, also over its attempts and visits. A Host has to name its own id and the current number to start, renew, give back or report.
- **A Lease ends in the change that takes the attempt from its Host**: a result, a timeout, a cancel or a restart. No code can end one and forget the other.
- **Its time is checked with each use.** A Lease that is out of time is over, also before anything has ended it, and also when the clock goes back later. A renewal never makes it shorter.
- **A result without the current Lease changes nothing.** It is kept in `stale_results`, with its Host and number, because what it tells of can have happened. The same result again from the last holder is answered as known, for a Host that did not hear the first answer. A result under a Lease that was never given out is refused and not kept.
- **When a Host is lost**, an attempt that did not start goes back to wait for a Host. One that ran becomes `interrupted` and waits for a person, as nobody knows how far it came.
- **A Step can have a deadline.** It is set on the Lease when the Host starts, and renewing does not move it. An attempt that passes it becomes `timed_out` and waits for a person.
- **Runtime looks every second** for Leases and deadlines that passed (`scheduler/sweep.rs`). The times are in the database, so those that passed while Runtime was off are found on the first look, and each counts once. A problem is logged once, not on each look.
- **After a restart** all Leases of this machine end at once, whatever time they had left: its processes are gone. Those of a remote Host stay. An Execution that cannot be read is logged, and the start goes on.

## Which Step starts next

`scheduler/queue.rs` decides it from what it is given, without a store or a clock. Nothing calls it yet: no Step runs before `startExecution` exists.

- **A Host has room** for a number of Steps, for processors and for memory. A Step needs a place, and what it declares of the other two.
- **Work that began goes before work that did not.** Among what began, the Execution that came nearest to a good end goes first, counted in Steps. It keeps that place when a review sends it back: its Steps are further from the end again, but someone waits for it. A Step that it cannot come back to does not count, nor does the way out of a failure: a backport whose cherry-pick did not apply is not near its end. New work starts in the order it came.
- **Nothing starves.** New work only starts when nothing that began is waiting for room, so what began ends. How long a new Execution waited never puts it before one that began: in Amaru Light such ageing kept checks waiting behind a long backlog.
- **A big Step is not passed by smaller ones.** When the next Step does not fit yet, nothing after it in the order starts. The price is room that stays free for a while. A Step that goes before it and gets ready later still takes the room. That ends, as no new work starts meanwhile.
- **What cannot start is in nobody's way:** a Step whose account is signed out or has no usage left, and one that needs more than the whole Host has.
- **Each waiting Step has a reason** that a person can read, and that names what is missing: the account, the memory, the processors, or how many Steps go before it.

## Checks of what Runtime needs

`getDiagnostics` and the command `amaru-runtime doctor` make the same checks. Each is one line, and when something is wrong it says what to do. The command ends with a code that is not 0 when a check failed.

- **What is checked.** The state folder, the free space there and where the engine keeps its images, the database, the secrets (by the command, as Runtime does not start without their key), the container engine, the sign-in to GitHub, and each agent driver with its accounts. The prompt guard is `off` until Runtime uses it. The command looks at the sign-in to GitHub only when it can read the database, as the token can be a secret.
- **Runtime changes nothing for the command.** It opens the database only to read, without the lock of the state folder and without a migration, so it works before the first start and while Runtime runs. It makes no key file, and after a change of the key that was cut off it reads the secrets with both keys.
- **The container engine** is asked with `info`: does it answer, does it run without root (a warning if not), and can it limit memory, processors and processes. Then Podman starts a container with those limits. It has an empty folder for its files and is asked for a program that is not there. Podman ends with 127 when it got as far as looking for the program, and with 125 or 126 when it failed before. So this needs no image and no network. Docker cannot start a container without an image, and that check is `off` there.
- **An account** is signed in when its CLI says so at that moment, which `signedIn` of the account does not promise. Up to four are asked at the same time, for at most 20 seconds each. One that never signed in has no folder, so its CLI gets an empty one that is deleted afterwards. A CLI that does not answer is reported as that, not as signed out. In an account's own folder the CLI can write, as it does in a turn.
- **A stop of Runtime** ends the checks that a request waits for.
- **A driver that uses a cloud**, such as Claude Code with `CLAUDE_CODE_USE_VERTEX`, is always a warning, and its accounts are not asked: its status command only names the cloud, and ends well without a credential.
- **No secret.** What a CLI prints is never shown, and email addresses are taken out of names, as a person may pass the text on. The last line of an error of the container engine is shown.

- **A stop of the command**, such as Ctrl-C, ends the programs that it asks.

### What a project can reach

`checkProjectAccess` asks GitHub and the issue tracker what the account may do for one project: read the repository and the one its issues are in, push to the fork or the repository, label, and ask for a review again. A bot that only reads gets one warning, with what to grant.

- **One set of rules.** They are in `forge/src/access.rs`, which the daemon uses too. Runtime reaches them through the port `Forge` of its domain, with the adapter `adapters/forge.rs`.
- **The sign-in to GitHub** is the secret `GH_TOKEN`. Without it, `gh` signs in as it does for the user that runs Runtime. Only `gh` gets the token. The sign-in to Jira is the secret that `credentialRef` of the project names. When there is none, Jira is asked without one, and the check is a warning.
- **It costs** one to four calls to GitHub and one to Jira. Each may take 20 seconds on GitHub. Runtime never asks on its own. `getDiagnostics`, and `getSetup` until the setup is done, make one call: who the account is.
- **It is asked once for a key.** The answer is stored like that of every other command, although nothing else changes.
- **`access` of a project** is the last check, until the next start. It is gone when the settings of the project change, and when any secret or the policy does. A check that was running at that moment is not kept, as it may have used the old token.

### First setup

- **It is needed** until someone finishes or skips it, or until there is a project. Whoever deletes the only project without having ended the setup needs it again.
- **`getSetup`** makes the checks while the setup is needed, and its `problems` are the ones that failed. After that it answers at once, without problems.
- **`completeSetup`** keeps the first end: a later one changes nothing, and is answered with the first. It does not refuse to finish while a check fails, as the operator may know better.
- **`outcome`** is `existing`, without a time, when there is a project and nobody ended the setup.

### What Runtime is

`getRuntimeInfo` asks the engine with `info` and starts no container. An engine that does not answer, or cannot limit a container, is `unsupported`. `build` has the commit when the build sets `AMARU_REVISION`, as for the daemon. `mode` is always `standalone` until a Platform can manage Runtime.

## HTTP API

The contract is `openapi/runtime.yaml` of `amaru`. Runtime gets it from the crate `amaru-contracts`, pinned to a release tag in `runtime/Cargo.toml`.

- **What is served** is the table in `api/operations.rs`. Everything else in the contract is in `api/not-built.txt`, by the issue that builds it. A test compares both with the contract, and another tries every method on every path of it. So an operation that a new contract adds fails the test until someone lists or builds it.
- **A request body** is checked against its JSON Schema before a handler gets it as a generated type. It has to be `application/json` and at most 4 MiB: the largest texts are three of a role, with 262144 characters each. From someone who did not sign in it is at most 64 KiB. A NUL in any text is refused, as PostgreSQL stores none. `details.problems` of the answer has the same ids as the fixtures of the contracts.
- **A failure** is `Error.json` with the status that the contract gives its code. What went wrong inside is only in the log, as `request_failed` with the operation and the whole chain of causes. The log has it also when the caller hung up before the end.
- **Pages.** `nextCursor` holds the sort key of the last item, in base64url. A list looks up one item more than the page has, to know whether there is a next one.
- **Revisions.** An `expectedRevision` that is not the stored one is a conflict, with `currentRevision` in the details.

### Sign-in

[0138](../../03%20Decisions/0138-runtime-signs-in-one-local-operator-with-a-one-time-code.md) has the design. In the code:

- **`api/gate.rs` has two layers.** `place` checks `Host` and `Origin` of every request, before the router looks at the path. `guard` is around each operation that is not `open` in the table of operations, and finds the session or token. A test compares `open` with `security: []` of the contract. A path without an operation asks for sign-in too, so a stranger gets 401 and not 404.
- **An operation gets its caller** as `Extension<Caller>`.
- **A request with a bearer token** is a script: its cookie does not count, and it needs no CSRF token. The operations for the session refuse it, and it cannot make tokens. Another kind of `Authorization` header, such as one of a proxy, does not count.
- **The CSRF token** is a hash of the cookie, so nothing stores it. A page cannot read the cookie.
- **The code** is in `sign-in-code` in the state folder: its hash and its end. Runtime reads the file when someone uses a code, so `amaru-runtime sign-in` works while it runs. A sign-in and its entry in the table `requests` are one transaction. The first such entry ends the codes in the log, so it has to stay when old entries are deleted.
- **The attempts** are counted in memory, before the code is looked at. A right code starts the count again.
- **`last_used_at` of a token** can be a minute old, so that most requests do not write.
- **The table `requests`** has each change that a known caller asked for, also one that was refused. It does not have requests without a valid credential. Nothing deletes entries yet. The change runs in a task of its own: a caller that hangs up neither stops it nor keeps it out of the record. The stop waits for these tasks before it closes the database.
- **Open before the first WebSocket:** `place` does not compare the scheme, as a proxy can add HTTPS. So a page at `http://name` counts as one at `https://name`. The CSRF token and the browser cover that for requests, not for a WebSocket.
- **No answer may be cached:** all have `Cache-Control: no-store`.

### Commands that come twice

A command has an `idempotencyKey`. The table `commands` has the operation, the key, a digest and the answer ([0058](../../03%20Decisions/0058-command-idempotency-conflicts-and-retention.md)).

- The digest is SHA-256 over the caller, the path and the canonical JSON of the body, so spaces and the order of fields do not count. The same key with another digest is a conflict. All sessions are one caller, and each token is its own.
- The command, its changes and its answer are one transaction. A failure or a kill leaves nothing, and the key is free again.
- When two arrive together, the second waits and gets the answer of the first. Entries do not expire.
- An answer is stored as it was sent. An operation that answers with something secret, such as an enrollment code, must not store it this way.
- A request with a secret must not become a command: the digest has no key, so a copy of the database would let someone test guesses.
- Until the command ends, every change goes through its transaction. SQLite has one writer, so another write would wait for itself.

## Log

One JSON object per line on stderr, with `time`, `level` and `event`. A field never holds a secret or a whole value that may have one. No error repeats the address of the database, because it can hold a password.
