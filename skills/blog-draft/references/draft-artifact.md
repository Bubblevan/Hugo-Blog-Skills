# Draft artifact contract

The draft is an assembled Hugo Markdown file plus a machine-readable report. Draft does not own Shape, Beats, or research decisions.

## Draft report

```markdown
# Draft report

- created file: <path>
- source shape: <path>
- source beats: <path>
- front matter schema: <legacy/current schema identifier>
- preflight: PASS
- source snapshot: fresh
- sections/beats: <count>/<count>
- evidence IDs used: C01, C02
- unresolved claim IDs: none or list
- internal links/assets: preserved from Beats; not independently checked
- Hugo build: not run | passed | failed
- recommended next Skill: blog-editor
```

## Content retention

The report must include a deterministic row for every type in Shape's Preservation plan:

```yaml
content_retention:
  equations: {planned: 2, rendered: 2, explicitly_omitted: 0, status: preserved}
  code: {planned: 1, rendered: 1, explicitly_omitted: 0, status: preserved}
  checklist: {planned: 1, rendered: 1, explicitly_omitted: 0, status: preserved}
```

`status` is `preserved`, `explicitly_omitted`, or `incomplete`. A required incomplete row blocks Draft. See [rich-payload.md](./rich-payload.md).

The report also carries `payload_provenance`, including each payload's Beat, type, ID, source, locator, readable content, and raw payload. These fields are not rendered into the public Hugo body.

## Assembly invariants

- Shape must be `approved`.
- The exact source manifest must match the source set before assembly.
- Every planned Beat inside every Macro Section maps to one `[x] done` Beat, in the same order.
- Draft output uses Macro Section headings; multiple Beat narratives are merged inside their parent section without inventing Beat headings.
- Beat evidence rows must carry the exact Shape state for each ID.
- The final draft may contain only claim IDs already present in Shape's Evidence Ledger. An absent ID blocks assembly and belongs in the report as unresolved.
- Front matter fields must come from `blog-config.md` and target article examples. Do not synthesize `related`, `categories`, or other unsupported fields.
- Body headings and Beat narrative text are assembled from accepted artifacts. Draft may add mechanical spacing, not new material claims.
