# Contribute to FAST-DS India

Contributions are welcome from taxpayers, chartered accountants, researchers and developers. Useful improvements include clearer wording, verifiable rule updates, accessible walkthroughs and fictional cases that reveal missed checks.

**Use fictional material only.** Please read [the privacy rules](SECURITY.md). Do not include personal returns, broker statements, notice numbers, transaction IDs, email addresses, credentials, extracts from private groups or screenshots of a live account.

## Suggest a correction

[Open an issue](https://github.com/meharajM/fast-ds/issues/new) for a non-sensitive problem. Include the section or screen, what you expected, what happened, and a minimal invented example. For a rule change include the official link, section or FAQ number, publication and effective dates, and which years or actions are affected. For vulnerabilities use [private reporting](SECURITY.md).

## Propose a change

1. Fork the repository on GitHub. Clone your fork, then create a focused branch. Substitute your own GitHub handle in the first command.
2. Change the smallest relevant guide, template or helper. Check the parent skill and linked references. Update [the authority register](references/authority.md) when a source changes.
3. Run [the local validation](VALIDATION.md). For a behavior change add a fictional case or assertion covering both the intended result and a plausible error. Never weaken an expected result merely to get a passing score.
4. Review the files and full staged diff, including links, generated content and commit author information. The repository uses a file allowlist. Add an exact exception in `.gitignore` for an intentional new project file. Never force-add evidence.
5. Push your branch to your fork and open a pull request against `meharajM/fast-ds` on `main`. A maintainer reviews the proposal before merging.

```sh
git clone https://github.com/YOUR-HANDLE/fast-ds.git
cd fast-ds
git switch -c clarify-payment-checks
```

After editing, run the following commands. Replace the example filename and commit message with your own.

```sh
python3 -B evaluation/validate.py
git status --short
git add -- references/orders.md
git diff --cached --check
git diff --cached
git commit -m "Clarify the missing-payment check"
git push -u origin HEAD
```

## Review standard

- **Tax claims** need current primary authority and a fact pattern that fits it. Identify conflicting interpretations and limitations. Professional commentary can suggest a check. A forum post cannot establish a legal rule.
- **Calculations** must retain precision, units, signs, dates, source and treatment. Include boundary cases, disagreement, duplication and missing data. Explain any statutory rounding.
- **Workflow changes** must preserve separate taxpayers, independent review, the signatory's control and the ability to stop. Avoid new credential handling, unrestricted connectors or automatic portal actions.
- **Validation** must use synthetic inputs. Inspect both test results and the reasoning. A green automation check does not validate tax law. Changes to CI, tools or data access need explicit maintainer inspection.

By submitting a contribution you confirm you can share it under the [MIT license](LICENSE). Link to official documents instead of copying protected manuals or datasets.
