# Editorial checklist

## Six review lanes

### 1. Evidence

- front matter delimiters and required fields are valid;
- filename date and front matter date are coherent;
- current, planned, and unknown work are not written as completed facts;
- every number, citation, named project, and causal claim is supported by the article or supplied evidence;

### 2. Knowledge depth

- equations define variables and explain the mathematical change;
- content-retention: compare `Shape promised X -> Beats carried X -> Draft rendered X` for equations, code, checklists/self-tests, author anchors, and citations;
- flag any required payload that disappeared without an explicit omission reason.
- each derivation connects equation → interpretation → mechanism → consequence when the article relies on it;
- prerequisite concepts are either grounded locally or linked to a verified internal source.

### 3. Rhythm

- run `scripts/prose_metrics.py` and report heading count/density, paragraph count, single-sentence ratio, median paragraph length, and consecutive short runs;
- flag a run of 4 or more very short prose paragraphs as `MACHINE_GUN_PARAGRAPH_RUN`;
- flag excessive heading density as `HEADING_FRAGMENTATION`;
- treat metrics as warnings that require context, not automatic rewrite rules.

### 4. Structure

- headings are ordered and represent Macro Sections rather than every isolated knowledge point;
- the article starts from a concrete event, question, input, or result;
- code blocks, commands, equations, links, and quoted text remain intact;
- no section repeats another section's conclusion.

### 5. Author presence

- preserve sourced questions, misconceptions, surprises, decisions, failures, experiments, preferences, connections, and open problems;
- flag generic first-person additions without an Author Anchor;
- do not require the word “我” in every section.

### 6. Machine prose

- remove empty transitions and generic conclusions;
- flag repeated templates only when they add no information;
- keep a contrast sentence when it clarifies a real distinction;
- run `stop-slop` after semantic and structural review, not before.

## Editorial suggestions

- begin with the observed problem rather than abstract industry context;
- put the main actor and concrete verb early in a sentence;
- remove empty transitions and generic conclusions;
- use lists for parallel items and prose for arguments;
- retain the author's uncertainty and changes of mind;
- end with status, limitations, or a next operation rather than a recap slogan.

Report each finding as `severity | file:line | evidence | issue | minimal fix | category`, and separate objective errors from subjective suggestions.
