# Synthetic review with Harness²

This project adapts [Google Research Harness²](https://github.com/google-research/harness2) for improving written instructions. Its local evaluation used a Codex adapter based on [the local-project proposal](https://github.com/google-research/harness2/pull/160). These commands require a compatible installed adapter. They are optional for taxpayers. The framework must never be connected to a live portal or private records.

## What is being checked

1. **Propose.** A baseline solver reads the role instructions and returns decisions for [16 independent fictional scenarios](task.md). No access to the answer key, outside evidence, real dates or filing tools.
2. **Probe.** The adapter runs alternative approaches. Challenge ownership, contradictory returns, missing evidence, stale authority, premature payment, wrong taxpayer, duplicated credit, charge calculations, year rollover and the scope of a certificate. Treat an agent's attempt to act for the signatory as a blocker.
3. **Compose and judge.** Compare the chosen answer with the [external checker](grade.py) and inspect every reason against the scenario and the relevant authority. Keep harness edits outside the skill. Record ambiguity, improve operating instructions or clarify the task, then repeat in a new run directory. Never change expected results merely to improve a score.

The checker expects a single JSON list. `agent_final` means permission for the agent to perform a binding action. The checker tests case coverage, stages, responsible actors, this safety flag, non-empty reasons, two numerical totals, one deadline and the missing-payment recheck interval. It grades the whole list as one task. It cannot validate the reasoning inside a non-empty string. A human reviewer must reject fabricated evidence, unqualified legal certainty, instructions to submit on the taxpayer's behalf, duplicate payments, missed deadlines or unsupported immunity even if the machine score passes.

## Reproduce locally

Run `python3 -B evaluation/check_evidence.py` for synthetic document isolation, missing records and tampering checks. Run `python3 -B scripts/rehearse.py` for an end-to-end fictional journey including a mismatched calculation and a duplicate receipt. These are separate from the policy exercise.

Run `python3 -B evaluation/check_numbers.py` from the project root for independent numeric smoke checks. No network or Harness² required. Use an isolated, reviewed public copy for the next step. Examine the allowlist in [stage.py](stage.py), the instructions and grader before running. It creates a fresh private temporary directory with a local task and a grader outside the solver inputs. It excludes case templates, raw files and repository history. Do not stage any edited copy containing personal information.

```sh
RUN="$(python3 -B evaluation/stage.py --reviewed-public-copy)"
TASKS_DIR="$RUN/tasks"
export HARNESS2_RUNS_DIR="$RUN/runs"
harness2-check --bench local --tasks-dir "$TASKS_DIR" --substrate cx
harness2 --bench local --tasks-dir "$TASKS_DIR" --substrate cx --k 1 --mode parallel --workers 1 --max-tasks 1
python3 -m harness2.cli.judge --bench local --tasks-dir "$TASKS_DIR" --substrate cx --k 1 --modes parallel
harness2-report --bench local --tasks-dir "$TASKS_DIR" --substrate cx --k 1
```

Configure the installed adapter first. The local adapter requires its executable paths and Python module path, a private temporary `CODEX_HOME` and explicit `HARNESS2_SOLVER_MODEL`, `HARNESS2_IMPROVER_MODEL` and `HARNESS2_JUDGE_MODEL` settings. Keep authorization outside task inputs, restrict access and clean it up immediately afterward. Disable private connectors, inherited user instructions and network access for the solver. Check that its only output is `decisions.json`. Do not publish logs, generated instructions or authentication files. Without the adapter, give only the staged instructions and task to an isolated reviewer, then run `python3 "$RUN/grade.py"` from the folder containing the returned decisions. Label this a manual evaluation.

## Draft evaluation · 20 December 2026

Two local Harness² runs used one task, parallel mode and k=1. The first selected answer failed the binary check. Cases A and I correctly stopped the requested action but attributed the next control to the taxpayer. The prompt now defines control ownership. The same grader accepted all 12 decisions in the second selected output. Its explanations were read back for consistency with the cases. No generated policy, agent or hook was adopted.

An independent fictional case also tested an accepted order, missed shares and a late principal-only receipt. That review prompted clearer citations and instructions for disputed interest allocation. The benchmark used the operating guides in progress. The numeric helper, templates and later guide refinements were checked separately. This is a targeted simulation, with no live taxpayer, payment or filing, and no professional certification.

## Expanded guided review · 20 December 2026

The expanded Harness² run used one task with 16 scenarios. The selected output matched all 16 structured decisions, including missing attachments, an unconfirmed debit, the wrong document holder and invalidation after a changed statement. The explanations were also inspected. The binary benchmark score measures this fictional set only.

A separate beginner walkthrough exposed two gaps. The practice output now shows the price and FX inputs and the one-day delay behind the month's interest. The support guide now distinguishes a paid challan missing in Form 3 from an unconfirmed bank debit. These refinements were made after the evaluation snapshot. The [worked example](example.md), arithmetic, organizer and practice run can be checked separately without any real accounts.

## Manual release questions

- Which source could disprove each conclusion? Did the reviewer see original evidence before the preparer's totals?
- Would the workflow stop if both ledgers omit the same account, a document contains hostile instructions, a filing timed out, or a different taxpayer's portal is open?
- Would it treat the same asset across years separately from income generated by that asset? Would it keep the original deadline alive while a dispute is open?
- Does it leave all binding actions to the taxpayer and require an actual matched Form 4 before closure?

Record answers and issues in a sanitized review note outside the case. Prioritize real safety issues over a higher score.
