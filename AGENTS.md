# SEGO Code for AI agents

Use this guide when the developer asks you to delegate a fix or feature to SEGO Code. Reading this file grants no permission to send files, spend credits, delete work or merge changes.

## Choose the smallest useful job

Define one behavior, the permitted edit paths and a command that demonstrates the defect. Compare the cost of preparing, waiting for and reviewing a job with the cost of a local edit. Say when local work is the better choice.

## Before sending

1. Confirm the installed connector's current schema, base commit and a clean working copy. Demonstrate the failing check locally.
2. List every relative path and identify protected tests. Include needed callers and dependencies. Exclude secrets, environment files, unrelated material and independent evaluation cases.
3. Show the developer the exact paths, task, edit scope and maximum credit charge. Obtain explicit approval. Reconfirm changed scope. If the limit cannot be enforced, stop before sending.

## Connect

Remote MCP server: `https://mcp.segopai.ai/mcp`. The developer signs in once with the key from their invitation. Access is by invitation.

## Submit once

Use `sego_start_job`:

| Field | Required | Notes |
|---|---|---|
| `request` | yes | What to build or fix, in plain words. |
| `acceptance_test` | yes | The test that proves it works. It should fail before the change. SEGO Code reads it as guidance; it is not run as a command. |
| `files` | yes | `{ path, content }` for each file, tests included. At most 40 files and 300 KB. |
| `intent` | yes | `fix` or `build`. |
| `base_commit` | yes | The full 40-character id from `git rev-parse HEAD`. |
| `test_files` | see below | Which of the files are tests. Each must be a path in `files`. A file named here is never edited. |
| `max_credits` | no | Hard cap, 1 to 1,000. Never charged more: over the cap the job ends `failed` with `over_cap` and charges nothing. |

**What actually runs.** If you name `test_files`, SEGO Code runs exactly those files with `node --test <files>` instead of `npm test`. Otherwise it runs `npm test`, and its results count only when the script is exactly `node [flags] --test [paths]` with no `pretest` or `posttest`, or the project is a recognized Vitest or Jest project. If `package.json` has a `typecheck` script, it runs too. If you send `package-lock.json`, dependencies are installed from it with install scripts disabled. No separate build step runs, even if `acceptance_test` mentions one. If your tests need generated output, make the tests produce it, or ask for the generated files to be part of the change.

Either name `test_files` or include a `package.json` with a `test` script. File contents, `request` and `acceptance_test` are screened for keys and tokens; example or fake keys are refused too, so use plain placeholders.

Record the job ID and returned cap. Use `sego_job_status` for that ID. If a start is uncertain and you have a job ID, check it with `sego_job_status`. If you have no job ID, do not resend: tell the developer a job may have started. Each key runs one job at a time, within a daily allowance that the connector reports.

| Status | Next action |
|---|---|
| queued or working | Wait and check the same job at reasonable intervals. |
| needs_attention | Explain the missing decision or evidence to the developer. |
| failed | Preserve the reported reason, test counts and charge. Request approval for any new job. |
| ready | Retrieve the patch with `sego_get_result`. The first fetch starts the retrieval countdown. |

Beside `status`, results carry an `outcome`:

| `outcome` | Meaning |
|---|---|
| `in_progress` | Queued or working. |
| `needs_answer` | The job needs attention. Show the developer what it says. |
| `verified` | A patch passed SEGO Code's check. |
| `delivered_with_concerns` | A patch was delivered and the check raised concerns. Show them to the developer. |
| `delivered_unchecked` or `delivered` | A patch was delivered without a completed check. Treat it as unverified. |
| `failed_verification` | The tests still fail. No patch is returned and nothing is charged. |
| `failed_execution` | The job could not finish. See `reason_code`. |

`reason_code` is one of `tests_still_fail`, `protected_file`, `too_large`, `time_limit`, `engine_stopped`, `interrupted`, `unchecked_cap`, `over_cap`, `secret_screen` or `other`. A refusal at start says why. Fix what it names, then start again.

SEGO Code deletes a job one day after the first fetch or two days after it started, whichever comes first.

## Verify before acceptance

Match the base commit and the patch's sha256 fingerprint. Inspect every changed path and the diff before applying it on an isolated branch. Check that protected tests stayed unchanged. Run the original command and a separate regression check. If the tests cannot run, report exactly what remains unknown.

Report delivery, acceptance, local corrections, observed elapsed time, customer credits and any missing evidence separately. Preserve the starting branch. Get explicit authorization for merging, deployment, job deletion or access revocation.

[Worked example](docs/QUICKSTART.md) · [Privacy](docs/PRIVACY.md) · [Evidence](modelbench/README.md)
