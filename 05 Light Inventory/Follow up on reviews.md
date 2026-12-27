---
title: Follow up on reviews
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Review
disposition: preserve
current_owner: Amaru Light, lifecycle/review module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt address_review", "setting ProjectSettings.review", "setting ReviewSettings.fix_ci", "setting ReviewSettings.max_rounds", "setting ReviewSettings.reaction", "setting ReviewSettings.rerequest", "setting ReviewSettings.resolve_threads", "setting ReviewSettings.respond", "setting ReviewSettings.reviewers", "state AddressingReview", "state AwaitingReview", "table comment_cursors", "table follow_ups"]
issues: ["amaru-light#184", "amaru-light#185", "amaru-light#186", "amaru-light#187", "amaru-light#314", "amaru-light#353", "amaru-light#357", "amaru-light#385", "amaru-light#516", "amaru-light#603"]
---

# Follow up on reviews

## What it does

Watches the pull request, acts on feedback, answers it and asks for a new review.

## Evidence

- [`src/lifecycle/review.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/review.rs): `poll_review`, `address_review`, `answer_review`, `finish`
- [`forge/src/github.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/github.rs): `GitHub`
- [`src/lifecycle/screen.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/screen.rs): `screen_feedback`
- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `CommentCursor`

## Current behavior

Reads reviews, line comments, comments and CI on each poll with conditional requests, so an idle pull request costs no rate limit. Only listed reviewers and people with access count. `max_rounds` limits rounds. Each item is answered once.

The notes in an approval or a dismissed review start no round (amaru-light#645). They are kept in the table `follow_ups`, and a person opens an issue for each, has it fixed in the pull request, or dismisses it. The ticket shows what the reviewers decided.

## Rationale

This is where Light differs most from running an agent by hand.

## Dependencies

Forge access, prompt guard, agent turns, worker slots.

## Migration impact

Stays in Runtime for both modes. Fingerprints of handled feedback become records of their own, not fields of the ticket.

## Regression plan

Port the review scenarios, first `addresses_a_review_and_ignores_strangers`, `reads_a_follow_up_added_to_an_answered_thread`, `an_idle_tick_makes_only_conditional_calls` and `answers_a_review_thread_past_the_first_hundred`.

## Acceptance gate

The ported scenarios pass, and an idle poll makes only conditional calls.
