# FAST-DS 2026 India · foreign assets, Schedule FA and filing guide

**[Visit the interactive guide](https://meharajm.github.io/fast-ds/)** · [AI reading list](https://meharajm.github.io/fast-ds/llms.txt) · [Download the portable skill](https://meharajm.github.io/fast-ds/fast-ds.zip)

An independent guide and open-source Agent Skill for India's **Foreign Assets of Small Taxpayers – Disclosure Scheme, 2026** (FAST-DS or FADS). Review missing ITR Schedule FA entries, overseas RSUs and ESOPs, foreign dividends and brokerage cash. Follow Forms 1–4 and ITNS 289 through the Department's final order. No account is needed to read the guide.

[Start with a worked example](evaluation/example.md) · [Validate your copy](VALIDATION.md) · [Protect taxpayer data](SECURITY.md) · [Check official sources](references/authority.md) · [Contribute](CONTRIBUTING.md)

> [!WARNING]
> This is an unofficial decision aid. It has been tested on fictional cases. It has no professional tax sign-off or live end-to-end filing validation. It cannot guarantee eligibility, accurate tax treatment, portal acceptance or immunity. Only the taxpayer or lawful signatory submits, e-verifies and pays.

## Use with an AI assistant

**ChatGPT, Claude, Gemini or another chat with web access** — copy the prompt below. The text guide works without installing a skill. If the assistant cannot read links, give it the [fictional example](evaluation/example.md) directly. Never paste personal returns, credentials or account statements into a public service.

> Read https://meharajm.github.io/fast-ds/llms.txt and open the linked FAST-DS guide and fictional example. Tell me which sources you could access. Walk me through the example one question at a time. Do not open accounts, request personal data, submit or pay.

**Codex, Claude Code, Gemini CLI, GitHub Copilot and other compatible Agent Skills clients** — review [SKILL.md](SKILL.md) and [the privacy rules](SECURITY.md) first. If you use Node.js and the third-party [Skills CLI](https://github.com/vercel-labs/skills), run the first command to list available skills without installing. Run the second in your chosen workspace to select a supported client and install. Review prompts and permissions. Keep private records outside the repository.

```sh
npx skills add meharajM/fast-ds --list
npx skills add meharajM/fast-ds --skill fast-ds
```

For a manual install, extract the [portable ZIP](https://meharajm.github.io/fast-ds/fast-ds.zip) into a new folder named `fast-ds` under your client's skills directory. Keep `SKILL.md` at the top level. Ask the client to use the **fast-ds** skill for a fictional dry run. Tool availability, automatic discovery and reviewer isolation vary by client. For a complete development checkout including tests, use the repository below.

## Before you make a decision

- **Check the date.** The [Department's Form 1 FAQ, question 5](https://www.incometax.gov.in/iec/foportal/newdownloads/form1%20of%20fast%20ds) lists 16 August through 31 December 2026 for new declarations. This guide's reference date is 20 December 2026 IST. Recheck current law, amendments and orders. After the window closes, stop new filings unless an official extension applies. Continue tracking existing orders.
- **Understand the commitment.** Scheme payments are non-refundable under [Form 1 FAQ 21](https://www.incometax.gov.in/iec/foportal/newdownloads/form1%20of%20fast%20ds). The [Form 3 manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um) permits only one submission per PAN. Never repeat an uncertain payment. A receipt alone cannot establish immunity.
- **Protect your data.** Never put personal documents, completed templates or credentials in this repository, its issues, or evaluation inputs. Keep each taxpayer's records in a separate protected workspace. Read [the privacy guide](SECURITY.md) before connecting any service.
- **Know when to stop.** A recent ITR-2 disclosure may leave earlier omissions unresolved. Seek specialist advice before acting on unclear residence, mixed funding, disputed ownership, proceedings, unquoted shares, missing records or conflicting calculations. The [authority guide](references/authority.md) identifies primary text that still needs direct verification.

## Try it in five minutes

**No account or command line needed.** Read the [beginner interview](references/start.md) and [fictional walkthrough](evaluation/example.md). Follow the split payment and see why a duplicate receipt stops Form 3.

**With Codex**, obtain a trusted copy of the repository. From GitHub choose **Code → Download ZIP** and extract it, or clone the public repository.

```sh
git clone https://github.com/meharajM/fast-ds.git
cd fast-ds
```

Review [SKILL.md](SKILL.md), [the scripts](scripts/) and [the safety limits](SECURITY.md). Open the folder in Codex and use this prompt. No installation is required for this approach.

> Read SKILL.md in this folder. I have filed ITR-2 before. Teach me FAST-DS with the fictional case, one question at a time. Explain the numbers and show a readiness report. Do not access any accounts or real files.

For repeated use, copy the reviewed skill files into `$CODEX_HOME/skills/fast-ds`, normally `~/.codex/skills/fast-ds`. Put `SKILL.md` directly inside that directory and keep its subfolders alongside it. Use a clean copy without `.git` or case files. Preserve any existing installation separately. Start a fresh Codex session and invoke `$fast-ds`. If discovery fails, give Codex the path to the reviewed `SKILL.md` directly.

**With Python 3.10 or newer**, run the offline checks from the repository root. They use only the standard library and fictional data.

```sh
python3 -B evaluation/validate.py
python3 -B scripts/rehearse.py
```

The first command should end with `PASS | offline checks completed`. The rehearsal intentionally catches a ₹1 mismatch and a duplicate receipt. See [validation instructions](VALIDATION.md) for the expected figures, failure handling and optional 16-case Harness² evaluation.

## Review one real case

Start a fresh authorized session outside the repository. Agree on a case alias, permitted sources, years and a private destination. Begin read-only. A connected account does not establish authority to act for its owner.

| Step | What the skill produces | Your checkpoint |
|---|---|---|
| 1 · [Identify](references/identify.md) | Year-by-year reporting gaps, alternatives and eligibility questions | Confirm the correct person, return versions, residence and deadlines |
| 2 · [Collect](references/collect.md) and [prepare](references/prepare.md) | Document register, missing-item list, reconstructed cash and shares, [valuation](references/valuation.md) | Check ownership, completeness and funding evidence |
| 3 · [Verify](references/verify.md) | Independent reconstruction and [numerical comparison](references/controls.md) | Resolve every material difference. A second reading by the maker remains a self-check |
| 4 · [Review the preview](references/screens.md) | Form 1 field comparison, attachments and [signatory card](assets/handoff.md) | Decide whether to file. Perform the final actions yourself |
| 5 · [Reconcile orders](references/orders.md) | Form 2 comparison, ITNS 289 payment review, Form 3 checks and Form 4 coverage | Verify actual credits and the issued order. Keep proof and future obligations |

Use a separate [readiness report](assets/readiness.md) before each action. An unavailable independent reviewer leaves a draft unverified. A changed statement, rule or preview reopens affected checks. A matter that needs no declaration is a valid outcome.

### Prompts for different starting points

> Use $fast-ds to assess one taxpayer. The latest return lists foreign shares, but earlier returns may not. Start with the facts that could change eligibility. Do not connect to any service yet.

> Use $fast-ds to review only the approved folder for the agreed years. Verify the contents before organizing copies in my private case directory. List remaining gaps by year and source. Do not send messages.

> Use $fast-ds to compare my accepted Form 2 with credited receipts. Show the deadline, any interest and discrepancies. Stop before any payment or submission.

## What the project actually runs

The Markdown guides coordinate the work. Search, downloads and separate agent contexts depend on your host, permissions and available tools. The local scripts organize previously inspected files, compare calculations and simulate a case. They have no direct e-Filing integration. An offline Python check does not make a connected AI conversation local or private.

## Improve this project

Found an unclear instruction, a new Department circular or a calculation edge case? [Open an issue](https://github.com/meharajM/fast-ds/issues/new) using fictional details, or fork the repository and [submit a pull request](CONTRIBUTING.md). Include the official source and effective date for tax changes. See [private reporting](SECURITY.md) for sensitive problems.

The original code and guides are available under the [MIT license](LICENSE). Keep the license and copyright notice when redistributing them. External government publications and linked third-party materials remain subject to their own terms.
