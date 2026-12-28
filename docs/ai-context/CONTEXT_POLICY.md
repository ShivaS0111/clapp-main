# Context policy

This policy applies to every assistant working in the Craftline workspace. Source and configuration provide implementation evidence, approved requirements define intent, and executed checks provide verification. Label assumptions, unresolved questions and unverified claims. Preserve user edits and approved architectural boundaries.

## Before work

1. Read applicable repository instructions, the index, handover and active task. Load only relevant context.
2. Check all affected Git roots and compare against the manifest. For each root run `git status --short --branch`, `git diff --name-status <last-analysis-commit> HEAD`, `git diff --cached --name-status`, `git diff --name-status`, and `git ls-files --others --exclude-standard`. Treat nested Git checkouts independently. When HEAD is missing or diverged, re-establish evidence for affected paths.
3. Compare relevant dirty files with the last checkpoint. A matching HEAD or matching filename list cannot establish freshness for dirty source. Review changed content or compare a recorded content fingerprint if one exists. Avoid recording credentials, environment values, logs and generated artifacts.
4. Confirm authorized scope, acceptance criteria, affected modules and ownership. Mark the task in progress with owner and next action. If a task already has an owner, coordinate before editing overlapping files.

## During work

- Keep work bounded by module and approved scope. Preserve role enforcement, tenant isolation and existing boundaries.
- Record decisions, confirmed business rules, blockers and meaningful checkpoints in the affected documents and handover. Record actual source and test paths.
- Use the manifest's repository IDs and source paths to locate affected modules. For paths outside the manifest, inspect ownership and extend the manifest if relevant. Mark affected entries stale as soon as relevant unassessed changes are found.
- Preserve other owners' edits and decisions. Surface conflicting evidence or ownership before overwriting shared records.

## After work

1. Inspect the actual diff and check acceptance criteria. Run relevant checks when authorized and record commands, results, tested revision and working-tree scope. Explicitly record checks that could not run.
2. Update affected module and workflow evidence, API and database documentation if applicable, feature coverage, the feature annexure, backlog, status, manifest and handover. Record the commit and assessed dirty changes for each affected checkout. Leave unrelated sections alone. When a feature is completed, partial, pending or deferred, change that row in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) and recalculate its summary counts.
3. Mark context fresh only for the depth and source snapshot actually assessed. Track inventory, behavioral analysis and runtime verification separately.
4. Commit completed code changes locally in each affected checkout, grouped by change or feature, with a message that describes it. Leave logs out and push only when asked.
5. Close the task once acceptance, required verification and context synchronization are satisfied. If required checks are unavailable, record implemented but unverified and leave the verification action visible.

A future deterministic validator can check manifest shape, path coverage, task IDs and changed-path warnings. It needs separate scope approval before implementation. Optional hooks or CI would require explicit approval to activate. Semantic accuracy requires source review.
