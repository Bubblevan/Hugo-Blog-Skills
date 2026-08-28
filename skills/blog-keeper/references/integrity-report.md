# Integrity report

Use this report shape. Omit empty sections.

```text
Blog integrity audit: <scope> (<date>)
Inventory: <published> published, <scheduled> scheduled, <draft/private> non-public articles.
Summary: <broken links>; <missing assets>; <metadata issues>; <lifecycle issues>; <teaser/series issues>.

Broken article links
| Source | Line | Target | Evidence |

Missing local assets
| Source | Line | Reference | Expected root |

Lifecycle and front matter
| File | Field | Issue | Evidence |

Series and teaser references
| File | Reference | Status | Evidence |

Not checked
- <external links, generated output, or other excluded scope>
```

State clearly whether the report is read-only and whether external URLs were checked.
