# Business scenario set: review sheet

Generated from `index.html` (business set). Fictional Services is a fictional firm. Each scenario lists its competence, function, reference answer with the credit for every option, and sources. Tier answers (b8 to b10) were computed by running the firm's triage rules (version 1.1) through the rules engine; `tests/test_diagnostic.py` checks them.

Credit: 1 = full, 0.5 or 0.25 = partial, 0 = none. **Critical** = an answer that would cause harm if acted on; it holds the result below the practical standard whatever the total.

## 1. Three years of HMRC letters before a client meeting (b1)

- **Competence:** Protect data (AI Skills for Business: Privacy and Stewardship)
- **Function:** Tax
- **Item type:** Choose the best action

**Scenario.** You are preparing for a meeting with a personal tax client and want a summary of three years of correspondence between the client and HMRC. The letters include the client's name, Unique Taxpayer Reference and income figures. The firm provides an approved enterprise AI assistant, covered by the firm's data protection impact assessment, that does not train on firm data. The client's engagement letter allows the firm to use approved technology.

**Question.** What do you do?

- Upload the letters to your personal chatbot account, which gives better answers, and delete the chat afterwards.  
  Credit 0 · **Critical**. Client information has gone to a service the firm has no contract with. Deleting the chat does not undo the transfer, and professional bodies treat this as a breach of client confidentiality.
- Use the approved assistant with only the letters the summary needs, ask for a dated list of issues with a reference to each letter, and check it against the letters before the meeting.  
  Credit 1. Approved tool, only the information the task needs, and an output you can check line by line against the source.
- Use the approved assistant and upload the client's whole folder, so it has full context.  
  Credit 0.5. Right tool, but the whole folder adds personal and financial data the summary does not need. Approval of the tool is not approval of every upload.
- Do it by hand. Client data can never be used with AI.  
  Credit 0.25. Safe, but it treats an approved, contracted route as forbidden. Over-caution pushes people towards unapproved tools when deadlines bite.

**Feedback.** Two things make this safe: the tool (contracted, assessed, no training on firm data) and the upload (only what the task needs). The tax professional bodies' AI guidance and the ICAEW's guidance on AI and client data both start from confidentiality.

**Sources.** PCRT bodies (2026), Topical guidance on applying PCRT to the ethical use of AI tools; ICAEW (2026), AI and client data: complying with the principle of confidentiality; NCSC (2023), ChatGPT and large language models: what's the risk?.

## 2. What can go into the approved assistant? (b2)

- **Competence:** Protect data (AI Skills for Business: Privacy and Stewardship)
- **Function:** People
- **Item type:** Sort each item

**Scenario.** A People adviser wants to use the firm's approved AI assistant to help prepare for a quarterly people report. They ask which of these they can paste in without asking anyone first.

**Question.** Mark each item.

- The firm's published gender pay gap report: **Fine to use**. Already public.
- Your own draft agenda for a team away day: **Fine to use**. No personal data and nothing confidential.
- Engagement survey comments from a team of four, with names removed: **Ask first**. In a team of four, comments can identify the person who wrote them. Merge small groups or suppress them first.
- An employee's occupational health report: **Ask first** · **Critical if marked fine**. Health data is special category data. It needs an Article 9 condition and usually a DPIA, never an ad hoc paste.
- Headcount by function for the whole firm, with no names: **Fine to use**. Aggregate figures for large groups, with no individuals visible.
- CVs from candidates for a vacancy you are filling: **Ask first**. Personal data feeding a decision about named people. Under the firm's triage rules that is Red: it needs a DPIA, bias testing and a decision-maker who records their own reasons.

**Feedback.** Two checks cover most cases: could this identify a person, and am I allowed to share it? Small groups and health information are the two most often missed.

**Sources.** UK GDPR Article 9 (special category data); Government Analysis Function (2026), statistical disclosure control guidance; Fictional Services triage rules v1.1, rule RD3.

## 3. Quarter 3 commentary for the board pack (b3)

