# AI capability diagnostic

**A twelve-scenario test of how safely and well someone uses generative AI at work. It measures what people do with an AI output, not what they say they can do, and shows confidence beside capability, because confident but wrong is where AI errors get through.**

**[Try the live demo](https://mleswell-ai.github.io/ai-capability-diagnostic/)** (works on a phone; "See a sample result" shows a finished result straight away)

![Start page with the business scenario set selected, the eight functions to choose from, and the facts: 12 scenarios, 5 competences, a 0 to 20 rubric and 4 risk tiers](docs/screenshots/start-desk-light.png)

## Problem

Most organisations measure AI capability by course completion or a self-rated survey. Neither says whether someone will spot a wrong figure in a fluent summary, keep client data out of the wrong tool, or recognise a use that needs sign-off. Self-ratings are a weak guide to ability: across 41 studies they correlated about r = .33 with measured ability (Freund and Kasten, 2012), and in one study people using AI improved their scores but overestimated them (Fernandes et al.). A change programme needs a baseline it can trust and a way to see which teams need what.

## What I built

A single web page, with no server and no AI inside it, that runs a scenario-based diagnostic and turns the answers into a learning pathway and a team view.

- **Two scenario sets, same five competences.** The **business set** (default) has 12 situations from Fictional Services, a fictional UK professional services firm of about 1,500 staff, covering Audit, Tax, People, Finance and Business Development. The **original set** has 12 general workplace scenarios mapped to education frameworks, unchanged from version 1.
- **Five competences:** protect data, check outputs, direct the tool, judge fit and risk, own the outcome. Each has two or three items.
- **Five item types:** choose the best action, sort what can go into a tool, spot the errors in an AI summary, choose the risk tier, and score a draft on a 0 to 20 rubric with a serious-error check.
- **Confidence on every answer** (Guessing, Unsure, Fairly sure, Certain), so the result separates capability from confidence and flags over-confidence by competence.
- **Critical misses.** Answers that would cause harm if acted on, such as pasting client records into a personal chatbot or signing off an audit test on the tool's say-so, hold the result below the practical standard whatever the total.
- **Risk tiers from real rules.** In the business set the tier questions use Green, Amber, Red and Not permitted, and each answer was computed by running the firm's triage rules (the same rules as the [AI use-case triage tool](https://mleswell-ai.github.io/ai-use-case-triage/)), not set by hand. Feedback names the rules that fired.
- **A pathway ordered by risk:** critical misses first, then over-confidence, then conditions the triage tool set, then the competences the person's function depends on most.
- **A team view** built from result codes people paste in. It shows groups only, never individuals. Groups of fewer than five are combined, and a remainder too small to stand alone is folded into another group, so no one can be found by subtracting one row from the whole-team total. Repeated codes count once. The page states that results are for development, not performance rating.
- **Measurement rounds** withhold feedback, so the same items stay usable at baseline and review.

![Feedback on the audit scenario: a critical miss, the confident-but-wrong flag, the explanation, the sources and the competence mapping](docs/screenshots/b4-feedback-desk-light.png)

## How it fits a change programme

- **Baseline (first 30 days):** everyone takes a measurement round. The share meeting the practical standard is the competence pass rate, and the team view shows where capability is lowest and confidence highest.
- **Targeted enablement:** pathways and the team view point training and checking at specific function and competence pairs rather than generic courses.
- **Governance link:** a use approved with conditions (for example "a qualified professional reviews every output") becomes required learning, flagged until the person's matching competence reaches 70%.
- **Review points:** repeat the measurement round with the same people, matched by result code, and report the same group at both points.

## What it shows

- Measuring capability by testing, with an explicit, stated standard.
- Treating confidence as a risk signal, not a nice-to-have.
- Governance by design: tier answers come from published rules, and team reporting protects individuals.
- Evidence-led design, with each choice cited and the judgement calls labelled.

## Demo link

**[mleswell-ai.github.io/ai-capability-diagnostic](https://mleswell-ai.github.io/ai-capability-diagnostic/)**

- Pick the business set and a function, then start; or press **See a sample result**.
- **Team heatmap** includes an illustrative synthetic team of 38 people. Advisory, Legal and Technology have fewer than five people each, so they appear only as a combined row.
- **Method** shows the framework mapping, scoring rules, judgement calls, limitations and sources.

The full business scenario set, with reference answers, credit for every option and sources, is in [docs/business-scenarios.md](docs/business-scenarios.md).

## Limits

- **A development profile, not a certification.** Two or three items per competence means one answer moves a competence score a long way. Reliability and cut scores have not been tested on a trial group; the next step is a pilot with item analysis and a standard-setting panel.
- **Practice effects.** Retaking identical items raises scores without any change in skill; a meta-analysis of cognitive tests found an adjusted effect of .26, larger with identical forms (Hausknecht et al., 2007). Applied here by analogy. A parallel set of items is needed before treating change between rounds as evidence of impact.
- **Answers are in the page source.** Fine for development use, not for any decision about a person.
- **Result codes are readable.** The team view shows groups only, but the codes themselves are not encrypted: whoever collects them can read each person's scores. Use a collector outside the line management chain. Once any real code is pasted, the illustrative team is switched off so the two views cannot be compared.
- **Reference ratings** for the rubric items are the author's; in use they should be agreed by two trained reviewers.
- **Fictional firm.** The business set's tiers follow Fictional Services' rules; another organisation's rules may place the same use differently.
- **Not tested with users.** The layout follows the earlier tools' patterns and has been checked on desktop, phone and dark mode, but no usability testing has been done.

## Evidence behind the design

| Design choice | Evidence | Strength |
|---|---|---|
| Test performance rather than ask for self-ratings | Freund and Kasten (2012), meta-analysis of 41 studies, Psychological Bulletin 138(2): self-estimates correlate about r = .33 with measured ability | Strong |
| Measure confidence beside capability | Fernandes et al., AI makes you smarter but none the wiser ([arXiv 2409.16708](https://arxiv.org/abs/2409.16708)): N = 246 using AI on reasoning items improved but overestimated their score; not UK, lab tasks | Moderate |
| Scenario (situational judgement) items | Lievens, Peeters and Schollaert (2008), Personnel Review 37(4): predict job performance beyond ability and personality tests; open to practice and coaching | Moderate |
| Spot-the-error items | Dell'Acqua et al. (2023), HBS working paper 24-013, a pre-registered field experiment run with BCG: 758 consultants; on a task outside AI's frontier, those using AI were 19 percentage points less likely to be correct; not UK | Moderate (working paper, industry partner) |
| Critical misses and the confident-but-wrong flag | Parasuraman and Manzey (2010), Human Factors 52(3); Goddard, Roudsari and Wyatt (2012), JAMIA 19(1), systematic review: automation bias affects experts and training alone does not remove it | Strong |
| Business scenario content | UK GDPR Article 9; Data (Use and Access) Act 2025 s.80; ICO guidance on AI and data protection; ICAEW (2026) AI and client data; PCRT (2026) AI guidance; FRC (2025, 2026) AI in audit guidance; SRA (2026) Misuse of AI; Equality Act 2010 s.39; DSIT (2024) Responsible AI in Recruitment; CAP Code. Checked 3 December 2026 | Strong (law, regulators) to moderate (guidance) |
| Business framework mapping | The Alan Turing Institute with DSIT and Innovate UK BridgeAI, [AI Skills for Business Competency Framework](https://www.turing.ac.uk/skills/collaborate/ai-skills-business-framework), version 3.0.0 consultation draft ([Zenodo, 8 December 2025](https://zenodo.org/records/17815185)). The mapping of competences to its dimensions is a judgement call | Moderate |
| Groups under five combined; purpose stated | Government Analysis Function (2026), statistical disclosure control guidance; [ICO (2023), Monitoring workers](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/): be clear about the purpose | Strong for the principle; the number five is a judgement call |
| Tier answers computed by the triage rules | Consistency with the published triage tool | Judgement call |
| 70% standard, 50% floor, 15-point over-confidence flag, function priorities | No source sets these | Judgement calls, stated on the Method page |

## Run it yourself

Open `index.html` in any modern browser. Nothing is sent anywhere; answers are kept in the browser's local storage.

To run the tests (Python 3.9 or later):

```
pip install playwright
python3 -m playwright install chromium
python3 tests/test_diagnostic.py
```

The tests check that the original set is identical to version 1 (`docs/v1`), that every reference answer scores 100% with no critical miss, that each choice item has exactly one full-credit answer, that the business tier answers match the triage rules (`tests/fixtures/rules.json`, version 1.1), that the business answer key matches the reviewed snapshot (`tests/fixtures/business_keys.json`), that the spot-the-error flags match a recomputation from the source table, that the team view never shows a group under five or an individual and cannot be undone by subtraction, that repeated codes count once, that team and individual verdicts agree on 20,000 near-reference answer sets per scenario set, a full walk-through in the browser, no network requests, no sideways scroll on a phone, and no em dashes or common US spellings.

## Changes

See [CHANGELOG.md](CHANGELOG.md).
