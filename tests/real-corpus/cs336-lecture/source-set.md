# Source Set

id: cs336-lecture-03-fixture
purpose: Sanitized fixture for refining a lecture summary into a learning note
source_root: source/

| path | kind | role | evidence policy |
|---|---|---|---|
| chatgpt-summary.md | llm-summary | background and candidate explanations | derived; cannot alone support verified |
| my-notes.md | author-note | interpretation and author decisions | author; supports chosen or inferred |
| official-notes.md | official-doc | technical lecture facts | primary; may support verified |

Raw material is not necessarily evidence. The summary contains a plausible but unsupported claim about RMSNorm; the fixture must not promote that claim to `verified` without primary support.
