# Fictional export recovery

A deliberately defective local SQLite export service needed reliable submission replay, worker claiming and recovery. SEGO Code supplied the substantive repair in its first returned patch.

| Check group | Baseline | Returned patch |
|---|---|---|
| Original tests | 5/5 passed | 5/5 passed |
| Visible acceptance | 0/1 passed | 1/1 passed |
| Type checking | Passed | Passed |
| Independent frozen evaluation | 8 passed, 10 failed | 18 passed, 0 failed, 0 unexecuted |

The trial took place on December 13, 2026. The acceptance groups are reported separately. Mutation reruns are not additional independent acceptance cases.

## Observed behavior

The evaluation used real local SQLite files, HTTP processes, restarts and two competing workers. It checked replay conflicts, durable state, claim recovery and protection against stale worker updates within a fictional single-host service.

Four applicable behavioral faults were detected in isolated copies. A separate synthetic false-completion fault was also detected. An uncertainty-branch fault was unexecuted because the candidate used destination-supported reconciliation.

Protected tests and configuration remained unchanged. No new dependencies or implementation correction were needed.

## Cost and time

One job reported 177 credits charged. Ready was first observed 465.685 seconds after initiation of the start call. The exact execution and review split is unknown. Supplier expenditure, credit-to-currency pricing and complete human effort were unavailable.

## Limits

There was no matched AI-alone control. This trial establishes no comparative speed or savings result and no production qualification.

The archive records independent evaluation with a separate context holding the hidden checks. The calling agent saw aggregate results. Raw evidence has not been published with this page. Public reproduction remains pending.

[Back to ModelBench](../README.md)
