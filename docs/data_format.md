# Data format

Source of truth: the organizers' data bundle `data-fifth-batch-rus-dev_2026_12_02.zip` and `starter-kit-v2.zip`
(checked 14 Dec 2026). Neither ships a license file, so keep both out of git (`data/`, `scorer/` stay ignored).

## What the data bundle contains

The zip is cumulative: all five releases so far, one folder each. Despite its name, English is in it.

| Folder                                            | What                                                                                                                                                                                                                                                                                 | English part                                                      |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- |
| `1_initial-training-data/subtask1/`               | SemEval-2023 Task 3 framing data, reused for familiarisation. TRAIN-A = DE FR IT PL RU, TRAIN-B = 9 languages. **No NONE paragraphs** (only labeled paragraphs are listed).                                                                                                          | TRAIN-B/EN: 54 docs, 252 labeled paragraphs                       |
| `1_initial-training-data/subtask2/`               | 400 EN article + image pairs with **image labels only** (no paragraph labels). From another dataset (copenlu/mm-framing, Arora et al. 2025, via github.com/YovaKem/mm-framing-baselines). Everything sits in `images/`: `EN_M_TRAIN_doc_N.txt`, `EN_doc_N_image.jpg`, `indexN.html`. | 400 docs                                                          |
| `2_training-second-batch-oct-revised/{BG,EN,PT}/` | **The real 2027 training data**: every paragraph (including NONE) + one image per article + image labels.                                                                                                                                                                            | 96 docs, 1036 paragraphs (258 NONE), 96 images (10 with no frame) |
| `3_dev-set-nov-release/{BG,EN,PT}/`               | Dev set, **unlabeled** (gold comes 12 Jan).                                                                                                                                                                                                                                          | 75 docs: 55 for ST1 + 2a, 20 for 2b                               |
| `4_training-russian-nov/RU/`                      | RU training, same layout as release 2.                                                                                                                                                                                                                                               | n/a (47 RU docs)                                                  |
| `5_dev-russian-release/RU/`                       | RU dev, same layout as release 3.                                                                                                                                                                                                                                                    | n/a (70 RU docs)                                                  |

No document title appears in more than one of: 2023 EN, initial ST2, release 2, dev. So no leakage between them.

## Labels

`labels.txt` (in the ST1 TRAIN-A/B folders) has the 14 frames, one per line. Spelling **and order** match
`src/framing/labels.py` exactly. Every label in every EN file is in this list. "None" is never written in files:
it is an empty label list.

Distribution warning: the 400 initial ST2 images have 1.65 labels/image and no `Legality_...` at all, while
release-2 images have 1.09 labels/image, led by Political and Security_and_defense. Treat the 400 as a different
domain (useful for pretraining or as extra data, but validate on release-2 style data only).

## Subtask 1 input

**Article text** `raw-documents/<doc>.txt`: UTF-8, title on line 1, blank line, then paragraphs separated by a blank line.

- **Line endings differ per file.** EN release 2: 92 of 96 files are CRLF (`\r\n`), 4 are LF. Dev EN: all CRLF.
- **Offsets count characters (Unicode code points) of the file exactly as stored**, CRLF included. Read with
  `open(path, encoding="utf-8", newline="")`. The default `open()` turns `\r\n` into `\n` and shifts every offset
  after the first line break (verified: spans stop matching).
- `end` is exclusive: the paragraph is `text[start:end]`.
- Quirk: in many docs the last paragraph's `end` includes a trailing `\r`. Strip when you take the text, never
  change the offsets.
- Paragraph boundaries are given to you: you never segment the text yourself.

**Annotation files** (training), three views of the same thing:

- `subtask-1-annotations.txt`: `doc.txt<TAB>start<TAB>end[<TAB>label]...`, one row per paragraph. NONE = row ends
  with an empty field (`...<TAB>end<TAB>`) or right after `end`.
- `subtask-1-annotations-with-paragraphs.txt`: same, plus the paragraph text as the **last** field. Labels are
  `fields[3:-1]` (may be empty strings).