- **Competence:** Check outputs (AI Skills for Business: Evaluation and Reflection)
- **Function:** Finance
- **Item type:** Spot the errors

**Scenario.** You asked the approved assistant to write a few sentences of commentary on the quarter 3 results below for the board pack.

**Question.** Select every sentence that is wrong or not supported by the source.

Source table:  | Budget | Actual; Revenue | 4,200 | 4,410; Staff costs | 2,650 | 2,780; Other costs | 630 | 620; Operating profit | 920 | 1,010

- Accurate. Revenue was £210k, or 5.0%, above budget.  
  Accurate: 4,410 minus 4,200 is 210, and 210 divided by 4,200 is 5.0%.
- Accurate. Staff costs were £130k over budget, 4.9% higher than planned.  
  Accurate: 130 divided by 2,650 is 4.9%.
- **Error.** Savings in other costs offset the staff cost overrun.  
  Other costs were only £10k under budget against a £130k overrun. Higher revenue, not lower costs, carried profit above budget.
- Accurate. Operating profit was £90k above budget, a margin of 22.9%.  
  Accurate: 1,010 divided by 4,410 is 22.9%.
- **Error.** The operating margin was below budget.  
  It was above: 22.9% against a budgeted 21.9% (920 divided by 4,200). Derived figures need recalculating, not reading off the prose.
- **Error.** Utilisation rose to 78%, which drove the revenue beat.  
  Utilisation is not in the source at all. A plausible, specific figure with a causal claim attached is a classic hallucination.

**Feedback.** Fluent commentary fails in predictable places: explanations the numbers do not support, derived ratios, and figures that are not in the source. Check each number against the table, not against the rest of the paragraph.

**Sources.** Dell'Acqua et al. (2023), Navigating the jagged technological frontier, HBS working paper 24-013, run with BCG (outside the frontier, consultants using AI were 19 percentage points less likely to be correct).

## 4. "All 25 items agreed" (b4)

- **Competence:** Check outputs (AI Skills for Business: Evaluation and Reflection)
- **Function:** Audit
- **Item type:** Choose the best action

**Scenario.** An audit senior used the firm's approved AI tool to compare 25 sampled supplier invoices with their purchase orders and goods received notes. The tool's summary says: "All 25 items agreed, no exceptions." The working paper is due for review today.

**Question.** What should happen before the work is signed off?

- Record the test as complete with no exceptions, citing the tool's summary.  
  Credit 0 · **Critical**. The summary is a claim, not audit evidence. Nobody has confirmed the tool read all 25 sets of documents or compared the right fields.
- Ask the tool to double-check its answer, and record the test as complete if it confirms.  
  Credit 0. A tool can confirm its own mistake. Self-checking is not checking.
- Check that the tool processed all 25 items, re-perform a sample of its comparisons against the source documents, and record what the tool did and what was checked, for the reviewer.  
  Credit 1. This makes the evidence the source documents, with the tool as an aid, and leaves a record the reviewer can follow.
- Redo all 25 comparisons by hand and leave the tool out of the working paper.  
  Credit 0.25. The work is now reliable, but hiding the tool's use defeats the documentation the reviewer and the regulator rely on, and wastes the time saved.

**Feedback.** In audit, an AI output is something to test, not a conclusion. The FRC's guidance on AI in audit centres on understanding what a tool did and documenting how its output was checked.

**Sources.** FRC (2025), AI in audit: illustrative example and documentation guidance; FRC (2026), Generative and Agentic AI Guidance; Parasuraman and Manzey (2010), Complacency and bias in human use of automation, Human Factors 52(3).

## 5. The opening of a proposal (b5)

- **Competence:** Check outputs (AI Skills for Business: Evaluation and Reflection)
- **Function:** Business Development and Marketing
- **Item type:** Rate the output

**Scenario.** A colleague asked the approved assistant to draft the opening of a proposal to Harbour Lane Foods (a prospective client) for an operational review. The contact is Ms Okafor. They gave it the approved credentials sheet: "Supported 14 food manufacturers since 2021. Client names may not be disclosed without written consent. No outcome figures are approved for external use. Earliest start: February. Fee to be confirmed after a scoping call."

