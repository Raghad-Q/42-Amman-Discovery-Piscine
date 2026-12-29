# Exercise 01 — Format as a Constraint

## Format Tests

### Test 1 — Labeled Fields

**System Prompt:**

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

**Candidate Profile:**

Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration

**Actual Output:**

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor's degree in Business Administration.
STRENGTHS: Her skills include conflict resolution, CRM tools, and fluent English.
WATCH OUT: No information is provided about the size of the team she managed.

### Test 2 — Bullet List

**System Prompt:**

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

**Candidate Profile:**

Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration

**Actual Output:**

- Sophie Bernard has 3 years of experience as a customer support manager.
- She holds a Bachelor's degree in Business Administration.
- Her skills include conflict resolution and CRM tools.
- She is fluent in English.

### Test 3 — One-line Verdict

**System Prompt:**

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

**Candidate Profile:**

Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration

**Actual Output:**

SHORTLIST: Sophie has 3 years of customer support management experience, fluent English, and relevant skills in conflict resolution and CRM tools.

### Recommendation

The labeled fields format is the most suitable for ATS because it uses consistent field names that make candidate information easier to identify and extract.
It also separates the candidate's profile, strengths, and missing information into clear sections.

## User Prompt Template

In the previous project, `article.py` used a fixed `USER_PROMPT` for processing an article, while `profile.py` uses a `USER_PROMPT_TEMPLATE` containing the `{candidate_profile}` placeholder, which is automatically replaced with the actual candidate profile before each API request.
This allows the same prompt structure to be reused for multiple candidates without manually rewriting the user prompt for each candidate.
