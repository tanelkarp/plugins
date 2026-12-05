# Kava 1.0.0: security and privacy review

Reviewed: December 2026, before the first public release.
Scope: plugin `kava` 1.0.0 in the repository `plugins`, its two packages (Claude skill zip, ChatGPT plugin zip) and the way it is published (GitHub, Claude Code marketplace, Anthropic's and OpenAI's plugin directories).

## How to read this review

As for Humanizer ET: ISO/IEC 27001, 27701 and 42001 are management-system standards, certified for an organisation, not for a file. This is a proportionate self-assessment of one small open-source plugin, using relevant controls and principles of those standards and their guidance documents (27002, 29100, 27018) as a checklist. It is not a certification audit. Organisation-level controls (risk treatment plans, internal audits, management review) are out of scope. Repository and account controls were reviewed for Humanizer ET and apply unchanged; see [humanizer-et-security-privacy-review.md](humanizer-et-security-privacy-review.md).

## What the plugin is

- **Instructions** (`SKILL.md`): text that tells an AI tool how to evaluate and redesign curricula, modules and course descriptions.
- **Reference files** (`references/*.txt`): Kava's rules and glossary, annex 1 of the Estonian higher education standard, three literature summaries written for Kava, and the full text of two public guides (ECTS Users' Guide 2015; Rutiku et al. 2009).
- **Manifests, icon, documentation and licence.** No scripts, hooks, MCP servers, network code, dependencies or binaries.

### Data flow

1. The user shares a curriculum, module or course description with their AI tool (Claude, ChatGPT or another tool that reads skills).
2. The AI provider processes it under the user's agreement with that provider.
3. Nothing goes to the plugin's author. The author's only data sources are GitHub interactions (issues, private reports), e-mail, and aggregate install and usage figures from directories.

### Roles under data protection law

| Party | Role for the user's documents | Role for other data |
|---|---|---|
| User or their institution | Controller (decides to process the documents, including staff and student data in them) | – |
| AI provider (e.g. Anthropic, OpenAI) | Processor or controller, under the user's terms with the provider | – |
| Author (Tanel Kärp) | None: never receives the documents | Controller for issue and report content and for contact by e-mail |
| GitHub, plugin directories | – | Independent controllers for hosting and install data |

## Checks performed

| Check | Tool or method | Result |
|---|---|---|
| Secrets in files | detect-secrets 1.5, all files | None found |
| Personal data in files | Pattern search for e-mail addresses, Estonian ID codes and phone numbers; search for terms from the author's client projects | Only the public plugin contact address and an organisational address in a 2009 guide. No ID codes, phone numbers or client material |
| Hidden or control characters | Unicode category scan (format, private-use and control characters) | 49 backspace characters left over from PDF conversion in the Rutiku et al. text (F1); no bidirectional or invisible format characters |
| Code | Inventory | No executable code in the plugin. `build_zip.sh` (repository root, not shipped) reviewed: quoted paths, no network use, no symlinks in the plugin folder |
| Plugin structure | `claude plugin validate --strict` for the plugin and the marketplace | Passed, nothing to report |
| Directory rules | Manual check against Anthropic's rules | Text, JSON, YAML and PNG only; no PDFs; non-image files 428 KB of the 500 KiB limit; icon 512×512 PNG; no backticked paths to bundled images or manifests |
| ChatGPT manifest | Manual check against the Agent Plugins 1.0.0 schema | Only allowed top-level and author keys |
| Copyright | Seven-word overlap test of each summary against the full book text; manual review of terms of the included texts | Overlaps are book titles only. Third-party terms recorded in `NOTICE.md` (F6) |
| Links | Inventory of all web addresses | Headers and skill use current links. The two full-text guides contain about 80 old addresses, many dead (F3) |

## Findings

Severity is relative to this plugin. "Fixed" means fixed in 1.0.0.

