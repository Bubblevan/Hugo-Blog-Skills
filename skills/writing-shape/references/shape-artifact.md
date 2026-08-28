# Shape artifact contract

The shape artifact is a planning hand-off, not article prose. It may be created incrementally, but it must keep approved decisions visible and must never hide missing evidence behind polished language.

## Required sections

```markdown
# Shape: <working title>

## Status
- state: proposed | approved | superseded
- last reviewed: <date>

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| <relative source path> | <64-hex digest> |

## Working title
...

## Thesis
...

## Audience prerequisites
- ...

## Candidate openings
### Option A — <opening label>
- anchor evidence:
- reader promise:
- thesis:
- overclaiming risk:

### Option B — <opening label>
...

## Approved structure
### 1. <section title>
- purpose:
- reader question:
- evidence references:
- claim states: verified | inferred | chosen | planned | unknown
- format: prose | list | table | callout | diagram | code
- gap or limitation:

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | <claim or decision> | verified | <source path> | <heading/line/command> |

## Grounded concepts
- concept — evidence reference — state

## New concepts to ground later
- concept — why needed — prerequisite/evidence needed

## Missing material
- ...

## Out of scope
- ...

## Format decisions
- ...

## Author decisions needed
- ...
```

## Contract rules

- `working title`, `thesis`, `audience prerequisites`, candidate openings, approved structure, grounded concepts, evidence references, missing material, out-of-scope items, and format decisions are mandatory.
- `source snapshot` must contain a complete SHA-256 manifest for every source file used by the shape decision. A single summary hash is insufficient.
- Every approved section needs a purpose and either an evidence reference or an explicit gap.
- The evidence ledger is mandatory and must map every material claim or decision to a state and a concrete source locator.
- `verified`, `inferred`, `chosen`, `planned`, and `unknown` must retain their meanings from [claim-state.md](./claim-state.md).
- The grounding ledger must use the vocabulary and evidence mapping from [grounding-ledger.md](./grounding-ledger.md) and [evidence-ledger.md](./evidence-ledger.md).
- Evidence references point to a source fragment, file, command, log, citation, or author decision. A vague “research” label is not enough.
- An approved structure may be approved while individual sections still contain `planned` or `unknown` items. Approval means the path is accepted, not that the article is true or complete.
- Keep the complete source snapshot so later Skills can detect that the raw material changed. Any mismatch means Shape must be rerun before Beats begins.
