---
schema: bubblevan/v1
title: CS336 Lecture 3：Residual stream 与 normalization
date: 2026-08-16
status: draft
---

## Residual stream 是哪条主路径

我第一次把 Transformer block 拆开时，容易把 Attention 和 FFN 看成两个并列的黑盒。更有用的视角是先看 residual stream：每个子层都在这条主路径上计算一次更新，再把结果加回当前表示。这样，后面讨论 Pre-Norm 时，问题就不再是“Norm 放在哪里比较流行”，而是 Norm 会不会挡住这条直接传递的路径。

## Pre-Norm、Post-Norm 与 RMSNorm

Post-Norm 可以写成先做残差相加，再对结果做 Norm；Pre-Norm 则把 Norm 放到子层输入处，输出仍然回到 residual stream。对应的局部导数分别会出现 Norm 的 Jacobian，或者保留 `I + J_F J_Norm` 这样的 identity 项。公式本身只告诉我路径如何变化，真正需要解释的是：这个 identity 项为什么让深层网络仍有一条不经过子层变换的梯度通路。

RMSNorm 的变化更具体。它计算向量的 root mean square 并做 re-scaling，但不做 LayerNorm 的 re-centering。这个简化可以帮助我理解实现边界，却不能单独推出“训练一定更稳定”；稳定性结论还需要对应的实验或原始资料。

这次整理暂时停在这里：我已经把 residual、normalization 位置和 RMSNorm 的定义连成一条解释路径，但没有重新运行模型，也没有记录新的训练稳定性数据。下一步如果要扩展文章，应先补充可核对的实验或引用，再决定是否加入更长的推导。
