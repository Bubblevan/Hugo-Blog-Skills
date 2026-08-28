---
name: brand-voice
description: Build a reusable writing-style profile from representative technical blog articles and apply it to drafting, editing, or promotion without exposing a personal fingerprint in the public Skill Pack. Use when the user wants consistent author voice or asks the agent to learn the blog's style.
---

# Build a local voice profile

Derive style from the author's real articles, not from generic platform examples. Load `blog-config.md` first and read its `writing_rules`. Keep the profile in the configured local state path, never in this public repository.

## Workflow

1. Select 5-20 representative articles. Prefer recent, finished technical learning posts; include older canonical pieces only when the author requests it. Exclude drafts, private material, imported quotations, code, tables, and generated text from the style sample.
2. Extract observable habits: language mix, sentence and paragraph rhythm, explanation density, first-person use, punctuation, heading style, technical-term handling, evidence density, uncertainty markers, and recurring transitions.
3. Record what the author avoids. Separate stylistic patterns from stance, beliefs, facts, and biographical details. Do not infer a personality from absence of evidence.
4. Write a compact `VOICE PROFILE` using [voice-profile-schema.md](references/voice-profile-schema.md) to the configured local path. If that path is missing, return the profile in the response and ask the user to choose a local destination before persisting it.
5. When drafting or editing, load the latest profile and use it as a constraint after factual accuracy and the blog's explicit rules. Rebuild it when the source corpus or author's preference changes.

## Privacy and integrity

- Do not commit the raw sample set or an unredacted profile to the public Skill Pack.
- Do not add fake warmth, anecdotes, typos, slang, or stronger opinions to make text seem human.
- Never use a voice profile to justify changing technical claims, uncertainty, or author intent.
