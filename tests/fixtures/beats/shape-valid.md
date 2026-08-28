# Shape: Selector boundaries

## Status
- state: approved

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| source.md | 72383b196b7e12878e701140b35d8f9d45edde936bc8475d09e605d42c4a6490 |

## Thesis

Explain the current selector boundary before discussing retry policy.

## Approved structure

### 1. Input boundary
- purpose: establish the handler-selection problem
- reader question: what does the selector receive?
- depends_on: none
- introduces: request boundary
- evidence references: C01
- claim states: verified

### 2. Selection contract
- purpose: explain exact match and no-match behavior
- reader question: what does the selector guarantee?
- depends_on: request boundary
- introduces: selector contract
- evidence references: C02
- claim states: verified

### 3. Retry boundary
- purpose: separate selection from retry policy
- reader question: what remains outside this contract?
- depends_on: selector contract
- introduces: retry boundary
- evidence references: C03
- claim states: chosen

## Grounded concepts

No concepts are grounded before Beat 1.

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | the selector receives a handler request | verified | source.md | Input |
| C02 | exact match and no-match behavior are covered | verified | source.md | Input |
| C03 | retry policy is separate from selection | chosen | source.md | Input |
