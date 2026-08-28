---
schema: "bubblevan/v1"
title: "从 Lecture 3 的注意力变体看 K/V 共享的边界"
date: "2026-08-28"
status: "draft"
visibility: "public"
summary: "一份带来源边界的注意力机制学习笔记"
---

## GQA 到底共享了什么

Grouped-query attention 使用比 query heads 更少的 key/value heads，因此多个 query heads 可以共享一个 key/value head。这里的核心变化是 head 的分组关系，而不是把不同的 query 合并成一个查询。

## 这个共享带来的实际边界

官方笔记把这个机制描述成 K/V 存储和传输的内存、带宽权衡。因此，本文只把 serving trade-off 写到这个范围：它解释了为什么 K/V 数量会影响 serving 路径，但 fixture 没有提供质量基准。

同时，作者明确不把 ChatGPT 摘要中“RMSNorm 保证训练稳定”的说法写成事实。这个限制是本文的选择，不是一次已经完成的 RMSNorm 实验。
