# Technical explainer pack: Sentinel Ops for engineers and evaluators

Source repository: https://github.com/apoorvaditya-varma/sentinel-ops-rag-platform

Diagrams, animations and a slide deck that walk through the implementation: module names,
thresholds, data shapes, the LangGraph state machine, the guardrail matrix and the measured
results. The companion pack for non-technical readers is [docs/explainer/](../explainer/README.md);
the written reference is [ARCHITECTURE.md](../ARCHITECTURE.md).

## What is in this folder

| File | Covers |
|---|---|
| `slides/sentinel-ops-technical-walkthrough.pptx` | 19-slide deck (16:9) with speaker notes: task-to-code map, design principles, architecture, ingestion, chunk anatomy, retrieval and its evaluation, agent graph and roles, guardrails, reliability, web/API, data and config, evaluation harness, stack, limitations and challenges, roadmap and reproduction commands. |
| `images/01_system_architecture.png` | Web layer, core packages, local data plane, outbound LLM providers, cross-cutting modules. |
| `images/02_ingestion_pipeline.png` | Six screening and ingestion stations with their checks, the six exits, and why relevance scoring is contrastive (calibration numbers). |
| `images/03_hybrid_retrieval.png` | Dense + BM25 prefetch, RRF, cross-encoder rerank, identifier pinning, and the five-configuration evaluation table. |
| `images/04_agent_graph.png` | The LangGraph `StateGraph`: nodes, conditional routes, structured outputs (`Plan`, `Grade`, `Review`), bounds, `AgentState`, the collaboration example. |
| `images/05_guardrail_matrix.png` | Nine control layers, the module enforcing each, and the OWASP LLM Top 10 (2025) risk addressed; known gaps. |
| `images/06_reliability.png` | `retry_transient`, timeouts, the strong-model circuit breaker, per-agent degradation table, cooperative cancellation, logging. |
| `images/07_evaluation.png` | Retrieval benchmark chart (hit@1, hit@5, MRR per configuration) and the answer-harness results table with method notes and caveats. |
| `images/08_data_and_config.png` | Storage layout (`data/`, `logs/`, `.env`, `.cache/`) and every configuration knob with its default and invariants. |
| `images/09_stack_and_rationale.png` | Pinned components with versions, what each is used for, and why it was chosen over alternatives. |
| `animations/anim_graph_execution.gif` | One question through the seven graph nodes, with `AgentState` filling and the trace timings. |
| `animations/anim_hybrid_retrieval.gif` | Dense and sparse ranked lists, RRF fusion with scores, the reranker demoting an identifier-bearing chunk, pinning restoring it. |
| `animations/anim_upload_screening.gif` | Five files through the screening decisions with example margins, LLM-classifier confidence, a blocked macro file and masked secrets. |
| `src/` | Generators (`make_images_tech.py`, `make_animations_tech.py`, `make_slides_tech.js`); they import the drawing helpers from `../explainer/src/explainer_lib.py`. |

Images are 1920 x 1080 PNG; animations are 1280 x 720 looping GIFs. Every image, GIF frame and
slide carries the repository link in its footer.

## Suggested order for a 20-minute technical review

1. Architecture (`01`) and the task-to-code map (deck slide 2).
2. Ingestion and screening (`02`, `anim_upload_screening.gif`): file-type checks on bytes, contrastive relevance margin, secret masking, injection flagging.
3. Retrieval (`03`, `anim_hybrid_retrieval.gif`): why hybrid, why rerank, why pin; the evaluation table.
4. Agents (`04`, `anim_graph_execution.gif`): supervisor plan, corrective researcher loop, analyst tool loop, writer, reviewer, finalize.
5. Guardrails and reliability (`05`, `06`).
6. Evaluation (`07`) and the stack (`09`), then limitations and roadmap (deck slides 18-19).

## Reproducing the numbers

```bash
python -m pytest -q                               # 200 offline tests, no API key
python -m src.evaluation.retrieval_eval           # 24 questions, 5 configurations, ~1 min
python -m src.evaluation.answer_eval --pause 20   # 13 questions through the agents, needs GOOGLE_API_KEY
```

Stop the app first: the embedded Qdrant index allows one process.

## Regenerating the assets

Dev-only dependencies, not in `requirements.txt`: `matplotlib`, `pillow` (Python) and `pptxgenjs` (Node 18+).

```bash
pip install matplotlib pillow
python docs/explainer-technical/src/make_images_tech.py        # -> images/*.png
python docs/explainer-technical/src/make_animations_tech.py    # -> animations/*.gif
npm install pptxgenjs
NODE_PATH=./node_modules node docs/explainer-technical/src/make_slides_tech.js   # -> slides/*.pptx
```

Palette and drawing helpers are shared with the non-technical pack in
`docs/explainer/src/explainer_lib.py`. Numbers come from the evaluation sections of
[ARCHITECTURE.md](../ARCHITECTURE.md); if the evaluations are rerun, update them in
`src/make_images_tech.py` (`img_03_retrieval`, `img_07_evaluation`) and
`src/make_slides_tech.js` (slides 8 and 16), then regenerate.

---
Source code and documentation: https://github.com/apoorvaditya-varma/sentinel-ops-rag-platform
