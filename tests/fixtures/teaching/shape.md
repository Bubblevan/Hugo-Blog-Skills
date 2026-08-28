# Shape: SwiGLU parameter accounting

## Status
- state: approved

## Article intent
- mode: accumulation-note
- derivation_detail: high

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| source.md | ea35e4c0ee4e23defef7aee679ebb2c64f7fd1641489c05f7309b7d3dc7f4005 |

## Approved structure

### Macro Section 1: SwiGLU parameter accounting
- purpose: derive the width comparison and explain its meaning
- depends_on: linear layers
- author anchor: none

#### Beat 1.1: Why the matched width is 8d/3
- depends_on: linear layers
- introduces: matched gated width
- evidence references: C01
- format: prose plus equations
- required payload: equations
- teaching obligations: derive, intuition, consequence, worked_example

## Preservation plan

| type | planned | required | evidence |
|---|---:|---|---|
| equations | 3 | yes | C01 |

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | The parameter accounting is 8d^2, 3dm, and m = 8d/3. | verified | source.md | paragraph 1 |

## Grounding ledger

| concept | state | evidence | introduced_by | depends_on | next_reachable | unresolved |
|---|---|---|---|---|---|---|
| linear layers | grounded | none | prerequisite | none | matched gated width | none |
