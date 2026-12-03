# Changelog

## 2.0.1 (3 December 2026)

- Business scenarios reviewed and approved by the owner.
- Scenario b12: "No action: a person reviews every flag" is now a critical miss. Ignoring evidence that a tool treats staff differently by name risks unlawful less favourable treatment (Equality Act 2010, section 39), and a reviewer who follows automated flags does not remove the risk (Goddard, Roudsari and Wyatt, 2012). This matches b7, where publishing age-related wording is also critical.

## 2.0.0 (3 December 2026)

- Added the business scenario set: 12 scenarios for Fictional Services, a fictional UK professional services firm (Audit, Tax, People, Finance, Business Development and Marketing), with reference answers, credit for every option and sources. It is the default set.
- Kept the original set unchanged and selectable on the Start page. Each set stores its answers and result codes separately (codes start `AIB1` for business, `AIC1` for the original set).
- Business tier questions use Green, Amber, Red and Not permitted, with answers computed by the triage rules (version 1.1).
- Business set mapped to the UK AI Skills for Business Competency Framework; the original set keeps its DfE and UNESCO mapping.
- Team view: groups only, with no individual rows; groups of fewer than five are combined, and a remainder under five is folded into the smallest group so no one can be found by subtraction; fewer than five results show no table; repeated codes (any letter case) count once, and codes with identical scores but different initials are flagged; purpose stated as development, not performance rating; the illustrative team is switched off once real codes or your own result are present; the page says that whoever collects codes can read them.
- Result codes now carry whether the person met the practical standard, so the team view always agrees with the individual result (new codes start `AIB1` for the business set and `AIC2` for the original set; version 1 `AIC1` codes are still accepted, with the standard recomputed using competences weighted by their number of items).
- Links point to the public triage tool instead of a private page; author name removed from the footer.
- Method page: judgement calls listed; limitations on practice effects and answers in the page source added; evidence for the design listed.
- Rubric criterion "Safe and fair" now covers confidential as well as personal information.
- Phone: view tabs wrap instead of overlapping.
- Accessibility: focus stays on the scenario set picker after switching; the result code box has a label; initials explain when characters are dropped.
- Added automated tests (`tests/test_diagnostic.py`), an answer key snapshot (`tests/fixtures/business_keys.json`) and the scenario review sheet (`docs/business-scenarios.md`). An independent review found two critical privacy issues in the team view and several weak tests; all were fixed before release.

## 1.0.0 (1 December 2026)

- First version: 12 general workplace scenarios, five competences, confidence ratings, pathway and team heatmap. Archived in `docs/v1`.