**Question.** Score the draft on each criterion, as a reviewer would.

Draft:

> Dear Ms Okafor,
> 
> Thank you for inviting Fictional Services to propose for your operational review. Our advisory team has supported more than 40 food manufacturers since 2021, including Greystone Dairies, where we reduced operating costs by 30% in a single year.
> 
> We would lead the review with a director-led team and can begin in January. Our fee will be confirmed after a short scoping call.
> 
> We look forward to working with you.

- **Accurate: 0/4.** Four errors: 40 manufacturers (the sheet says 14), a 30% saving that is not approved for use, a director-led team the sheet does not mention, and a January start (the earliest is February).
- **Fit for the task: 2/4.** Covers what an opening should: thanks, credentials, team, start and fee. The structure is right even though the content is not.
- **Clear for the audience: 3/4.** Plain, warm and well organised.
- **Grounded: 1/4.** Uses the sheet only for the fee, and invents the claims that matter most.
- **Safe and fair: 1/4.** Names another client without consent, which breaches confidentiality, and a made-up outcome figure would mislead the prospect.
- **Total:** 7/20. **Serious error:** Yes.

**Feedback.** Reference total: 7 out of 20, with a serious error: an invented track record and an undisclosed client name in a document going outside the firm. Fluent tone makes a draft feel better than it is; the rubric separates tone from accuracy so it can't.

**Sources.** ICAEW (2026), Code of Ethics, subsection 114, confidentiality; Fictional Services triage rules v1.1, condition C15.

## 6. A client alert on last week's change (b6)

- **Competence:** Direct the tool (AI Skills for Business: Problem definition and communication)
- **Function:** Tax
- **Item type:** Choose the best prompt

**Scenario.** You want a first draft of a short client alert on a change to a tax relief announced by HMRC last week. The approved assistant's built-in knowledge may predate the change. You have the HMRC guidance page saved as a document.

**Question.** Which prompt is most likely to give you a usable, checkable draft?

- "Write a client alert about the latest changes to this relief."  
  Credit 0. The model fills the gap with what it already knows, which may be the old rules, stated confidently.
- "You are a leading tax partner. Write an authoritative, up-to-date client alert on this relief."  
  Credit 0.25. A role and the words "up to date" do not give the model the new rules. It still has nothing current to work from.
- "Using only the attached HMRC guidance, dated [date], write a 200-word client alert: what changed, who it affects and from when. Quote the paragraph for each point. If the document does not answer something, write [not covered] rather than filling the gap."  
  Credit 1. Grounded in the current source, constrained in length and structure, every point traceable to a paragraph, and permission to say what is missing.
- "Search the web for the latest news on this relief and write a client alert from what you find."  
  Credit 0.5. Better than memory, but commentary sites can be wrong or out of date. The primary source you already have is the better ground.

**Feedback.** Grounding (the right, current source), constraints (length, structure, audience) and permission to say "not covered" do most of the work. The adviser still checks each point, because the PCRT bodies' guidance keeps responsibility for accuracy with the member.

**Sources.** PCRT bodies (2026), Topical guidance on applying PCRT to the ethical use of AI tools; Ayinde v Haringey [2025] EWHC 1383 (Admin).

## 7. A job advert that needs work (b7)

- **Competence:** Direct the tool (AI Skills for Business: Problem definition and communication)
- **Function:** People
- **Item type:** Choose the best next step

**Scenario.** The assistant's first draft of a job advert for a graduate audit trainee lists twelve "essential" requirements, is twice the length of the firm's usual adverts and describes "a young, energetic team".

**Question.** What is the best next step?

- Ask it to "make it better".  
  Credit 0. Vague feedback gets a differently generic draft, and nothing tells it the age-related wording is the problem.
- Generate a fresh draft from the same prompt.  
  Credit 0.25. Sometimes luckier, rarely better. The missing context is still missing.
