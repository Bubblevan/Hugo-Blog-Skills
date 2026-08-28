# Shape: Circular dependency

## Status
- state: approved

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| source.md | 20b763678846564b1b882671b93b272ec6a998af76d85efc49837118a9b137e3 |

## Thesis

This Shape contains a dependency cycle and must be blocked.

## Approved structure

### 1. Alpha concept
- purpose: introduce alpha
- reader question: what is alpha?
- depends_on: beta concept
- introduces: alpha concept
- evidence references: C01

### 2. Beta concept
- purpose: introduce beta
- reader question: what is beta?
- depends_on: alpha concept
- introduces: beta concept
- evidence references: C02

## Grounded concepts

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | alpha is described | verified | source.md | Input |
| C02 | beta is described | verified | source.md | Input |
