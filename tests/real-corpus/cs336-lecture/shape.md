# Shape: 从 Lecture 3 的注意力变体看 K/V 共享的边界

## Status
- state: approved
- last reviewed: 2026-08-28

## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| chatgpt-summary.md | 1550796298f22edfccae86745680cfac444fb2dc296657700f5c8091e083e2c0 |
| my-notes.md | 57f1cf1e71e71255ac74a93d8810c9337155f7a701b98f46e6a7971d777bc212 |
| official-notes.md | 596a13a76326607d65e084cb7fe59580177a05e1063fc2d8e0dc7882be3fa491 |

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

### Macro Section 1: GQA 的机制与成本
- purpose: 从 head 关系走到 serving 边界
- reader question: GQA 共享了什么，又改变了哪类成本？
- depends_on: attention basics
- author anchor: none
- format: prose
- gap or limitation: fixture 不覆盖完整模型配置

#### Beat 1.1: GQA 到底共享了什么
- purpose: 建立 query head 与 K/V head 的关系
- reader question: 多个 query head 如何使用较少的 K/V head？
- depends_on: attention basics
- introduces: K/V sharing
- evidence references: C01
- required payload: equations, code
- claim states: verified
- format: prose
- gap or limitation: fixture 不覆盖完整模型配置

#### Beat 1.2: 共享带来的 serving 边界
- purpose: 说明内存和带宽含义
- reader question: 为什么这会影响 serving？
- depends_on: K/V sharing
- introduces: serving trade-off
- evidence references: C02
- claim states: verified
- format: prose
- gap or limitation: 没有质量基准

### Macro Section 2: 本文的证据边界
- purpose: 保留摘要说法与原始资料之间的边界
- reader question: 哪些说法不能直接写成事实？
- depends_on: serving trade-off
- author anchor: none
- format: prose
- gap or limitation: 没有 RMSNorm 实验

#### Beat 2.1: 不把 RMSNorm 摘要说法写成保证
- purpose: 记录当前材料没有支持的训练稳定性结论
- reader question: 为什么这个说法要停在文章之外？
- depends_on: serving trade-off
- introduces: evidence boundary
- evidence references: C03
- required payload: checklist
- author anchor: A01 | preserve first-person boundary choice
- claim states: chosen
- format: prose
- gap or limitation: 没有 RMSNorm 原始实验

## Author anchors

| id | kind | source | locator | content | used_by |
|---|---|---|---|---|---|
| A01 | decision | my-notes.md | Chosen boundary | I want to explain the K/V sharing mechanism, then record the serving implication without claiming a universal quality result. | Beat 2.1 |

## Preservation plan

| type | planned | required | evidence |
|---|---:|---|---|
| equations | 1 | yes | C01 |
| code | 1 | yes | C01 |
| checklist | 1 | yes | C03 |
| self-test items | 1 | yes | C03 |
| author anchors | 1 | yes | C03 |
| citations | 3 | yes | C01, C02, C03 |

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
