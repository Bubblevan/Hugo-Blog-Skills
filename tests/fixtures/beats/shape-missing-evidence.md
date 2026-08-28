# Shape: Missing evidence

## Status
- state: approved

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| source.md | 52d25afd230312449a9a9fb9fad73a30ec168169ea27e9caad9f4761c5e13127 |

## Thesis

This Shape references a claim that has no ledger row.

## Approved structure

### 1. Input boundary
- purpose: establish the problem
- reader question: what is the input?
- depends_on: none
- introduces: request boundary
- evidence references: C01

### 2. Unsupported result
- purpose: expose the missing evidence
- reader question: what result is actually supported?
- depends_on: request boundary
- introduces: unsupported result
- evidence references: C99

## Grounded concepts

- request boundary [state: grounded]

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | the selector receives a request | verified | source.md | Input |
