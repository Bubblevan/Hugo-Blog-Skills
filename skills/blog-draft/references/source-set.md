# Source Set Contract

Raw material is not necessarily evidence. A Source Set records what each input is, why it is present, and what kind of claim it may support.

## Format

```markdown
# Source Set

id: cs336-lecture-03
purpose: CS336 Lecture 3 learning note

| path | kind | role | evidence policy |
|---|---|---|---|
| chatgpt-summary.md | llm-summary | background | derived |
| my-notes.md | author-note | interpretation | author |
| lecture-slides.pdf | official-doc | technical evidence | primary |
| code-snippet.py | source-code | implementation evidence | direct |
```

## Allowed kinds

- `llm-summary`
- `chat-export`
- `author-note`
- `official-doc`
- `paper`
- `source-code`
- `test-log`
- `command-output`
- `commit-diff`
- `external-article`

## Evidence policy

Use one of these policies for each source:

- `primary`: a named primary or official source can directly support a technical fact;
- `direct`: code, test output, command output, or commit diff directly observed in the project;
- `author`: an explicit author decision or interpretation, suitable for `chosen` or `inferred`;
- `derived`: a summary, transcript, or secondary explanation that may guide Shape but cannot alone upgrade a claim to `verified`;
- `plan`: a TODO or intention, suitable only for `planned`.

Rules:

- `verified` requires `primary` or `direct` evidence, or an explicit trusted-source citation recorded in the Evidence Ledger.
- `chosen` may be supported by `author` material.
- `planned` is supported by `plan` material.
- `llm-summary`, `chat-export`, and other `derived` material may provide keywords, context, and candidate explanations, but cannot alone support `verified`.
- Every path in the manifest must exist under the exact source-set root used by Shape, unless the row explicitly records an external citation.
- Keep the manifest with the source pile. Do not infer provenance from a filename alone.
