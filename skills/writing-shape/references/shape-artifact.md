# Shape artifact contract

The shape artifact is a planning hand-off, not article prose. It may be created incrementally, but it must keep approved decisions visible and must never hide missing evidence behind polished language.

## Required sections

```markdown
# Shape: <working title>

## Status
- state: proposed | approved | superseded
- source snapshot: <path/hash summary>
- last reviewed: <date>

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
- Every approved section needs a purpose and either an evidence reference or an explicit gap.
- `verified`, `inferred`, `chosen`, `planned`, and `unknown` must retain their meanings from [../../../contracts/claim-state.md](../../../contracts/claim-state.md).
- Evidence references point to a source fragment, file, command, log, citation, or author decision. A vague “research” label is not enough.
- An approved structure may be approved while individual sections still contain `planned` or `unknown` items. Approval means the path is accepted, not that the article is true or complete.
- Keep the source snapshot so later Skills can detect that the raw material changed.
