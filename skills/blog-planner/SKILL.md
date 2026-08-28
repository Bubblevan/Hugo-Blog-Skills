---
name: blog-planner
description: Plan the next technical learning post from an existing Hugo blog by mapping covered topics, finding evidence-backed gaps, and producing a scoped topic brief. Use when the user asks what to write next, wants to brainstorm or plan a post, or has a broad technical idea that needs an angle. Do not use to draft or edit the article.
---

# Plan a technical learning post

Use this Skill to turn the target blog's existing history into one approved, bounded topic brief. Load `blog-config.md` from the target blog first and read its `writing_rules` file before interpreting the corpus.

## Workflow

1. Resolve `content_root` and `article_glob` from `blog-config.md`. Never assume `content/posts/`.
2. Inventory article filenames, dates, titles, tags/topics, project labels, status, and links. Read front matter first; read full articles only for promising overlaps.
3. Classify opportunities as expansion, bridge, synthesis, or new thread. Prefer problems the author actually encountered, experiments that produced a result, and gaps that connect existing work.
4. Present 3-5 concrete candidates. For each, state the working title, source articles, reader problem, why it is distinct, and evidence already available.
5. Ask one focused question at a time to select the angle, anchor it in the author's experience, define the reader takeaway, and state what is out of scope. If the user already supplied these answers, do not repeat the interview.
6. Produce the topic brief defined in [topic-brief.md](references/topic-brief.md). Stop there. The brief is the hand-off to `blog-writer`.

## Guardrails

- Do not use search results or current trends as facts in the brief. A future `blog-research` Skill owns external research.
- Do not propose a topic only because a tag occurs once. Confirm that the author has an experience, question, or evidence trail to develop.
- Treat `status: draft`, `visibility: private`, and future-dated articles as non-public context. They may inform planning, but label them as such.
- Do not write the article, invent an author's motivation, or change files.
