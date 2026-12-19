# Explainer pack: Sentinel Ops for non-technical readers

Source repository: https://github.com/apoorvaditya-varma/sentinel-ops-rag-platform

Pictures, short animations and a slide deck that explain the platform to someone with no
AI or IT background: a manager, an evaluator, a family member. Everything uses everyday
analogies (a librarian, a newsroom, airport security, an open-book exam) and avoids jargon.
The technical reference remains [ARCHITECTURE.md](../ARCHITECTURE.md).

## What is in this folder

| File | Use it for |
|---|---|
| `slides/sentinel-ops-explainer.pptx` | 14-slide deck (16:9) with full speaker notes on every slide. About 10 minutes to present. Opens in PowerPoint, Keynote and Google Slides. |
| `images/01_what_is_it.png` | The whole idea on one picture: documents in, plain-English question, answer with references. |
| `images/02_document_journey.png` | The six stations a file passes through when uploaded, and the files that are turned away. |
| `images/03_question_journey.png` | What happens between pressing Enter and seeing the answer with its `[S1]` / `[T1]` tags. |
| `images/04_meet_the_team.png` | The five AI helpers (Supervisor, Researcher, Analyst, Writer, Reviewer) and their jobs. |
| `images/05_safety_gates.png` | The three safety gates: at upload, at question time and before the answer is shown. |
| `images/06_no_making_things_up.png` | Why answers are trustworthy: open-book exam, footnotes, a second pair of eyes. |
| `images/07_results_scorecard.png` | The measured results, with a chart comparing plain search to Sentinel Ops. |
| `images/08_behind_the_scenes.png` | Each technical component translated into plain words. |
| `animations/anim_document_journey.gif` | 25-second loop: a runbook passing every gate, then a recipe being refused at the topic gate. |
| `animations/anim_question_journey.gif` | 25-second loop: question check, search, each helper working in turn, the cited answer. |
| `animations/anim_guardrails.gif` | 17-second loop: a trick question blocked, a normal one answered, a password kept masked, an off-topic question declined. |
| `src/` | The scripts that generate everything above (see *Regenerating*). |

All images are 1920 x 1080 PNG; the animations are 1280 x 720 GIF and loop forever, so they
can be dropped into a slide, a chat message or a web page. The images use the same colours as
the deck, so they can be mixed freely.

## Suggested order for a 5-minute explanation

1. **The problem** (slide 2): the knowledge exists, finding the right paragraph fast is the problem.
2. **The idea** (`01_what_is_it.png`): a tireless librarian; you hand it files, you ask, it answers with references.
3. **How a document gets in** (`anim_document_journey.gif`): six stations, safe file, right subject, secrets hidden, cut into passages, filed.
4. **How a question is answered** (`anim_question_journey.gif`): quick check, two searchers and a judge, a small team, an answer with receipts.
5. **Why you can trust it** (`06_no_making_things_up.png`): open-book exam, footnotes on every claim, a reviewer, and an honest "I couldn't find this".
6. **Does it work?** (`07_results_scorecard.png`): the right passage in the top 5 for 100% of test questions; 13 of 13 answers faithful to the sources.

For a 10-minute talk use the deck as is; the speaker notes carry the full narration.

## Plain-language glossary used throughout

| We say | It means |
|---|---|
| Librarian | The platform as a whole: it files documents and finds the right page when asked. |
| Index shelves | The search index (Qdrant) where text passages are stored. |
| Data drawer | The table store (DuckDB) where spreadsheet rows go, so they can be counted and filtered. |
| Two searchers | Meaning-based (dense) search and exact-word (sparse / BM25) search, run together. |
| The judge | The reranker, which re-reads the finalists against the question. |
| The team / helpers | The LangGraph agents: Supervisor, Document Researcher, Data Analyst, Answer Writer, Reviewer. |
| Receipts, footnotes, reference tags | Citations: `[S1]` is a document passage, `[T1]` a table query result. |
| Locked room | The SQL sandbox: read-only, one SELECT, no file or network access, time limit. |
| Safety gates | The guardrails at upload, question and answer stage. |
| Open-book exam | The Writer may only use the passages it was handed, never its own memory. |

## Regenerating the assets

The generators are small Python and Node scripts kept in `src/`. They are **not** part of the
application and need two extra packages that are not in `requirements.txt`:

```bash
# from the project root, in any Python 3.12+ environment
pip install matplotlib pillow
python docs/explainer/src/make_images.py        # -> images/*.png
python docs/explainer/src/make_animations.py    # -> animations/*.gif

# the deck needs Node 18+ and pptxgenjs
npm install pptxgenjs                           # anywhere; then point NODE_PATH at its node_modules
NODE_PATH=./node_modules node docs/explainer/src/make_slides.js   # -> slides/sentinel-ops-explainer.pptx
```

`make_slides.js` takes an optional argument, the path to a theme-writer script that stamps the
colour palette into the PowerPoint theme; without it the deck still builds with the same colours
applied directly. Colours, fonts and the drawing helpers live in `src/explainer_lib.py`;
change them there and rerun both Python scripts to restyle every picture and animation at once.

The numbers quoted in the images and slides (100% / 83% retrieval, 13/13 and 8/8 answer checks,
about 14 s per answer, 200 tests) come from the evaluation section of
[ARCHITECTURE.md](../ARCHITECTURE.md). If the evaluations are rerun, update them in
`src/make_images.py` (`img_07_results_scorecard`, `img_06_no_making_things_up`) and
`src/make_slides.js` (slide 11), then regenerate.

---
Source code and documentation: https://github.com/apoorvaditya-varma/sentinel-ops-rag-platform
