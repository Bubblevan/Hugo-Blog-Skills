# Shape: 从 Lecture 3 的注意力变体看 K/V 共享的边界

## Status
- state: approved
- last reviewed: 2026-08-28

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| chatgpt-summary.md | 1550796298f22edfccae86745680cfac444fb2dc296657700f5c8091e083e2c0 |
| my-notes.md | d5cc78c6da6e561dee0751ec3bf8da2de1f51dfe26d0c20b646d9fe85e6f95ae |
| official-notes.md | 13902e6deff67c3b49c7f307bd68486bc31eafe6634604f14108508c50760821 |

## Working title

从 Lecture 3 的注意力变体看 K/V 共享的边界

## Thesis

这篇学习笔记只确认 GQA 的 K/V 共享机制及其内存、带宽含义，不把摘要中的 RMSNorm 说法升级成训练稳定性结论。

## Audience prerequisites

- 知道 attention 中 query、key、value 的基本角色。

## Candidate openings

### Option A - Start from serving cost
- anchor evidence: official-notes.md
- reader promise: 先解释 K/V 共享，再说明它改变了什么
- thesis: GQA 的边界首先是存储和传输权衡
- overclaiming risk: 不声称普遍的质量或稳定性保证

## Approved structure

### 1. GQA 到底共享了什么
- purpose: 建立 query head 与 K/V head 的关系
- reader question: 多个 query head 如何使用较少的 K/V head？
- depends_on: attention basics
- introduces: K/V sharing
- evidence references: C01
- claim states: verified
- format: prose
- gap or limitation: fixture 不覆盖完整模型配置

### 2. 这个共享带来的实际边界
- purpose: 说明内存和带宽含义，并保留作者的解释边界
- reader question: 为什么这会影响 serving？
- depends_on: K/V sharing
- introduces: serving trade-off
- evidence references: C02, C03
- claim states: verified, chosen
- format: prose
- gap or limitation: 没有质量基准或训练稳定性实验

## Evidence ledger

| id | statement | state | evidence | locator |
|---|---|---|---|---|
| C01 | GQA 使用少于 query heads 的 K/V heads，多个 query heads 可以共享一个 K/V head | verified | official-notes.md | paragraph 1 |
| C02 | K/V 共享改变 K/V 存储和传输的内存、带宽开销 | verified | official-notes.md | paragraph 2 |
| C03 | 本文不把 RMSNorm 的摘要说法写成训练稳定性保证 | chosen | my-notes.md | Chosen boundary |

## Grounding ledger

| concept | state | evidence | introduced_by | depends_on | next_reachable | unresolved |
|---|---|---|---|---|---|---|
| attention basics | grounded | none | prerequisite | none | K/V sharing | none |

## Missing material

- GQA 的完整质量与性能基准。

## Out of scope

- RMSNorm 的训练稳定性结论。

## Format decisions

- 采用两个短章节，先机制后边界。

## Author decisions needed

- 无。
