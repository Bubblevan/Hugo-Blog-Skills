# blog-config.md

Copy this file to the target Hugo blog repository and replace values marked with `TODO`. Keep this file in the target blog, not in the Skill Pack.

## Site adapter

- `content_root`: `content/blog`
- `article_glob`: `content/blog/**/*.md`
- `article_url_prefix`: `/blog/`
- `asset_root`: `static/blog`
- `asset_url_prefix`: `/blog/`
- `language`: `zh-cn` with English technical terms and code
- `timezone`: `+0800`
- `writing_rules`: `content/blog/AGENTS.md`
- `today_is_published_when`: front matter `date` is today or earlier
- `future_content`: treat a future `date` as scheduled even when `hugo.toml` enables `buildFuture`

## Article schema

The repository contains both older and newer articles. Preserve the schema of the target article unless migrating it deliberately.

- legacy required fields: `date`, `title`, `authors`, `tags`
- current optional fields: `schema`, `id`, `content_kind`, `updated`, `status`, `visibility`, `summary`, `topics`, `projects`, `aliases`
- accepted description fields: `summary` or `description`
- do not add `categories`, `type`, `weight`, or `related` unless the site's templates actually use them
- filename convention: `YYYY-MM-DD-slug.md`

## Writing contract

- Start from a real event, input, error, log, experiment, or result.
- Separate verified behavior, log-based inference, deliberate design choice, planned work, and unknown information.
- Keep original commands, filenames, error messages, elapsed times, and result counts when they carry evidence.
- Do not invent the author's motivation, performance data, citations, or implementation status.
- Each section answers one concrete question and records its current result or limitation.
- Prefer plain modern Chinese for prose. Keep technical names and code exact.
- Avoid repeated contrast templates, empty value claims, slogans, and unverifiable superlatives.

## Local-only state

- `state_dir`: `TODO: an ignored path outside the public Skill Pack`
- `source_set`: `${state_dir}/source-set.md`
- `voice_profile`: `${state_dir}/voice-profile.md`
- `content_map`: `${state_dir}/content-map.md`
- `research_dir`: `${state_dir}/research/`

Add the state directory to the target blog's `.gitignore` if it contains private notes or an unredacted voice profile.