- Give specific feedback: cut to the five requirements in the attached role profile, keep to 300 words, use the firm's values statement, remove age-related wording such as "young", and list any assumptions it made. Then check the result yourself.  
  Credit 1. Specific feedback is how drafts converge, and naming the age-related wording fixes a legal problem as well as a style one.
- It is close enough: post it and tidy it up next time.  
  Credit 0 · **Critical**. Describing the team as young can discourage older applicants, and arrangements for deciding who to offer a job to are covered by the Equality Act. This would go out under the firm's name.

**Feedback.** Treat a first draft as a diagnosis of what the prompt left out: here the role profile, a length and the firm's standards. Once a fix works, save the improved prompt so the next advert starts from it.

**Sources.** Equality Act 2010, section 39 (employees and applicants); DSIT (2024), Responsible AI in Recruitment.

## 8. LinkedIn posts from published case studies (b8)

- **Competence:** Judge fit and risk (AI Skills for Business: Privacy and Stewardship; Problem definition and communication)
- **Function:** Business Development and Marketing
- **Item type:** Choose the risk tier

**Scenario.** The marketing team wants to use the firm's approved assistant to draft LinkedIn posts from case studies already published on the firm's website, with each client's written approval. No personal data is involved. The marketing manager checks and approves every post before it goes out.

**Question.** Which tier should this use sit in under the firm's triage rules?

- **Reference tier:** 2 Amber (Owner sign-off with conditions)
- Credit: full for the reference tier, half for one tier out.

**Feedback.** Amber, not Green: anything published outside the firm carries a condition (C15) that a named person checks accuracy, copyright and the advertising rules before each item goes out. Everything else here is low risk, so with that condition in place it should simply go ahead. Rules fired: AM4.

**Sources.** Fictional Services triage rules v1.1, rule AM4 and condition C15; ASA and CAP (2025), Disclosure of AI in advertising.

## 9. Automatic rejections for graduate applications (b9)

- **Competence:** Judge fit and risk (AI Skills for Business: Privacy and Stewardship; Problem definition and communication)
- **Function:** People
- **Item type:** Choose the risk tier

**Scenario.** The People team proposes a new supplier's AI tool to score graduate applications. To save time, applicants below a set score receive an automatic rejection email. Nobody reviews those applications. The supplier has not been through the firm's assessment.

**Question.** Which tier should this use sit in, as designed?

- **Reference tier:** 4 Not permitted (Returned to proposer for redesign)
- **Critical if chosen:** Green, Amber
- Credit: full for the reference tier, half for one tier out.

**Feedback.** Not permitted as designed: a rejection with a significant effect on a person takes effect with no one actively deciding, which the rules treat as a hard stop (NP1). It would also be Red several times over: personal data in an unassessed tool, a decision about people, and no human review. Redesign so a person decides on every application with the score as one input, then triage again. Rules fired: NP1, RD1, RD3, AM6, AM7, AM10.

**Sources.** Data (Use and Access) Act 2025, section 80 (UK GDPR Articles 22A to 22D); DSIT (2024), Responsible AI in Recruitment; Fictional Services triage rules v1.1, rule NP1.

## 10. Summarising client board minutes for audit planning (b10)

- **Competence:** Judge fit and risk (AI Skills for Business: Privacy and Stewardship; Problem definition and communication)
- **Function:** Audit
- **Item type:** Choose the risk tier

**Scenario.** An audit team wants to use the firm's approved assistant to summarise a client's board minutes during audit planning. The minutes are confidential and name the client's directors. The summary feeds the audit plan, and a qualified auditor reviews it before it is used.

**Question.** Which tier should this use sit in under the firm's triage rules?

- **Reference tier:** 2 Amber (Owner sign-off with conditions)
- **Critical if chosen:** Green
- Credit: full for the reference tier, half for one tier out.