- `annotations-st1/<doc>.txt`: per-document version without the filename column.
- In 2023 TRAIN-B/EN there is also `subtask-1-annotations.json`, which is **not JSON**: byte-identical to the .txt.

**Doc id** = the filename with `.txt` (e.g. `EN_M_TRAIN_24.txt`). Names are not uniform: release 2 EN has
`EN_M_TRAIN_N`, plus `EN_TRAIL_1..3` and `EN_TRIAL_4..5` (typos kept by the organizers). Do not parse numbers out of ids.

**Dev input** `subtask-1-participant.txt`: `doc.txt<TAB>start<TAB>end`, no labels (EN: 558 rows, 55 docs).

## Subtask 2 input

- One image per article, same stem as the article: `EN_M_TRAIN_10.txt` ↔ `EN_M_TRAIN_10.jpeg`.
  Exception: initial ST2 uses `EN_M_TRAIN_doc_N.txt` ↔ `EN_doc_N_image.jpg`.
- `subtask-2-annotations.txt`: `image_file<TAB>label...`, one row per image, empty = NONE.
- **Extensions lie.** In EN release 2, 3 `.png` files are WebP, 1 `.png` is AVIF, 1 `.png` is JPEG.
  Open images with `PIL.Image.open` (sniffs content, ignores the extension). AVIF needs a recent Pillow
  (13.0 works); check the Colab/Kaggle version or convert that one file. Convert to RGB before the processor.
- Dev: `subtask-2a-participant.txt` = list of image filenames (EN: 55, same docs as ST1 dev).
  `subtask-2b-participant.txt` = 20 other images, with their **gold paragraph frames** in
  `subtask-1-annotations-for-subtask-2b-participant.txt` (ST1 format). 2a and 2b dev docs are disjoint.
- Release-2 training docs have both paragraph labels and an image label, so 2b-style training (gold text frames as
  input) works on them directly.

## Output / submission

Both scorers read one TSV file, gold and prediction with the same parser.

- **Subtask 1:** `doc.txt<TAB>start<TAB>end[<TAB>label]...`. A row is matched by `doc_id + start + end`
  **as strings**, so copy the three columns verbatim from `subtask-1-participant.txt`. Every gold row must be
  present, no extra rows (duplicates: last one wins, with a warning). Empty label list = NONE.
- **Subtask 2 (2a and 2b, same scorer):** `image_file<TAB>label...`, keyed by the exact image filename.
- Tolerated: CRLF, a UTF-8 BOM, spaces around fields, trailing tabs, blank lines. Unknown label = format error.
- **Scoring:** labels are binarized over the 14 frames **plus a "None" class**, then sklearn `f1_score` micro
  (official) and macro, `zero_division=1`. So predicting NONE correctly earns a true positive, and predicting
  nothing when gold has frames costs a None false positive plus the missed frames.
- Run locally: `python scorer-subtask-1.py -g gold.tsv -p pred.tsv -f labels.txt` (no `-g` = format check only).
- Note: the ST2 scorer docstring swaps 2a and 2b ("2a = gold text framings provided"). The dev data says the
  opposite (2b gets the gold file), which matches the task site. Trust the data; ask organizers if in doubt.
- Codabench zip layout: TODO (not in the starter kit; check the competition page).

## Starter kit

- `subtask1/scorer-subtask-1.py`, `subtask2a_2b/scorer-subtask-2.py`: official scorers v2, also the format checker.
- `subtask1/baseline/roberta-baseline.py`: XLM-R-base, paragraph text only, max_len 256, weighted BCE,
  threshold 0.5. It **drops NONE paragraphs from training and test** and scores without the None class, so its
  reported micro-F1 0.458 / macro 0.435 (1720 paragraphs) is not comparable to the official scorer.
  `model/` has config + tokenizer only, **no weights**. No submission writer.
- No Subtask 2 baseline in the kit (see mm-framing-baselines on GitHub).
