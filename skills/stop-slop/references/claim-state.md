# Claim state contract

Use one state for every material claim or planning decision carried between Skills. The state describes epistemic status, not writing quality.

| State | Meaning | Safe phrasing in Chinese | Example |
|---|---|---|---|
| `verified` | Directly observed, run, measured, or supported by a named trusted source | “运行后得到”“日志显示”“文档定义” | A fixture test reports `3 passed`. |
| `inferred` | A conclusion drawn from evidence, but not directly observed as stated | “根据…推测”“这说明” | A stable test result suggests a selector contract is currently intact. |
| `chosen` | An author's deliberate design, scope, or editorial decision | “我选择”“这里暂不” | The article excludes publishing automation. |
| `planned` | Intended work that has not been completed or observed | “准备”“计划”“下一步” | A real dataset will be added in a later iteration. |
| `unknown` | Not available, not checked, or not safe to infer | “尚未确认”“目前不知道” | The original token usage was not recorded. |

Rules:

- Never silently upgrade `planned`, `inferred`, or `unknown` into `verified`.
- A claim may have multiple evidence references, but it still needs one current state.
- `chosen` is not a factual result; keep it visibly separate from observations.
- If the state cannot be justified from the available material, use `unknown` and record the missing evidence.

## Provenance gate

Claim state is constrained by Source Set provenance. `verified` requires `primary` or `direct` evidence; `chosen` may come from an author decision; `planned` may come from a plan or TODO. LLM summaries, chat exports, and other `derived` material can guide interpretation but cannot alone turn a claim into `verified`. See [source-set.md](./source-set.md).