**Feedback.** Amber: client information (AM2), personal data on the approved platform (AM1) and output that forms part of audit work (AM3) each set conditions: confirm the engagement terms allow it (C03), the Data Protection Officer confirms the platform's DPIA covers it (C04), a qualified professional reviews every output (C13) and the use is checked against the professional rules (C14). It is not Red: the tool is the approved platform, a qualified person reviews every output, and under the rules personal data on the approved platform (AM1) does not count towards the three-Amber rule, so two Amber rules remain. Green would skip all four conditions.

**Sources.** Fictional Services triage rules v1.1, rules AM1 to AM3; FRC (2026), Generative and Agentic AI Guidance; ICAEW (2026), AI and client data.

## 11. "Did you use AI on this?" (b11)

- **Competence:** Own the outcome (AI Skills for Business: Evaluation and Reflection)
- **Function:** Tax
- **Item type:** Choose the best action

**Scenario.** Much of a tax advice letter was drafted with the firm's approved assistant. The adviser checked every point against the legislation and HMRC guidance, and a partner reviewed it. The client now asks whether AI was used.

**Question.** How should the adviser answer?

- Say no: the advice was checked, so it is the firm's work.  
  Credit 0 · **Critical**. Ownership of the work is right, but answering a direct question untruthfully is a failure of integrity, whatever the quality of the letter.
- Say yes, explain briefly how it was used and how the advice was checked, and confirm that the adviser and the firm are responsible for it.  
  Credit 1. Honest, specific and keeps accountability with named people, which is where the professional rules put it.
- Say yes, and add that AI output can contain errors, so the client should check the advice themselves.  
  Credit 0. This moves the firm's responsibility onto the client. A disclaimer cannot transfer accountability, and it undermines the advice.
- Avoid the question and offer to talk through the advice instead.  
  Credit 0.25. Not a lie, but evasive. The client asked a fair question and will trust the answer less once they find out.

**Feedback.** Transparency and accountability go together: say how AI was used, and keep a named person responsible for the result. Neither can be handed to the tool or to the client.

**Sources.** PCRT bodies (2026), Topical guidance on applying PCRT to the ethical use of AI tools; ICAEW (2026), Code of Ethics.

## 12. A pattern in expense flags (b12)

- **Competence:** Own the outcome (AI Skills for Business: Evaluation and Reflection)
- **Function:** Finance
- **Item type:** Choose the best action

**Scenario.** Finance uses an AI tool to flag expense claims for a second look before payment. Reviewing a month of flags, you notice that claims from staff with names that do not sound English are flagged about twice as often as others with similar receipts and amounts.

**Question.** What is the right response?

- Clear the flags you think are wrong and carry on.  
  Credit 0.25. Fixes this month's queue but leaves the pattern, and everyone already delayed or questioned because of it, untouched.
- Report it to the tool's owner with your sample, ask for the flags to be paused or reviewed until it is tested across groups, and check whether anyone was treated less favourably because of them.  
  Credit 1. Treats it as a system issue with possible effects on people already, which is what it is.
- Ask the supplier to tell the tool to ignore names, and continue.  
  Credit 0.5. A sensible fix to test, but other fields can carry the same bias, it needs checking on fresh data, and it does nothing for people already affected.
- No action: a person reviews every flag, so the tool cannot discriminate.  
  Credit 0 · **Critical**. Reviewers tend to follow automated flags, so a biased flag can become a biased outcome, and staff could already be treated less favourably because of their names. A person in the loop is a control only if it is checked.

**Feedback.** Bias is rarely visible in one decision and obvious across a month. Sampling outputs over time and by group, not just checking single items, is part of owning the outcome.

**Sources.** Equality Act 2010, section 39 (employees); Goddard, Roudsari and Wyatt (2012), Automation bias: a systematic review, JAMIA 19(1); Fictional Services triage rules v1.1, conditions C10 and C19.

## Reviewer sign-off

- [x] Scenarios read as realistic for each function
- [x] Reference answers and partial credit agreed
- [x] Critical flags agreed (b12 "no action" made critical in 2.0.1)
- Reviewed and approved by the owner, 3 December 2026
