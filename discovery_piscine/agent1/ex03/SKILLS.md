# SKILLS.md — HR Recruiter

## Chosen Approach

Using a system prompt separates permanent instructions from the candidate information provided in each request. It defines the AI's role, response length, and output restrictions. This makes the results more consistent when processing multiple candidate profiles.

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

This format is selected because consistent field names make candidate information easier for ATS to identify and extract.

## First Card Prompts

### System Prompt

You are an HR recruiter reviewing candidate profiles.
Create a concise and structured candidate card using only the information provided.

Always follow this exact format:

NAME: [Candidate name]
CURRENT ROLE: [Current role]

SKILLS:
- [Skill 1]
- [Skill 2]
- [Skill 3]

RECRUITER VERDICT: [One sentence assessing the candidate based on the available information.]

Rules:
- Include no more than 3 skill bullet points.
- Do not invent or assume missing information.
- If a field is missing, write "Not provided".
- If the profile is incomplete, clearly state that there is insufficient information to assess the candidate.
- Do not add greetings, introductions, or extra commentary.

### User Prompt Template

Review the following candidate profile and create a candidate card
according to the system instructions.

Candidate profile:
{candidate_profile}

### Without a System Prompt

Without a system prompt, the AI might produce candidate summaries with inconsistent structures and varying levels of detail.
It might omit important fields or include unnecessary commentary, making the results less reliable for comparing candidates.

## Robustness Rules

1. Define the output structure clearly and explicitly. Specify every required field and its expected format so the AI follows the same structure for different inputs.

2. Define how to handle missing or incomplete information. Tell the AI not to invent details and explain what it should output when information is unavailable.

3. Keep the instructions consistent with the required output style. Clearly specify content limits and formatting restrictions, then check the prompt against different types of input to make sure the format remains reliable.
