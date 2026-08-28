# Source Set

id: hi-agent-a2a-recap-fixture
purpose: Sanitized fixture for turning a coding session into an implementation recap
source_root: source/

| path | kind | role | evidence policy |
|---|---|---|---|
| chat-export.md | chat-export | context and future intentions | derived; cannot alone support verified |
| design-notes.md | author-note | implementation decision | author; supports chosen |
| commit-summary.md | commit-diff | changed implementation surface | direct; supports verified implementation facts |
| pytest-output.txt | test-log | observed test result | direct; supports verified test facts |
| todo.md | author-note | future work | plan; supports planned |

Raw material is not necessarily evidence. A future intention in chat or a TODO is not an implemented feature.
