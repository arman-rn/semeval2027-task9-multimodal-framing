# docs/

Longer notes that don't belong in CLAUDE.md. CLAUDE.md is read at the start of every Claude session, so it stays short; this folder is read on demand.

| File | What goes in it | Who updates it |
|---|---|---|
| `data_format.md` | Exact input/output formats from the task site: file layout, offsets, label spellings, "None" handling, submission zip structure. Copy examples verbatim. | Whoever writes the loader / submission writer |
| `experiments.md` | One line per finished run: date, name, what changed, micro/macro F1 on fold 0, link to `outputs/runs/...`. The raw material for the paper's results table. | Everyone, after each run |
| `decisions.md` | Short dated entries: what we decided, why, what we rejected (e.g. "2a over 2b as main entry, because..."). Saves re-arguing later. | Whoever made the call |
| `paper_notes.md` | Related work, ideas for the analysis section, error-analysis findings, figure ideas. | Everyone |

Rule of thumb: if you'd explain it to a teammate twice, write it here once.
