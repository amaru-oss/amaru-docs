---
title: Architecture of amaru-runtime
type: engineering
status: active
owner: Runtime
products: ["runtime"]
source: amaru-light@a4d5ea5923fa63dd49076d463d4771c0923b6a01:runtime
---

# Architecture of amaru-runtime

The program `amaru-runtime` is the crate `runtime/` of `amaru-light` ([0137](../../03%20Decisions/0137-runtime-and-host-are-built-in-the-amaru-light-repository.md)). What it will do is in [Runtime](../../01%20Products/Runtime.md). This note says what is built.

Today it starts, answers `GET /v1/health` and stops. It does no work and is not released.

## Modules

| Module | Job |
|---|---|
| `domain` | What Runtime is about. No I/O, no framework, no other module |
| `store` | What it keeps: the state folder with its lock, the database, and the secrets sealed in it |
| `api` | The HTTP API of `openapi/runtime.yaml` |
| `scheduler` | The tasks of the process, and how they end |
| `adapters` | The log and the system's signals. Forges, trackers and the container engine come here |
| `settings` | The settings file |
| `compose` | The only place that builds the others and connects them |

`runtime/tests/boundary.rs` checks two borders:

- It compiles `domain` without the rest of the crate, so an import of another module does not compile. It also looks for the names of I/O modules and of the crate's dependencies in it. `chrono` is the one dependency that `domain` may use.
- It follows `Cargo.lock` from `amaru-runtime` and fails when it reaches `amaru-light`.

That `store`, `api`, `scheduler` and `adapters` do not use each other is a rule for reviewers. No test checks it.

## Start and stop

1. Read the settings file. An unknown key is an error. A relative `state_dir` starts at the file's folder and becomes absolute.
2. Lock the state folder. A second process on it ends with an error. The system releases the lock when the process ends, also after a kill.
3. Open the database and apply the migrations. A schema of a newer version, or a migration that was changed after it was applied, ends the start.
4. Read the key of the secrets, and finish a change of the key that was interrupted. A missing or wrong key ends the start.
5. Listen, 127.0.0.1:8775 by default. Amaru Light and its Wanaku use 8765 and 8080.
6. On SIGTERM or Ctrl-C, take no new connections and finish the running requests, for at most 8 seconds. `podman stop` kills after 10. Then close the database.

## Settings

`examples/amaru-runtime.yaml` has every key with its default: `state_dir`, `listen`, `database` (`sqlite` or `postgres`) and `engine` (`auto`, `podman` or `docker`, not used yet). Everything else will be a record in the store.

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

Not built yet: the operations of `openapi/runtime.yaml` for secrets, which need the HTTP server ([amaru-light#523](https://github.com/amaru-oss/amaru-light/issues/523)), the key store of the system as a place for the key, and the delivery of a secret to a workload. Two Runtimes on one PostgreSQL database need the same key file, and both have to be stopped for a change of the key.

## Log

One JSON object per line on stderr, with `time`, `level` and `event`. A field never holds a secret or a whole value that may have one. No error repeats the address of the database, because it can hold a password.
