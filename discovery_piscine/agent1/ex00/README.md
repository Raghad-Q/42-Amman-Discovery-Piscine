# Exercise 00 — Two Layers, One AI

## System Prompt Observations

### Test A — Everything in One Message

**Prompt:**

You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.

**Result:**

Alice Martin is a marketing professional with 5 years of experience. Her key skills are SEO, copywriting, and project management.

### Test B — System Prompt and User Prompt

**System Prompt:**

You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

**User Prompt:**

Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.

**Result:**

Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.
