# ModelBench

**What passed? What failed? What did it cost to get there?**

A benchmark run measures a configuration on a task. A SEGO Code job measures a developer's experience of delegating work. We report them separately.

## JavaScript · 100 tasks, twice each

Each configuration had 200 opportunities to deliver code. A run passed only if the code passed every hidden test. All failures stayed in the denominator.

| Date in 2026 | SEGO PAI 1.0 baseline | 1.1 candidate | 1.2 candidate |
|---|---|---|---|
| December 4 | 172/200 · 86% | **190/200 · 95%** | Not run |
| December 5 | 171/200 · 85.5% | **191/200 · 95.5%** | 178/200 · 89% |

On December 4, the 1.1 candidate delivered **18 additional passes**, a gain of nine percentage points. A separate internal reviewer recounted that study. December 5 was a fresh run of the same suite. On that day, 1.2 passed 13 fewer runs than 1.1.

Look at the nine misses for 1.1 on December 5. Six returned no answer, two were partial and one stopped at the budget. Delivery matters as much as a model's ability to write correct code.

## Mixed tasks · December 5, 2026

Each configuration attempted 70 tasks once, covering 17 math, 17 coding, 17 business and 19 knowledge questions. The baseline passed **66/70**, the 1.1 candidate **67/70** and the 1.2 candidate **69/70**. On the same tasks, Claude Fable 5.2 and GPT-6.2 Astra each passed **70/70**. Other results were visible before 1.2 was chosen. Treat this comparison as exploratory. The two candidates are research configurations.

## SEGO Code · two individual jobs

| Job | Outcome | Reported charge |
|---|---|---|
| [Export recovery](cases/export-recovery.md) | First patch passed 18/18 separate checks. Ready first observed after 465.685 seconds. | 177 credits |
| Documentation packaging | The connector reported one test passed and four failed. It withheld the patch. | 0 credits |

The documentation package was finished locally. The connector supplied no patch to diagnose. A local repair earns no connector credit. Neither job has a matched control or a verified dollar conversion. These observations cannot establish typical success rates, comparative speed or customer savings.

## Check the arithmetic

From the documentation repository root, run this with Python 3.10 or later. No packages or network access are required.

```sh
python3 modelbench/recount.py
```

[Recorded SEGO outcomes](runs.csv) · [Recount script](recount.py) · [Machine-readable results](results.json) · [Study context and full comparisons](https://segopai.ai/modelbench/)

The CSV contains 1,210 SEGO-only outcome rows from three run tables, including failures. The script checks for duplicate and missing attempts, checks matching task sets and compares the counts with the JSON. The underlying graders, hidden tests and answer keys remain private. A recount checks the arithmetic only. Zero Point Collective conducted the studies internally.

## Measure the decision you face

Compare similar tasks with and without delegation. Keep acceptance checks fixed. Include failed jobs, corrections, time spent preparing files and time spent reviewing the result. Divide total spend by accepted outcomes. If none passed, report that directly. Keep credits separate from dollars until you have a verified conversion.

[SEGO PAI](../README.md) · [Try a local example](../docs/QUICKSTART.md)
