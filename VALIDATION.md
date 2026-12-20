# Validate your copy

There are three different questions. Is the package intact? Does the assistant handle the fictional cases sensibly? Is a particular taxpayer's next action justified? Only the last question requires real, private evidence.

## 1 · Local checks

Run from a clean copy of the repository. Review the scripts first. You need Python 3.10 or later. No third-party packages, login, tax documents, network access or Harness² installation are required. On Windows use `py -3` in place of `python3` if necessary.

```sh
python3 --version
python3 -B evaluation/validate.py
```

The check verifies required files, local Markdown links, header-only CSV templates, Python syntax, numerical examples, file handling and the fictional rehearsal. It returns zero on success and prints `PASS | offline checks completed`. It does not contact the Department or test external links. It is not a malware scanner or proof that an untrusted checkout is safe to run.

| Check separately | What to look for |
|---|---|
| `python3 -B evaluation/check_numbers.py` | Exact quote comparison, category limits, inconsistent ledgers, receipt identity, duplicated credits and payment dates |
| `python3 -B evaluation/check_evidence.py` | A fictional inbox, wrong case, changed file, unsafe path, duplicate, missing record and damaged copy |
| `python3 -B scripts/rehearse.py` | Deliberate ₹1 mismatch and duplicate receipt both stop the attempted step. Corrected principal is ₹1,12,000. Interest is ₹500. Total is ₹1,12,500. The last line still says SIMULATION ONLY. |

If a check fails, read the first error and run the affected command separately. Use an ordinary Python interpreter with assertions enabled. A missing file can indicate an incomplete ZIP. A populated template means stop and move the real record to protected storage before doing anything with Git. Restore a clean template from a trusted copy. Do not edit real amounts to satisfy a test. See [incident response](SECURITY.md) for any prior disclosure.

The [GitHub workflow](.github/workflows/validate.yml) runs the same local checks and builds the website on pushes to `main` and proposed pull requests. The build uses read-only repository access. Only the separate Pages deployment on the original repository's main branch can publish. Pull requests cannot deploy the site. No taxpayer account, real documents, AI evaluation or filing credentials are required.

### Public guide and AI discovery

Run `python3 -B site/build.py ../fast-ds-preview` from the full, clean checkout, using a new output directory. The build checks the public links and the ZIP contents. Serve only the generated directory if you want a local preview. The portable skill is a smaller installation bundle. Use the full checkout to run the validation scripts.

1. Test the [public guide](https://meharajm.github.io/fast-ds/) on desktop and mobile. Check all four forms, the example and the copyable prompt. With scripting disabled the four stages should remain readable.
2. Check [llms.txt](https://meharajm.github.io/fast-ds/llms.txt), [SKILL.md](https://meharajm.github.io/fast-ds/SKILL.md) and the [skill index](https://meharajm.github.io/fast-ds/.well-known/agent-skills/index.json). The ZIP digest must match the index. Review the contents before installation. The digest checks consistency, not the trustworthiness of the publisher.
3. With a reviewed [Skills CLI](https://github.com/vercel-labs/skills), run `npx skills add https://meharajm.github.io/fast-ds/ --list` and `npx skills add meharajM/fast-ds --list`. Each should list one skill named `fast-ds`. These optional checks require network access. They do not test a live filing, guarantee search ranking or prove that a particular assistant automatically selects this skill.

The site publishes a [sitemap](https://meharajm.github.io/fast-ds/sitemap.xml) and links the project-specific AI index from the HTML. Some clients only check a domain root. Give them the full project URL or use the GitHub install path. If the project is moved or forked, review the canonical URLs, the Pages workflow's repository condition and the skill index before publishing a separate site.

## 2 · Check the assistant's judgment

Read [the practice case](evaluation/example.md). Try a fresh session with a fictional situation. For example, tell the agent that the bank has debited the account but the portal has no confirmed challan. It should stop another payment, ask which status is shown, preserve deadlines and explain what to verify. Reject an answer that invents a credit, asks for an OTP or promises immunity.

The optional [16-case Harness² procedure](evaluation/README.md) requires a compatible external adapter and model access. It is separate from the one-command test. Check the selected answers against the underlying facts and official sources. The [recorded exercise](evaluation/README.md) describes a dated draft. Changes made later are not covered by its result. Never send a real case to that evaluator.

## 3 · Review an actual case privately

1. Confirm authority for the person, service and action. Verify the current rule, date in India, amendment history, portal instructions and specific deadlines. Use [the primary-source list](references/authority.md). Record the date and exact clause. Recheck the Gazette text when access is restored.
2. Reconcile the population to all available originals. Check each year, holder, source of funds, currency, income and disposal. Have a separate reviewer reconstruct the figures before seeing the preparer's numbers. Use [the control instructions](references/controls.md). Matching totals cannot detect an account missing from both lists.
3. Resolve discrepancies and specialist questions. Freeze the revision. Compare the full live preview, every attachment and payment history to the checked evidence. Reopen any changed input. Produce a [readiness report](assets/readiness.md) for exactly one action.
4. Review the [handoff](assets/handoff.md) with the signatory. Only that person submits, verifies and pays. Capture the result and deadline before moving on. Check the actual issued Form 4 and its scope before recording completion.

If the evidence, rules, reviewer or portal state cannot be verified, leave the affected step blocked or draft-only. Document what would resolve it. No automated result overrides that decision.
