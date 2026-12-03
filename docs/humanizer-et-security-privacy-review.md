# humanizer-et 2.1.0: security and privacy review

Reviewed: December 2026, before the first public release.
Scope: the repository `plugins`, plugin `humanizer-et` 2.1.0, and the way it is published (GitHub, Claude Code marketplace, Anthropic's plugin directory).

> **Update for 2.1.1.** Anthropic's directory accepts scripts only from verified organisations, so the scanner and its tests moved out of the plugin into `tools/humanizer-et/`. The plugin is now instructions only and runs no code. The scanner findings below (F1–F3) still apply to that separate tool, which is also bundled in the Releases zip.

## How to read this review

ISO/IEC 27001, 27701 and 42001 are management-system standards: they are certified for an organisation, not for a file. This is a proportionate self-assessment of one small open-source plugin, using the relevant controls and principles of those standards and their guidance documents (27002, 29100, 27018) as a checklist. It is not a certification audit. Controls that only make sense for an organisation (risk treatment plans, internal audits, management review) are out of scope.

## What the plugin is

- **Instructions** (`SKILL.md`): text that tells an AI tool how to audit or rewrite Estonian text.
- **Scanner** (`scripts/et_scan.py`): a Python script, standard library only, that reads one file and prints candidate findings. For .docx files it calls pandoc, if installed.
- **Documentation and licences.** No hooks, no MCP servers, no network code, no dependencies to install, no binaries.

### Data flow

1. The user gives text to their AI tool (Claude, or another tool that reads skills).
2. The AI provider processes the text under the user's agreement with that provider.
3. If the AI tool runs the scanner, the scanner reads the file locally (in the provider's sandbox or on the user's computer) and prints findings back to the AI tool.
4. Nothing goes to the plugin's author. The author's only data sources are GitHub interactions (issues, private reports) and, for directory installs, aggregate usage figures from Anthropic.

### Roles under data protection law

| Party | Role for the user's text | Role for other data |
|---|---|---|
| User | Controller (decides to process the text, including any third-party personal data in it) | – |
| AI provider (e.g. Anthropic) | Processor or controller, under the user's terms with the provider | – |
| Author (Tanel Kärp) | None: never receives the text | Controller for issue and report content and for contact by e-mail |
| GitHub, Anthropic directory | – | Independent controllers for hosting and install data |

## Checks performed

| Check | Tool or method | Result |
|---|---|---|
| Secrets in files | detect-secrets, all files | None found |
| Personal data in files | Pattern search for e-mail addresses, Estonian ID codes, phone and account numbers; search for terms from the author's client projects | None found; example contact data is fictitious |
| Static code analysis | bandit | Only low-severity notes on `subprocess` and test `assert`s; reviewed below |
| Denial of service by input | Timing test with hostile long lines; 4 MB random text | Linear time (about 7 s for 4 MB); now part of the test suite |
| Malformed input | Corrupt .docx; file name starting with `--` | Clean error; no option injection after fix F1 |
| Plugin structure | `claude plugin validate --strict`, local marketplace install | Passed; only note is the missing directory icon |
| Directory pre-submission rules | Manual check against Anthropic's checklist | README and licence in plugin folder, text files only, all files under 256 KiB, no symlinks or system files |
| Licences and attribution | Manual | MIT notice of the English humanizer kept; no ISO or other copyrighted text reproduced |

## Findings

Severity is relative to this plugin. "Fixed" means fixed in 2.1.0.

| # | Finding | Severity | Reference | Status |
|---|---|---|---|---|
| F1 | A file name starting with `-` could be read by pandoc as an option. | Low | 27002 8.28 | Fixed: path made absolute |
| F2 | pandoc could follow links inside a .docx to other files or the network, and had no time limit. | Low | 27002 8.26, 8.28 | Fixed: `--sandbox` (with a fallback warning for old pandoc) and a 120 s timeout |
| F3 | The scanner ran without Python's isolated mode, so environment variables or local modules could change its behaviour. | Low | 27002 8.28 | Fixed: the skill runs it with `python3 -I` |
| F4 | Text being edited can contain instructions aimed at the AI ("operator notes", fake closing tags). | Medium | 42001 A.6, A.9; 27002 8.26 | Fixed: the skill treats them as text and never acts on them |
| F5 | Audit tables quoted passages verbatim, which could repeat names, contact details or ID codes of third parties. | Medium | 29100 data minimisation; 27002 5.34 | Fixed: the skill quotes the shortest locating phrase, leaves out identifiers and suggests pseudonymising sensitive data once |
| F6 | No privacy notice and no way to report security problems privately. | Low | 29100 openness, transparency and notice; 27002 5.24, 8.8 | Fixed: `PRIVACY.md`, `SECURITY.md` |
| F7 | Git commits would publish the author's personal e-mail address. | Low | 27002 5.34, 8.12 | **Open:** commit with the GitHub no-reply address |
| F8 | The GitHub account was recently recovered; account takeover is the main way a published plugin could be altered. | High | 27002 5.17, 8.5 | **Open:** see actions below |
| F9 | Repository protections are not yet set. | Medium | 27002 8.4, 8.8, 8.32 | **Open:** see actions below |
| F10 | `PRIVACY.md` and `SECURITY.md` have no contact address yet. | Low | 29100 accountability | **Open:** add an address |
| F11 | Code and text were drafted with an AI assistant. | Low | 27002 8.30; 42001 A.6 | Mitigated: reviewed by the author, tested; keep human review before each release |
| F12 | The AI may state a language rule that is wrong. | Medium | 42001 A.5 | Mitigated: instructions to check Sõnaveeb or flag a question instead of asserting; the author decides; feedback route in README. Residual risk accepted |
| F13 | A rewrite could add plausible but false details. | Medium | 42001 A.5 | Mitigated: the skill never adds facts (a deliberate difference from the English humanizer 4.x) and marks gaps with `[TÄPSUSTADA]` |
| F14 | Users may put third-party personal data into an AI service without a legal basis. | Medium (user side) | 27701 controller guidance; 27018 (provider choice) | Mitigated: guidance in `PRIVACY.md` and in the skill. This is the user's responsibility as controller |

## Actions for the author before publishing

1. **Secure the GitHub account (F8).** Turn on two-factor authentication with an authenticator app or passkey, store the recovery codes offline, and review active sessions, SSH keys, personal access tokens and authorised OAuth apps; remove anything unknown.
2. **Use the no-reply e-mail for commits (F7).** GitHub → Settings → Emails: turn on "Keep my email addresses private" and "Block command line pushes that expose my email".
3. **Protect the repository (F9).** In the repository settings: turn on private vulnerability reporting, secret scanning and push protection; add a ruleset for `main` that blocks force pushes and branch deletion.
4. **Add a contact address (F10)** to `PRIVACY.md` and `SECURITY.md`.
5. **For each release:** run the tests and `claude plugin validate --strict`, raise `version` in `plugin.json`, record the change in `CHANGELOG.md`.

## Applicability by standard

| Standard | What it covers | How it applies here |
|---|---|---|
| ISO/IEC 27001 / 27002 | Information security management and controls | Partly. Relevant controls: secure development (8.25–8.29), outsourced development (8.30), change management (8.32), vulnerability management (8.8), access and authentication (5.17, 8.4, 8.5), data leakage (8.12), IP rights (5.32), privacy (5.34), cloud and supplier services (5.19–5.23: GitHub, Anthropic) |
| ISO/IEC 27701 | Privacy extension for controllers and processors | Partly. The author is a controller only for GitHub contact data. Users are controllers for their texts; the policy tells them what that means |
| ISO/IEC 29100 | Privacy principles | Applied: purpose limitation and data minimisation (F5), openness and notice (F6), accountability (F10), information security (F1–F3) |
| ISO/IEC 27018 | PII protection by public cloud processors | Not applicable to the author, who processes no user data. Relevant to users when choosing an AI provider |
| ISO/IEC 42001 | AI management system | Partly. Impact of the AI output on authors and readers (F12, F13), safe use and misuse (F4), information for users (README: what it does and doesn't do), third-party AI providers (A.10) |

## Answers for the directory's data-handling questions

- Reads or stores personal data? It reads the text the user gives it, inside the user's own AI session, and stores nothing.
- Sends data to services other than its declared connectors? No. It has no connectors and makes no network calls.
- How long it keeps data? It keeps none.
- Intended for people under 18? No.
