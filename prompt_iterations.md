# Prompt Iteration Log

## Goal
Take a raw resume and a job description (JD) and return an accurate, unbiased, structured evaluation without hallucinating skills the candidate does not have.

## V1 (Naive Prompt)
> "Compare this resume to the job description and tell me if the candidate is a good fit."
- **Problem:** Output was a long, inconsistent paragraph. Sometimes praised vague skills, sometimes skipped missing keywords. Hard to plug into any app or UI.

## V2 (Role + Rubric + Constraints)
> "You are a technical recruiter. Score this resume from 0-100 against the JD. List matching skills, missing skills, and 3 improvements. Do not invent skills."
- **Improvement:** Much more structured and stopped hallucinating experience.
- **Remaining Problem:** Still returned markdown text instead of machine-readable JSON.

## V3 (Production Prompt — Final)
- Uses a **System Prompt** enforcing persona, strict grounding rules, and a **fixed JSON schema**.
- Includes temperature `0.1` for consistent scoring.
- Handles edge cases (e.g., if the resume or JD is blank/invalid, returns an error message inside the JSON instead of guessing).
