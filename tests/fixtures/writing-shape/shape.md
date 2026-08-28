# Shape: What the selector guarantees before retry policy

## Status
- state: approved
- last reviewed: 2026-08-28

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| raw-material.md | 9bbe6efdfe3e04fc396eb799d5a5ffd9987fa91aa94d56a6e55e0817a1ab66e1 |

## Working title

What the selector guarantees before retry policy

## Thesis

The current `Selector` contract is limited to handler selection: it covers exact match, no match, and malformed registry input, while retry behavior remains a separate planned concern.

## Audience prerequisites

- basic Python test execution;
- the distinction between selection and retry policy;
- familiarity with a handler registry.

## Candidate openings

### Option A — Start from the test result
- anchor evidence: `pytest tests/test_selector.py -q` → `3 passed in 0.18s`
- reader promise: show exactly what the current contract proves and what it does not
- thesis: the selector boundary is narrower than a general execution policy
- overclaiming risk: do not imply retry behavior was tested

### Option B — Start from the missing case
- anchor evidence: the tests do not cover retry behavior
- reader promise: separate a selection contract from a retry contract
- thesis: an explicit missing case is part of the current design boundary
- overclaiming risk: do not present the missing test as an implementation failure without author decision

## Approved structure

### 1. The observed selector contract
- purpose: establish the concrete behavior supported by the current test run
- reader question: what does the selector currently guarantee?
- depends_on: Python test execution
- introduces: selector contract
- evidence references: C01
- claim states: verified, inferred
- format: prose plus code block
- required payload: code
- gap or limitation: tests do not cover retry behavior

### 2. Why selection and retry are separate
- purpose: explain the author's current boundary decision
- reader question: why is retry policy not part of this contract?
- depends_on: selector contract
- introduces: retry boundary
- evidence references: C03
- claim states: chosen
- format: prose
- gap or limitation: no retry design has been evaluated

### 3. The next experiment
- purpose: mark the planned registry fixture without presenting it as done
- reader question: what evidence is still needed?
- depends_on: retry boundary
- introduces: registry fixture plan
- evidence references: C04
- claim states: planned, unknown
- format: list
- gap or limitation: no performance measurement was recorded

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | selector tests cover exact match, no match, and malformed registry entry | verified | raw-material.md | Observed run |
| C02 | the current selector contract is narrower than retry policy | inferred | raw-material.md | Observed run + Decision |
| C03 | selection stays separate from retry policy in this iteration | chosen | raw-material.md | Decision |
| C04 | a real registry fixture will be added later | planned | raw-material.md | Planned work |
| C05 | no performance measurement was recorded | unknown | raw-material.md | Planned work |

## Grounding ledger

| concept | state | evidence | introduced_by | depends_on | next_reachable | unresolved |
|---|---|---|---|---|---|---|
| Python test execution | grounded | C01 | prerequisite | none | selector contract | none |

## New concepts to ground later

- real registry fixture — planned next iteration — evidence not yet available
- retry behavior — not specified or tested — blocked for any claim about retries

## Missing material

- a real registry fixture;
- retry behavior test or design evidence;
- performance measurements.

## Out of scope

- implementing retry policy;
- claiming performance characteristics;
- generalizing from three tests to all registry implementations.

## Format decisions

- use the exact test command and result as a compact evidence block;
- use prose for the boundary decision;
- use a list for planned work and missing evidence.

## Author decisions needed

- whether the next article should emphasize the observed contract or the missing retry case.
