# SEGO PAI

**Keep the AI you love. Build with SEGO PAI.**

Private by default. Built for developers and AI agents.

Give your AI one coding job. Choose the files it can send, cap the credits and check the patch in your own repository. You decide what ships.

[Request an invitation](https://segopai.ai/early-access/) · [Try the example](docs/QUICKSTART.md) · [Agent guide](AGENTS.md) · [ModelBench](modelbench/README.md) · [Privacy](docs/PRIVACY.md)

## In one minute

| | |
|---|---|
| **What it does** | SEGO Code takes one fix or feature and a failing test, writes the change on a private copy, runs your tests and returns a patch. |
| **How you connect** | Add the remote MCP connector `https://mcp.segopai.ai/mcp` to your AI app and sign in with the key from your invitation. |
| **What a task costs** | Credits, charged only when the job passes our check. Set `max_credits` (1 to 1,000) before sending, and it is never charged more. A new key starts with 200 welcome credits. |
| **What leaves your machine** | Only the request, the acceptance test, the base commit and the files you approve: at most 40 files and 300 KB. Secret-looking and hidden files are refused. |
| **How you judge the result** | Every result says whether it was verified, delivered with concerns or unchecked. You apply the patch on a new branch and run the test yourself. |
| **Who can use it** | SEGO PAI is currently available by invitation. [Request one](https://segopai.ai/early-access/). |

## Four commitments

**Spend less.** A job that fails, is refused, or is deleted before it finishes is not charged, and your cap is a hard limit. We aim to reduce the total cost of work you can accept, including preparation, retries and review. That is a goal: customer savings have not yet been measured.

**Get more done.** Keep the AI you already use. It hands SEGO Code one job and gets back a tested patch. For an obvious one-line edit, doing it yourself may be faster. For a change that touches several behaviors, a separate implementation checked against a test you control may be worth the handoff.

**Know it works.** Every job runs your tests on its private copy, and a failing change is withheld. A file you mark as a test is never edited, so a job cannot pass by changing its own test. The result carries a sha256 fingerprint and an honest outcome, and you rerun the test in your own checkout. [ModelBench](modelbench/README.md) keeps every failure in the count.

**Protect your code.** SEGO PAI is designed for zero-retention AI processing by default. We do not use your content to train AI models. SEGO Code never reaches your repository, and keeps each job only briefly so you can collect the result. [What is kept and for how long](docs/PRIVACY.md).

## One bug. Two places to check.

A customer buys three items. Checkout charges for one. Invoices use the same calculation.

With **SEGO Code**, give your agent the calculation, both callers and a failing test. Ask it to change only the calculation. Keep an independent invoice check on your machine. When the patch comes back, you can answer the question that matters to your customer. **Do the checkout and the invoice agree?**

[Run the example locally](docs/QUICKSTART.md) with Node.js. You can try the verification steps without an account or credits.

## What we measured

| Study | Observed result |
|---|---|
| [JavaScript · December 4, 2026](modelbench/README.md) | SEGO PAI 1.1 candidate passed **190/200 runs** against **172/200** for 1.0 on the same 100 tasks, run twice each. |
| [Export recovery · December 13, 2026](modelbench/cases/export-recovery.md) | In one fictional service, the first SEGO Code patch passed **18/18** independent checks. The original passed **8/18**. The connector reported **177 credits**. |
| [Documentation packaging · December 14, 2026](modelbench/README.md) | The connector reported 1 test passed and 4 failed. It withheld the patch and charged nothing. The tests needed a build step that SEGO Code does not run. |

These studies measure different things. None establishes how much money you will save. [Recount the runs and inspect the limitations](modelbench/README.md).

## What is available today

**Code** is available by invitation. **Sharpen**, **Evolve** and **Pressure Test** are not yet available. Each opens when it qualifies.

## More

- [Quickstart](docs/QUICKSTART.md): a broken cart, a fix and two checks.
- [Agent guide](AGENTS.md): the connector contract for AI agents. Plain-text summary: [llms.txt](llms.txt).
- [Privacy](docs/PRIVACY.md) and the full [Privacy Policy](https://segopai.ai/privacy/).
- [ModelBench](modelbench/README.md), and the full report at [segopai.ai/modelbench](https://segopai.ai/modelbench/).
- [Security](SECURITY.md): how to report a problem.

This repository holds public documentation and a teaching example. The SEGO PAI engine and connector are private. SEGO PAI is AI and can make mistakes.

## The SEGO Way

> Achieve the best defensible outcome with the least necessary intervention.

Simple mechanism. Essential design. Grounded execution. Objective truth.

Built by [Zero Point Collective LLC](https://segopai.ai/). [Read The SEGO Way](https://segopai.ai/the-sego-way/).