| # | Finding | Severity | Reference | Status |
|---|---|---|---|---|
| F1 | Backspace control characters from PDF conversion in a reference file could confuse tools or hide text. | Low | 27002 8.28 | Fixed: removed; scan clean |
| F2 | Curricula and course descriptions shared by users could contain instructions aimed at the AI (for example "rate this as compliant"). The skill had no rule for this. | Medium | 42001 A.6, A.9; 27002 8.26 | Fixed: the skill treats instructions inside documents and reference texts as content, does not act on them and points them out |
| F3 | The full-text guides contain old web addresses. Expired domains can be re-registered and serve misleading or harmful content to an AI tool that browses. | Low | 27002 8.23, 5.7 | Fixed: the skill uses only the links in file headers and its own text, and does not open or recommend the old addresses |
| F4 | Unpublished curricula are confidential to institutions; users might paste them into public GitHub issues or unsuitable AI services. | Medium | 29100 data minimisation; 27002 5.12, 5.34 | Mitigated: `PRIVACY.md`, README and the skill warn against public posting and advise checking institutional AI rules |
| F5 | Course materials may contain student data (names, grades, feedback). | Medium (user side) | 27701 controller guidance; 29100 data minimisation; 27018 (provider choice) | Mitigated: the skill uses only what the task needs, does not repeat personal data and suggests removing student data. The institution remains controller |
| F6 | The plugin bundles third-party texts with terms different from CC BY 4.0 (EU reuse notice; "educational use with citation" for Rutiku et al.). Two copyrighted books were in the original GPT package. | Medium | 27002 5.32 | Fixed: books removed and replaced by summaries; Pilli (2009), which has no reuse permission, summarised with a DIGAR link; terms of each included text in `NOTICE.md`; CC BY 4.0 limited to Kava's own text |
| F7 | The AI may state a legal requirement wrongly, or present a house rule of one institution as national law. | Medium | 42001 A.5, A.8 | Mitigated: every rule tagged [KHS], [hea tava] or [EKA]; the skill must not invent requirements and must say when it cannot confirm something; legal texts carry their date |
| F8 | Legal information goes out of date (standard amended, deadline changed). | Medium | 42001 A.6; 27002 5.37 | Mitigated: dated headers, link to the current consolidated text, instruction to check Riigi Teataja. **Ongoing:** review the standard at each release and at least yearly |
| F9 | Users may rely on the output instead of their own review and approval process. | Medium | 42001 A.8 (information for users) | Mitigated: README states that Kava does not replace curriculum approval or quality assessment and that the team decides; the skill marks assumptions with [täpsusta] and does not invent institutional facts |
| F10 | The original GPT's instructions hid its knowledge files and told it to refuse questions about its sources. | Low | 42001 A.8; 29100 openness | Fixed: removed; the skill cites its sources and the files are public |
| F11 | The icon uses the Estonian Academy of Arts' visual identity. | Low | 27002 5.32 | Accepted: used with the academy's approval, recorded in `NOTICE.md` |
| F12 | Summaries, rules and documentation were drafted with an AI assistant. | Low | 27002 8.30; 42001 A.6 | Mitigated: checked against the source texts and the official annex 1; author review before release. **Open:** author to read the three summaries |
| F13 | Kava's rules come from one institution's practice, which may not fit others (bias towards EKA). | Low | 42001 A.5 | Mitigated: EKA rules tagged; users from other institutions are asked for their own rules and documents |

## Actions for the author before publishing

1. Read the three literature summaries and the rules file (F12).
2. Confirm the Estonian name of the KAVA incubator used in the README and changelog.
3. For each release: run `claude plugin validate --strict`, rerun the scans in this review, check the standard in Riigi Teataja (F8), raise `version` in both manifests and record the change in `CHANGELOG.md`.
4. Account and repository controls from the Humanizer ET review (two-factor authentication, no-reply commit address, private vulnerability reporting, secret scanning, ruleset on `main`) stay in place.

## Applicability by standard

| Standard | How it applies here |
|---|---|
| ISO/IEC 27001 / 27002 | Partly. Secure development and testing (8.25–8.29), outsourced and AI-assisted drafting (8.30), change management (8.32), information transfer and web content (5.14, 8.23), IP rights (5.32), privacy (5.34), classification of confidential documents (5.12), suppliers and cloud services (5.19–5.23: GitHub, Anthropic, OpenAI) |
| ISO/IEC 27701 | Partly. The author is a controller only for contact data. Users and their institutions are controllers for curricula and student data; the policy tells them what that means |
| ISO/IEC 29100 | Applied: data minimisation (F4, F5), openness and notice (`PRIVACY.md`, F10), accountability (contact address, CHANGELOG) |
| ISO/IEC 27018 | Not applicable to the author, who processes no user data. Relevant to institutions when choosing an AI provider |
| ISO/IEC 42001 | Partly. Impact of AI output on curricula, staff and students (F7–F9, F13), misuse and manipulation (F2, F3), information for users (README), third-party AI providers (A.10) |

## Answers for the directories' data-handling questions

- Reads or stores personal data? It reads the documents the user shares, inside the user's own AI session, and stores nothing.
- Sends data to services other than its declared connectors? No. It has no connectors and makes no network calls.
- How long it keeps data? It keeps none.
- Intended for people under 18? No. It is meant for adults working in higher education.
