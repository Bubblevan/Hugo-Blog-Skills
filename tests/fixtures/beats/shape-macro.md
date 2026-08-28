# Shape: Macro section fixture

## Status
- state: approved

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| source.md | a240dc606479a5bd1af4a57a65b420efa1a482e3d64d3dbb12444fea16815799 |

## Approved structure

### Macro Section 1: Residual stream and normalization
- purpose: group the block-level path
- reader question: how does the block preserve information?
- depends_on: none
- author anchor: none
- gap or limitation: none

#### Beat 1.1: Residual stream
- purpose: establish the main path
- reader question: where does information flow?
- depends_on: none
- introduces: residual stream
- evidence references: C01
- claim states: verified
- gap or limitation: none

#### Beat 1.2: Pre-Norm
- purpose: explain the normalization boundary
- reader question: where is Norm applied?
- depends_on: residual stream
- introduces: normalization boundary
- evidence references: C02
- claim states: verified
- gap or limitation: none

### Macro Section 2: Attention
- purpose: group token communication concepts
- reader question: how do tokens exchange information?
- depends_on: normalization boundary
- author anchor: none
- gap or limitation: none

#### Beat 2.1: QKV communication
- purpose: introduce QKV
- reader question: what is read and matched?
- depends_on: normalization boundary
- introduces: QKV communication
- evidence references: C03
- claim states: chosen
- gap or limitation: none

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | residual stream is the main path | verified | source.md | line 1 |
| C02 | Norm is a separate boundary | verified | source.md | line 1 |
| C03 | QKV is the selected next concept | chosen | source.md | line 1 |

## Grounding ledger

| concept | state | evidence | introduced_by | depends_on | next_reachable | unresolved |
|---|---|---|---|---|---|---|
| attention basics | grounded | none | prerequisite | none | residual stream | none |
