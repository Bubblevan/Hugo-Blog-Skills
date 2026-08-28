# Source Snapshot Contract

The source snapshot proves which input the Shape decision used. It is a complete manifest, not a prose summary.

## Format

```markdown
## Source snapshot

algorithm: sha256

| path | sha256 |
|---|---|
| raw-material.md | 9bbe6efd... |
| notes/experiment.md | a1b2c3d4... |
```

## Requirements

- Shape completion must record every source file used by the decision and its complete 64-character SHA-256 digest.
- `source_root` must be the exact raw-material source set used by Shape, not a larger blog or repository directory containing unrelated files.
- Paths must be relative to that exact source-set root or otherwise unambiguous.
- Beats must validate the manifest against the current source before consuming the Shape artifact.
- Any source addition, deletion, rename, or content change makes the snapshot stale and requires Shape to run again.
- A report must say whether the manifest was checked; “not checked” is not a passing result.
