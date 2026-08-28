# Beats: cs336-lecture

## Status
- shape: shape.md
- state: complete
- source snapshot: verified

## Macro Section 1: GQA 的机制与成本

### Beat 1.1: GQA 到底共享了什么

### Reader knowledge before this beat
- 读者知道 attention 的 query、key、value 基本角色。

### New grounded concept
- K/V sharing - C01

### Narrative

Grouped-query attention 使用比 query heads 更少的 key/value heads，因此多个 query heads 可以共享一个 key/value head。这里的核心变化是 head 的分组关系，而不是把不同的 query 合并成一个查询。

### Evidence references

| id | inherited state |
|---|---|
| C01 | verified |

### Equations

- id: E01
  source: C01
  content: `kv_index = query_head // group_size`

### Code

```python
kv_index = query_head // group_size
```

### Transition

既然多个 query heads 可以复用较少的 K/V heads，下一步要看这种共享改变了哪类 serving 成本。

### Status
- [x] done

### Beat 1.2: 共享带来的 serving 边界

### Reader knowledge before this beat
- 读者已经知道 GQA 的 K/V sharing 关系。

### New grounded concept
- serving trade-off - C02

### Narrative

官方笔记把这个机制描述成 K/V 存储和传输的内存、带宽权衡。因此，本文只把 serving trade-off 写到这个范围：它解释了为什么 K/V 数量会影响 serving 路径，但 fixture 没有提供质量基准。

### Evidence references

| id | inherited state |
|---|---|
| C02 | verified |

### Transition

下一步再看证据边界：当前材料没有支持任何质量或训练稳定性结论。

#### Status
- [x] done

## Macro Section 2: 本文的证据边界

### Beat 2.1: 不把 RMSNorm 摘要说法写成保证

### Reader knowledge before this beat
- 读者已经知道 GQA 的机制与 serving trade-off。

### New grounded concept
- evidence boundary - C03

### Narrative

作者明确不把 ChatGPT 摘要中“RMSNorm 保证训练稳定”的说法写成事实。这个限制是本文的选择，不是一次已经完成的 RMSNorm 实验。

I want to explain the K/V sharing mechanism, then record the serving implication without claiming a universal quality result.

### Evidence references

| id | inherited state |
|---|---|
| C03 | chosen |

### Checklist

- [ ] Can I explain why fewer key/value heads reduce cache traffic without claiming quality is unchanged?

### Self-test

- id: Q01
  question: Can I explain why fewer key/value heads reduce cache traffic without claiming quality is unchanged?
  quick_answer: Fewer K/V heads reduce the stored and transmitted K/V quantity; this fixture does not establish unchanged quality.
  evidence: C03
  status: answered

### Author anchor

- A01
- rendering: preserve first-person boundary choice

### Transition

任何质量或训练稳定性结论都需要另外的实验或原始资料。

### Status
- [x] done
