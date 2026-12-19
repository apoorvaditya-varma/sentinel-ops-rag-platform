"""Render the technical explainer diagrams into docs/explainer-technical/images/."""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "explainer" / "src"))  # shared drawing helpers
from explainer_lib import (  # noqa: E402
    AMBER, AMBER_LIGHT, GREEN, GREEN_LIGHT, GREY, GREY_LIGHT, INK, NAVY, PAPER, RED, RED_LIGHT,
    TEAL, TEAL_LIGHT, WHITE, arrow, badge, box, check_mark, cross_mark, doc_icon, gear_icon,
    magnifier_icon, new_canvas, number_bubble, person_icon, save, shelf_icon, shield_icon, stamp,
    table_icon, text, title,
)
from matplotlib.patches import Rectangle, Polygon  # noqa: E402

OUT = HERE.parent / "images"
OUT.mkdir(parents=True, exist_ok=True)
FOOT = ("Sentinel Ops RAG Platform  |  technical explainer  |  details in docs/ARCHITECTURE.md  |  "
        "https://github.com/apoorvaditya-varma/sentinel-ops-rag-platform")


def footer(ax):
    text(ax, 8, 3.5, FOOT, size=8.5, color=GREY, va="bottom")


def node(ax, x, y, w, h, head, body=None, fc=WHITE, ec=TEAL, head_size=11, body_size=8.6, mono_body=False,
         wrap=None, lw=1.8, radius=1.6):
    box(ax, x, y, w, h, fc=fc, ec=ec, lw=lw, radius=radius)
    hc = WHITE if fc in (NAVY, TEAL) else NAVY
    bc = WHITE if fc in (NAVY, TEAL) else INK
    text(ax, x + 2, y + h - 1.6, head, size=head_size, weight="bold", color=hc)
    if body:
        text(ax, x + 2, y + h - 1.6 - head_size * 0.42 - 1.0, body, size=body_size, color=bc, wrap=wrap,
             mono=mono_body, lh=1.3)


def table(ax, x, y, w, cols, rows, col_w, head_size=10, size=9, row_h=6.2, mono_cols=(), fc_head=NAVY,
          wrap_cols=None, zebra=True):
    """Simple table; (x, y) is the top-left corner. col_w are widths summing to w."""
    wrap_cols = wrap_cols or {}
    box(ax, x, y - row_h, w, row_h, fc=fc_head, ec=fc_head, radius=1.0)
    cx = x
    for c, cw in zip(cols, col_w):
        text(ax, cx + 1.5, y - row_h / 2, c, size=head_size, weight="bold", color=WHITE, va="center")
        cx += cw
    yy = y - row_h
    for i, r in enumerate(rows):
        fc = (WHITE if i % 2 == 0 else GREY_LIGHT) if zebra else WHITE
        box(ax, x, yy - row_h, w, row_h, fc=fc, ec=fc, radius=0.0)
        cx = x
        for j, (cell, cw) in enumerate(zip(r, col_w)):
            bold = isinstance(cell, tuple)
            s = cell[0] if bold else cell
            text(ax, cx + 1.5, yy - row_h / 2, s, size=size, color=INK, va="center", mono=j in mono_cols,
                 weight="bold" if bold else "normal", wrap=wrap_cols.get(j), lh=1.15)
            cx += cw
        yy -= row_h
    return yy


# =============================================================================
def img_01_architecture():
    fig, ax = new_canvas()
    title(ax, "System architecture",
          "Three local layers plus one outbound dependency. Only LLM calls leave the machine.")
    # clients
    node(ax, 8, 78, 40, 12, "Browser", "Jinja templates + HTMX 2 partial swaps\n~150 lines of JS, 1 CSS file, no build step",
         fc=WHITE, ec=GREY)
    node(ax, 52, 78, 40, 12, "API clients", "REST, JSON  /api/*  (OpenAPI at /api/docs)\ncurl, scripts, future integrations",
         fc=WHITE, ec=GREY)
    # web layer
    box(ax, 8, 56, 84, 19, fc=TEAL_LIGHT, ec=TEAL_LIGHT)
    text(ax, 10, 73.5, "Web layer  src/web/", size=11, weight="bold", color=NAVY)
    node(ax, 10, 58, 18, 11, "pages.py", "HTML partials\nHX-Retarget errors", ec=TEAL, body_size=8)
    node(ax, 30, 58, 18, 11, "api.py", "{\"error\": {...}}\nsame services", ec=TEAL, body_size=8)
    node(ax, 50, 58, 20, 11, "services.py", "one service layer\nin-flight registry", ec=TEAL, body_size=8)
    node(ax, 72, 58, 18, 11, "main.py", "middleware: req ID,\ntiming, errors", ec=TEAL, body_size=8)
    arrow(ax, 28, 77.5, 28, 69.5, color=NAVY)
    arrow(ax, 72, 77.5, 72, 69.5, color=NAVY)
    # core
    box(ax, 8, 26, 84, 27, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 10, 51.5, "Core  src/", size=11, weight="bold", color=NAVY)
    node(ax, 10, 28, 19, 20, "guardrails/ + ingestion/",
         "file_validation\nrelevance (margin)\ncontent_scan\nchunking, pipeline", ec=AMBER, body_size=8)
    node(ax, 31, 28, 19, 20, "retrieval/ + vectorstore/",
         "hybrid search\nRRF fusion\nreranker\nID pinning", ec=AMBER, body_size=8)
    node(ax, 52, 28, 19, 20, "agents/",
         "LangGraph StateGraph\nregistry, prompts\nstate, tools", ec=AMBER, body_size=8)
    node(ax, 73, 28, 17, 20, "tables/",
         "DuckDB sandbox\nsingle SELECT\nrow cap, timeout", ec=AMBER, body_size=8)
    arrow(ax, 50, 57.5, 50, 53.5, color=NAVY)
    # storage
    box(ax, 8, 8, 84, 15, fc=NAVY, ec=NAVY)
    text(ax, 10, 21.5, "Local data plane  data/", size=11, weight="bold", color=WHITE)
    for i, (n, d) in enumerate([("qdrant/", "embedded, named vectors dense + sparse"),
                                ("tables.duckdb", "one table per CSV / sheet"),
                                ("app.db (SQLite)", "conversations, uploads, prefs"),
                                ("uploads/ + .staging/", "originals, quarantine")]):
        text(ax, 10 + i * 21, 17.5, n, size=9, weight="bold", color=AMBER, mono=True)
        text(ax, 10 + i * 21, 14, d, size=7.8, color=WHITE, wrap=24, lh=1.2)
    arrow(ax, 50, 27.5, 50, 23.5, color=NAVY)

    # right column: external + cross-cutting
    box(ax, 100, 56, 84, 34, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 102, 88.5, "Outbound only: LLM providers via LangChain init_chat_model", size=11, weight="bold",
         color=NAVY)
    for i, (p, m) in enumerate([("google_genai", "gemini-3.8-flash (strong)\ngemini-3.5-flash-lite (fast)"),
                                ("openai", "any chat model,\nlist fetched live"),
                                ("anthropic", "any chat model,\nlist fetched live")]):
        node(ax, 102 + i * 27.5, 66, 26, 17, p, m, ec=TEAL if i == 0 else GREY, body_size=8, mono_body=True)
    text(ax, 102, 63, "Two tiers per request: fast model plans, grades, reviews; strong model analyses and writes. "
                      "Circuit breaker: 2 failed strong attempts -> fast model for that request. Provider and "
                      "models are preferences in app.db, keys in .env.",
         size=8.3, color=INK, wrap=95, lh=1.3)
    arrow(ax, 92.5, 40, 99.5, 62, color=GREY, ls="--", lw=1.6, rad=-0.25)

    box(ax, 100, 8, 84, 45, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 102, 51.5, "Cross-cutting", size=11, weight="bold", color=NAVY)
    items = [
        ("config.py", "typed Settings from .env, validated at startup (ConfigError is critical)"),
        ("errors.py", "AppError hierarchy: severity, code, hint, reference, retryable; classify_exception()"),
        ("logging_setup.py", "app.log / errors.log / audit.log, size or time rotation, JSON option, "
                             "request-ID + secret-masking filter on every handler"),
        ("llm.py / model_registry.py", "effective_models() (prefs over .env), cached clients, FastEmbed adapters, "
                                       "live model lists per provider"),
        ("history.py", "SQLite data access: conversations, messages (JSON meta), uploads, documents, preferences"),
        ("local ML (ONNX via FastEmbed)", "bge-small-en-v1.5 (384-d), Qdrant/bm25, ms-marco-MiniLM-L-6-v2; "
                                          "cached in .cache/fastembed (~200 MB)"),
    ]
    yy = 47.5
    for n, d in items:
        text(ax, 102, yy, n, size=8.8, weight="bold", color=TEAL, mono=True)
        text(ax, 134, yy, d, size=8.2, color=INK, wrap=78, lh=1.2)
        yy -= 6.6
    footer(ax)
    save(fig, OUT / "01_system_architecture.png")


# =============================================================================
def img_02_ingestion():
    fig, ax = new_canvas()
    title(ax, "Upload screening and ingestion pipeline",
          "src/ingestion/screening.py -> pipeline.py. Quarantine in data/uploads/.staging until accepted.")
    y, h, w = 60, 26, 27
    xs = [8, 38, 68, 98, 128, 158]
    node(ax, xs[0], y, w, h, "1  File-type guardrail",
         "allow/block lists\nmagic bytes (%PDF-, OOXML parts)\nno vbaProject.bin (macros)\nzip bomb: >100x or >250 MB\n"
         "double extension, hidden files\nsize / page limits\nSHA-256 duplicate", ec=AMBER, body_size=7.8)
    node(ax, xs[1], y, w, h, "2  Stage + parse",
         "copy to .staging/\npypdf, python-docx, pandas,\nopenpyxl, json/yaml safe_load\nunreadable -> rejected",
         ec=TEAL, body_size=7.8)
    node(ax, xs[2], y, w, h, "3  Content scan",
         "secrets: AWS, GitHub, Slack,\nGoogle tokens, private keys,\nJWTs, conn strings, password=\n-> [REDACTED_*]\n"
         "injection phrases -> flag only\n(untrusted=true)", ec=TEAL, body_size=7.8)
    node(ax, xs[3], y, w, h, "4  Domain relevance",
         "6 excerpts, bge-small\nmargin = sim(domain protos)\n  - sim(off-topic protos)\n>= 0.05  accept\n"
         "< 0.0   reject\n0..0.05 -> fast LLM, conf>=0.6\nelse needs review", ec=AMBER, body_size=7.8,
         mono_body=False)
    node(ax, xs[4], y, w, h, "5  Chunk",
         "recursive splitter: headings,\nparagraphs, lines, sentences\n1000 chars / 150 overlap\nYAML: split on ---\n"
         "tables: schema chunk +\nrow groups with row range\nSource: header on every chunk", ec=TEAL, body_size=7.8)
    node(ax, xs[5], y, w, h, "6  Embed + store",
         "dense: bge-small-en-v1.5\n  384-d cosine\nsparse: Qdrant/bm25 + IDF\ndeterministic UUID\n"
         "(file hash, position, content)\n-> idempotent re-index\nCSV/XLSX -> DuckDB tables", ec=GREEN, body_size=7.8)
    for a, b in zip(xs[:-1], xs[1:]):
        arrow(ax, a + w + 0.3, y + h / 2, b - 0.3, y + h / 2, color=NAVY, ms=20)

    # rejects row
    text(ax, 8, 54, "Exits", size=11, weight="bold", color=NAVY)
    rej = [(8, "blocked type", "legacy .doc/.xls, macro files, executables, archives, images", RED),
           (38, "unreadable", "encrypted / scanned PDF, invalid OOXML, non-UTF-8 text, bad JSON/YAML", RED),
           (68, "duplicate", "same SHA-256 or same file name already indexed", RED),
           (98, "off-topic", "margin < 0, or LLM says not relevant", RED),
           (128, "needs review", "borderline + low confidence, or no API key: Add anyway / Don't add", AMBER),
           (158, "accepted", "promoted to data/uploads/, tagged with up to 3 domains", GREEN)]
    for x, h1, d, col in rej:
        fc = {RED: RED_LIGHT, AMBER: AMBER_LIGHT, GREEN: GREEN_LIGHT}[col]
        box(ax, x, 40, 27, 11.5, fc=fc, ec=fc)
        text(ax, x + 2, 50, h1, size=9.5, weight="bold", color=col)
        text(ax, x + 2, 46.5, d, size=7.8, color=INK, wrap=30, lh=1.2)

    # calibration box
    box(ax, 8, 8, 110, 29, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 10, 35, "Why contrastive scoring (calibration, 38 documents, 2026-10-25)", size=11, weight="bold", color=NAVY)
    text(ax, 10, 30.5, "Absolute similarity does not separate the classes: HR leave policy 0.635 and sales table 0.650 "
                       "score above a valid Kubernetes manifest 0.613. Subtracting the best off-topic prototype "
                       "similarity gives a margin that does:", size=8.6, color=INK, wrap=110, lh=1.3)
    table(ax, 10, 23.5, 106, ["", "lowest margin", "highest margin"], [
        [("on-topic (24 docs)",), "+0.056  (nginx access log)", "+0.427"],
        [("off-topic (14 docs)",), "-0.179", "+0.020  (travel-expense policy)"],
    ], [34, 40, 32], row_h=3.8, size=8.6, head_size=8.6, mono_cols=(1, 2))
    text(ax, 10, 11.6, "No off-topic document is auto-accepted; the three nearest (0.000 to +0.020) land in the LLM band. "
                    "Pinned by tests/test_screening.py::test_near_miss_never_auto_accepted.",
         size=8.2, color=GREY, wrap=115)
    box(ax, 122, 8, 62, 29, fc=NAVY, ec=NAVY)
    text(ax, 124, 35, "Domain tagging (descriptive only)", size=11, weight="bold", color=WHITE)
    text(ax, 124, 30.5, "score = mean embedding similarity + 0.02 per keyword hit (cap 5). Domains within 0.025 of "
                        "the top are kept, max 3. Keywords matter for terse YAML manifests. Ten domains in "
                        "src/guardrails/domains.py; adding one is a single Domain entry plus re-running the "
                        "calibration tests.", size=8.4, color=WHITE, wrap=62, lh=1.3)
    footer(ax)
    save(fig, OUT / "02_ingestion_pipeline.png")


# =============================================================================
def img_03_retrieval():
    fig, ax = new_canvas()
    title(ax, "Hybrid retrieval with reranking and identifier pinning",
          "src/retrieval/retriever.py over src/vectorstore/store.py (direct qdrant-client, not the LangChain wrapper)")
    node(ax, 8, 62, 26, 20, "query", "\"which hosts still run\nlog4j 2.14 (CVE-2021-44228)?\"", ec=NAVY, body_size=8.2)
    # two branches
    node(ax, 42, 74, 36, 12, "dense branch", "bge-small-en-v1.5 query vector\nprefetch limit 2 x FETCH_K = 40",
         ec=TEAL, body_size=8.2)
    node(ax, 42, 56, 36, 12, "sparse branch", "Qdrant/bm25 with IDF modifier\nprefetch limit 40  (exact tokens)",
         ec=AMBER, body_size=8.2)
    arrow(ax, 34.5, 74, 41.5, 80, color=NAVY)
    arrow(ax, 34.5, 70, 41.5, 62, color=NAVY)
    node(ax, 86, 62, 26, 20, "RRF fusion", "reciprocal rank fusion\nof both ranked lists\n-> FETCH_K = 20 candidates",
         ec=NAVY, body_size=8.2)
    arrow(ax, 78.5, 80, 85.5, 74, color=NAVY)
    arrow(ax, 78.5, 62, 85.5, 70, color=NAVY)
    node(ax, 120, 62, 28, 20, "cross-encoder rerank", "Xenova/ms-marco-MiniLM-L-6-v2\n(query, chunk) pairs scored\n"
                                                     "~0.4 s on CPU for 20 pairs", ec=TEAL, body_size=8.2)
    arrow(ax, 112.5, 72, 119.5, 72, color=NAVY)
    node(ax, 156, 62, 28, 20, "identifier pinning", "chunks containing the query's\nIDs verbatim ranked first,\n"
                                                    "reranker orders within groups\n-> TOP_K = 5", ec=AMBER,
         body_size=8.2)
    arrow(ax, 148.5, 72, 155.5, 72, color=NAVY)
    badge(ax, 170, 58, "CVE · IPv4 · INC-/DEP-/CHG-/VULN- · ATT&CK T-IDs · semver · hostnames", fc=AMBER_LIGHT,
          color=NAVY, size=7.8)

    # results table
    text(ax, 8, 50, "Retrieval evaluation: 24 golden questions (19 paraphrase, 5 identifier); a hit = the answer-bearing "
                    "chunk in the top k, not just the right file. CPU, Apple Silicon, 2026-10-26.",
         size=9.5, color=INK, wrap=150)
    rows = [
        ["Dense only", "50%", "71%", "0.56", "40%", "79%", "3"],
        ["BM25 only", "62%", "100%", "0.80", "100%", "100%", "1"],
        ["Hybrid (RRF)", "67%", "100%", "0.77", "100%", "100%", "4"],
        ["Dense + rerank", "75%", "92%", "0.82", "60%", "100%", "420"],
        [("Hybrid + rerank + pinning (default)",), ("83%",), ("100%",), ("0.91",), ("100%",), ("100%",), ("418",)],
    ]
    table(ax, 8, 43, 116, ["config", "hit@1", "hit@5", "MRR@5", "hit@5 ID", "hit@5 para", "ms/query"], rows,
          [44, 11, 11, 12, 13, 14, 11], row_h=5.0, size=8.8, head_size=8.8, mono_cols=(1, 2, 3, 4, 5, 6))
    box(ax, 128, 8, 56, 35, fc=NAVY, ec=NAVY)
    text(ax, 130, 41, "Decisions the numbers drove", size=11, weight="bold", color=WHITE)
    text(ax, 130, 36.5,
         "Hybrid over dense-only: dense misses 3 of 5 identifier queries.\n\n"
         "L-6 over L-12 reranker: MRR 0.91 vs 0.89 (noise at n=24) at half the latency.\n\n"
         "Pinning: the reranker had dropped the SIEM row with the exact IP out of the top 5; "
         "pinning took hit@5 96% -> 100%, MRR 0.84 -> 0.91.\n\n"
         "Caveat: small synthetic corpus; BM25 looks strong because questions share its vocabulary.",
         size=8.3, color=WHITE, wrap=58, lh=1.3)
    text(ax, 8, 11, "Config knobs (.env): FETCH_K=20, TOP_K=5, RERANKER_MODEL, EMBEDDING_MODEL, SPARSE_MODEL. "
                    "Dense-only and BM25-only modes exist for evaluation (python -m src.evaluation.retrieval_eval).",
         size=8.5, color=GREY, wrap=120, mono=False)
    footer(ax)
    save(fig, OUT / "03_hybrid_retrieval.png")


# =============================================================================
def img_04_agent_graph():
    fig, ax = new_canvas()
    title(ax, "Multi-agent workflow as a LangGraph StateGraph",
          "src/agents/graph.py. Supervisor plans from the capability registry; specialists append findings; "
          "writer and reviewer close the loop.")
    # nodes
    node(ax, 8, 70, 22, 14, "input guard", "rules, no LLM\noverride / extraction\nattempts -> refusal", ec=RED,
         body_size=7.8)
    node(ax, 36, 66, 30, 22, "supervisor  (fast)", "structured Plan:\n intent: answer | smalltalk |\n   out_of_scope\n"
                                                   " standalone_question\n steps[<=3]: {agent, task}\n direct_reply",
         ec=AMBER, body_size=7.6, mono_body=True)
    node(ax, 74, 78, 30, 10, "direct", "smalltalk / out-of-scope reply", ec=GREY, body_size=7.8)
    node(ax, 74, 52, 34, 22, "researcher  (fast)", "search_documents (hybrid+rerank+pin)\n-> Grade {relevant[],\n"
                                                   "   sufficient, better_query}\nif not sufficient: rewrite,\n"
                                                   "retry <= MAX_RETRIEVAL_RETRIES=2", ec=TEAL, body_size=7.6,
         mono_body=True)
    node(ax, 74, 28, 34, 22, "analyst  (strong)", "LangChain create_agent tool loop\nlist_tables, describe_table,\n"
                                                  "run_sql (DuckDB sandbox)\nsees earlier findings as context\n"
                                                  "reads SQL errors and retries", ec=TEAL, body_size=7.6,
         mono_body=True)
    node(ax, 118, 52, 30, 22, "writer  (strong)", "sources numbered S# (chunks)\nand T# (query results),\n"
                                                  "wrapped <source trust=\"untrusted\">\ncites every fact or says\n"
                                                  "\"couldn't find this\"", ec=NAVY, body_size=7.6, mono_body=True)
    node(ax, 156, 52, 28, 22, "reviewer  (fast)", "Review {grounded,\n answers_question,\n unsupported_claims[],\n"
                                                  " feedback}\nreject -> writer,\n<= MAX_ANSWER_RETRIES=1", ec=GREEN,
         body_size=7.6, mono_body=True)
    node(ax, 118, 28, 66, 12, "finalize / output guard", "mask secrets, drop citations to non-existent sources, add "
                                                         "caveats (unverified / uncited), build sources + trace",
         ec=NAVY, body_size=8, wrap=72)
    # edges
    arrow(ax, 30.5, 77, 35.5, 77, color=NAVY)
    arrow(ax, 66.5, 80, 73.5, 83, color=GREY)
    arrow(ax, 66.5, 72, 73.5, 66, color=NAVY)
    arrow(ax, 66.5, 68, 73.5, 42, color=NAVY)
    arrow(ax, 91, 51.5, 91, 50.5, color=NAVY, ms=14)  # researcher -> analyst (next step)
    text(ax, 93, 51.8, "next plan step (findings passed on)", size=7, color=GREY)
    arrow(ax, 108.5, 63, 117.5, 63, color=NAVY)
    arrow(ax, 108.5, 39, 117.5, 55, color=NAVY)
    arrow(ax, 148.5, 63, 155.5, 63, color=NAVY)
    arrow(ax, 160, 51.5, 160, 40.5, color=NAVY)
    arrow(ax, 104.5, 83, 180, 40.5, color=GREY, rad=-0.25, ls="--", lw=1.6)
    arrow(ax, 155.5, 58, 148.5, 58, color=RED, ls="--", lw=1.5, rad=0.5)
    text(ax, 149, 51.5, "rejected", size=7, color=RED)
    # researcher corrective loop
    arrow(ax, 108, 70, 108, 59, color=TEAL, rad=-1.1, lw=1.5, ms=12)
    text(ax, 109.5, 56.5, "rewrite &\nretry", size=6.8, color=TEAL, lh=1.1)
    text(ax, 8, 64, "Routing: next_step() reads plan + step index\n"
                    "on supervisor, researcher, analyst;\nafter_review() -> writer | finalize.\n"
                    "AGENT_RECURSION_LIMIT=25 bounds everything.", size=8, color=INK, lh=1.3)
    # state
    box(ax, 8, 8, 100, 17, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 10, 23.5, "AgentState (src/agents/state.py)", size=10, weight="bold", color=NAVY)
    text(ax, 10, 19.8,
         "question, history (last 6 turns), scope (document ids)\nplan: Plan, step: int\n"
         "findings[]: {agent, task, chunks | queries[{sql, columns, rows, markdown, error}], summary, ok}\n"
         "sources: S#/T# map,  answer,  review: Review,  caveat\n"
         "trace[]: {agent, action, detail, ms}   -> UI \"Technical details\" and \"Answered by ...\"",
         size=7.4, color=INK, mono=True, lh=1.4)
    text(ax, 8, 46, "Registry (src/agents/registry.py): each specialist declares key, capability text and tools; the "
                    "supervisor prompt is generated from it, so a new specialist = one entry + one node. The analyst "
                    "is dropped from plans when no tables are in scope.", size=8, color=GREY, wrap=46, lh=1.25)
    box(ax, 112, 8, 72, 17, fc=AMBER_LIGHT, ec=AMBER_LIGHT)
    text(ax, 114, 23.5, "Collaboration example", size=10, weight="bold", color=NAVY)
    text(ax, 114, 20, "\"open critical findings past SLA, and what the policy says\" -> plan [researcher, analyst]; "
                      "researcher finds \"Critical: 7 calendar days\"; analyst gets that note and runs SELECT COUNT(*) "
                      "... WHERE sla_due < CURRENT_DATE; writer cites [S1] + [T1]; reviewer approves. 55 s live.",
         size=7.6, color=INK, wrap=88, lh=1.25)
    footer(ax)
    save(fig, OUT / "04_agent_graph.png")


# =============================================================================
def img_05_guardrails():
    fig, ax = new_canvas()
    title(ax, "Defense in depth: guardrail matrix",
          "Each control, where it is enforced, and the OWASP Top 10 for LLM Applications (2025) risk it addresses.")
    rows = [
        [("Upload: file type",), "allow/block lists, magic bytes, macro + zip-bomb detection, size/page limits, filename sanitising, SHA-256 duplicates", "guardrails/file_validation.py", "LLM03 supply chain, LLM10 unbounded consumption"],
        [("Upload: topic",), "two-stage domain relevance (embedding margin, then fast LLM for the 0..0.05 band), quarantine staging", "guardrails/relevance.py, domains.py", "LLM04 data poisoning (scope control)"],
        [("Ingestion",), "secrets masked in every chunk; injection phrases flagged, chunk stored untrusted=true and labelled in the UI", "guardrails/content_scan.py, ingestion/pipeline.py", "LLM02 sensitive info, LLM01 indirect injection"],
        [("Question",), "override / prompt-extraction patterns blocked (quoted text exempt), secrets masked, length limit, audit-logged, no model call", "guardrails/query_guard.py", "LLM01 prompt injection, LLM07 system prompt leakage"],
        [("Prompting",), "passages and rows wrapped in <source trust=\"untrusted\">; every prompt says to ignore instructions inside them", "agents/prompts.py", "LLM01 indirect injection"],
        [("SQL tool",), "DuckDB enable_external_access=false + lock_configuration; single SELECT via DuckDB parser; internal tables hidden; 200-row cap; 10 s", "tables/sql_store.py", "LLM06 excessive agency"],
        [("Answer",), "reviewer groundedness + one revision; mandatory [S#]/[T#], invalid citations removed; explicit \"couldn't find\"; output secret masking; caveats", "agents/graph.py (reviewer, finalize)", "LLM09 misinformation, LLM05 output handling, LLM02"],
        [("Runtime",), "retry_transient with backoff, LLM_TIMEOUT_S=30, AGENT_RECURSION_LIMIT=25, bounded loops, fallback to passages", "llm.py, agents/graph.py, web/services.py", "LLM10 unbounded consumption"],
        [("Web",), "Jinja auto-escape, Markdown with raw HTML off, 127.0.0.1 bind, upload size cap before screening, store lock across threads", "web/main.py, rendering.py", "LLM05 improper output handling"],
    ]
    table(ax, 8, 88, 176, ["layer", "control", "enforced in src/", "OWASP LLM risk"], rows,
          [22, 86, 36, 32], row_h=6.6, size=7.9, head_size=9, mono_cols=(2,), wrap_cols={1: 78, 2: 30, 3: 30})
    text(ax, 8, 19, "Known gaps (documented in ARCHITECTURE.md > Limitations): pattern-based secret and injection detection "
                      "catches common formats only; the question guard can be phrased around (the untrusted-source framing "
                      "and the reviewer are lines two and three); single-user, no authentication; keys in .env (0600).",
         size=8.6, color=INK, wrap=175, lh=1.3)
    text(ax, 8, 12.5, "Why flag rather than reject injection text: SecOps documents legitimately describe these attacks. "
                    "Rejecting them would lose real knowledge, so chunks are marked untrusted and treated as data.",
         size=8.6, color=GREY, wrap=175, lh=1.3)
    footer(ax)
    save(fig, OUT / "05_guardrail_matrix.png")


# =============================================================================
def img_06_reliability():
    fig, ax = new_canvas()
    title(ax, "Reliability: retries, circuit breaker, degradation, cancellation",
          "Every LLM call goes through retry_transient; every agent failure has a defined fallback; users can stop a question.")
    # left: call path
    box(ax, 8, 44, 86, 44, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 10, 86, "One LLM call", size=11, weight="bold", color=NAVY)
    node(ax, 10, 66, 24, 14, "retry_transient", "LLM_RETRY_ATTEMPTS=4\nbackoff 2 s, 4 s, 8 s\n429 / 503 / 504 /\ntimeouts / connection",
         ec=TEAL, body_size=7.6, mono_body=True)
    node(ax, 38, 66, 24, 14, "LLM_TIMEOUT_S", "30 s per attempt\n(was 60; cut after\n279 s question)", ec=TEAL,
         body_size=7.6, mono_body=True)
    node(ax, 66, 66, 26, 14, "circuit breaker", "strong model: 2 attempts\nthen Models.degraded ->\nfast model for the\nrest of this request",
         ec=AMBER, body_size=7.6, mono_body=True)
    arrow(ax, 34.5, 73, 37.5, 73, color=NAVY)
    arrow(ax, 62.5, 73, 65.5, 73, color=NAVY)
    text(ax, 10, 62, "classify_exception() maps provider errors to AppError: RateLimitError (429, hint: switch model in "
                     "Settings), model-not-found, bad key, StoreLocked, Timeout. Each reaches the user once, with a "
                     "reference ID, never a traceback.", size=8.2, color=INK, wrap=100, lh=1.3)
    text(ax, 10, 51, "Per question: 4-6 LLM calls (plan, grade per research round, write, review, analyst tool turns). "
                     "Free tier: gemini-3.8-flash 20 req/day, 3.5-flash-lite 15 req/min.", size=8.2, color=GREY,
         wrap=100, lh=1.3)
    # right: degradation table
    rows = [
        ["supervisor fails", "default plan: researcher answers the question as asked"],
        ["grader fails", "all retrieved passages kept"],
        ["analyst fails", "retried like any call (strong x2, then fast); persistent failure -> finding with error, writer uses the rest"],
        ["reviewer fails", "answer shown with \"could not be checked automatically\""],
        ["writer fails", "web layer shows top passages + notice + reference ID"],
        ["runaway loop", "AGENT_RECURSION_LIMIT=25, MAX_RETRIEVAL_RETRIES=2, MAX_ANSWER_RETRIES=1"],
        ["strong model overloaded", "503/504 transient -> breaker -> fast model; UI notes \"used fast model\""],
    ]
    table(ax, 100, 88, 84, ["failure", "behaviour"], rows, [26, 58], row_h=6.0, size=7.8, head_size=9,
          mono_cols=(0,), wrap_cols={1: 48})
    # bottom: cancellation and leave
    box(ax, 8, 8, 86, 32, fc=NAVY, ec=NAVY)
    text(ax, 10, 38, "Stop button: cooperative cancellation", size=11, weight="bold", color=WHITE)
    steps = ["browser generates ask_token", "POST /ask runs agents in a worker thread; INFLIGHT[token] = cancel event",
             "user clicks Stop -> POST /ask/stop {token}", "event set; graph calls check_cancel() before every node -> CancelledError",
             "at most one in-flight model call completes; a \"Stopped\" turn is saved"]
    yy = 34
    for i, s_ in enumerate(steps):
        number_bubble(ax, 13, yy - 1, i + 1, r=1.7, fc=AMBER, color=NAVY, size=8)
        text(ax, 16.5, yy, s_, size=8.2, color=WHITE, mono=True)
        yy -= 5.2
    box(ax, 100, 8, 84, 32, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 102, 38, "Leaving the page does not cancel", size=11, weight="bold", color=NAVY)
    text(ax, 102, 33.5, "Agents finish in the worker thread and the answer is saved to the conversation. The Ask tab "
                        "returns to the last conversation (preference); if the answer is still being written, the "
                        "page shows a notice and polls /c/{id}/wait, refreshing when ready.\n\n"
                        "Logging: app.log (every request with status + ms), errors.log (WARNING+, tracebacks), "
                        "audit.log (uploads, secrets, injection flags, blocked SQL/questions, key and model changes). "
                        "Rotation by size or time, JSON option, request ID and secret masking on every handler.",
         size=8.2, color=INK, wrap=86, lh=1.3)
    footer(ax)
    save(fig, OUT / "06_reliability.png")


# =============================================================================
def img_07_evaluation():
    fig, ax = new_canvas()
    title(ax, "Evaluation: retrieval benchmark and end-to-end answer harness",
          "src/evaluation/retrieval_eval.py (no API) and answer_eval.py (API; --pause, --resume, --strong/--fast overrides)")
    # left chart: hit@1 / hit@5 / MRR per config
    box(ax, 8, 34, 96, 52, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 10, 84, "Retrieval: 5 configurations, 24 golden questions", size=11, weight="bold", color=NAVY)
    configs = ["Dense", "BM25", "Hybrid", "Dense+rerank", "Hybrid+rerank+pin"]
    hit1 = [50, 62, 67, 75, 83]
    hit5 = [71, 100, 100, 92, 100]
    mrr = [56, 80, 77, 82, 91]
    base_y, scale, gx = 44, 0.32, 14
    for i, c in enumerate(configs):
        for j, (val, col) in enumerate([(hit1[i], GREY), (hit5[i], TEAL), (mrr[i], AMBER)]):
            bx = gx + i * 18 + j * 4.6
            ax.add_patch(Rectangle((bx, base_y), 4.0, val * scale, fc=col, ec="none", zorder=4))
            text(ax, bx + 2, base_y + val * scale + 0.5, str(val), size=7, color=col, ha="center", va="bottom",
                 weight="bold")
        text(ax, gx + i * 18 + 7, base_y - 1.2, c, size=7.8, color=INK, ha="center", wrap=14, lh=1.1)
    ax.plot([12, 102], [base_y, base_y], color=GREY_LIGHT, lw=1.5, zorder=3)
    for k, (lab, col) in enumerate([("hit@1 %", GREY), ("hit@5 %", TEAL), ("MRR@5 x100", AMBER)]):
        ax.add_patch(Rectangle((12 + k * 24, 36.5), 2.5, 2.5, fc=col, ec="none", zorder=4))
        text(ax, 15.5 + k * 24, 37.7, lab, size=7.8, color=INK, va="center")
    # right: answer eval
    box(ax, 108, 34, 76, 52, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 110, 84, "Answers: 13 golden questions, gemini-3.5-flash-lite, 2026-10-30", size=10.5, weight="bold",
         color=NAVY)
    rows = [
        ["intent accuracy", ("13 / 13",), "answer / out-of-scope / blocked"],
        ["routing accuracy", ("10 / 10",), "expected specialists used"],
        ["fact recall", ("1.00",), "8 fact questions"],
        ["numeric accuracy", ("3 / 3",), "truth computed live by truth_sql"],
        ["source hit", ("8 / 8",), "cited passage from expected file"],
        ["citation rate", "10 / 11", "miss = correct \"couldn't find\" reply"],
        ["faithfulness (judge)", ("1.00",), "10 judged answers"],
        ["answer relevance (judge)", ("1.00",), "10 judged answers"],
        ["time / question", "14 s avg", "5-16 s docs, 27 s table, 55 s collab"],
    ]
    table(ax, 110, 80, 72, ["metric", "result", "over"], rows, [26, 14, 32], row_h=4.6, size=7.6, head_size=8,
          mono_cols=(1,))
    # method boxes
    box(ax, 8, 8, 56, 22, fc=NAVY, ec=NAVY)
    text(ax, 10, 28, "Method notes", size=10.5, weight="bold", color=WHITE)
    text(ax, 10, 24, "Retrieval hit = answer-bearing chunk, not file. Numeric truth is computed by SQL at run time, "
                     "so it cannot drift from the data. Deterministic metrics first; RAGAS-style faithfulness and "
                     "relevance with the fast model as judge. Harness tested with scripted models.",
         size=8, color=WHITE, wrap=60, lh=1.3)
    box(ax, 68, 8, 56, 22, fc=WHITE, ec=GREY_LIGHT)
    text(ax, 70, 28, "Default strong model, verified live", size=10.5, weight="bold", color=NAVY)
    text(ax, 70, 24, "gemini-3.8-flash under heavy provider load (50 s for a one-word reply): table question end to "
                     "end in 47 s with correct count and [T1]; a document question timed out twice and the breaker "
                     "switched to flash-lite, correct in 107 s total.", size=8, color=INK, wrap=60, lh=1.3)
    box(ax, 128, 8, 56, 22, fc=AMBER_LIGHT, ec=AMBER_LIGHT)
    text(ax, 130, 28, "Caveats", size=10.5, weight="bold", color=NAVY)
    text(ax, 130, 24, "Small synthetic corpus the prompts were developed against: numbers show the pipeline works end "
                      "to end, not how it scores on unseen data. LLM-judged metrics depend on the judge. 200 offline "
                      "tests (pytest) cover the logic without a key.", size=8, color=INK, wrap=60, lh=1.3)
    footer(ax)
    save(fig, OUT / "07_evaluation.png")


# =============================================================================
def img_08_data_runtime():
    fig, ax = new_canvas()
    title(ax, "Data model, storage layout and configuration",
          "Everything under the project folder; stop the app before CLI indexing or evaluations (embedded Qdrant is single-process).")
    rows = [
        [("data/qdrant/",), "embedded Qdrant, collection ops_knowledge", "named vectors dense (384-d cosine) + sparse (bm25, IDF); payload: text, source, page/rows, doc_id, hash, domains, untrusted; deterministic UUID per chunk"],
        [("data/tables.duckdb",), "one table per CSV / worksheet", "read via sandboxed connection; names scoped to documents in scope; dropped when a document is removed"],
        [("data/app.db",), "SQLite", "conversations, messages (role, content, JSON meta: sources, trace, agents, ms), uploads (verdict, reason), documents (catalogue), preferences (models, switches, last conversation)"],
        [("data/uploads/",), "accepted originals", ".staging/ holds quarantined and pending \"Add anyway\" files; --reindex rebuilds index + tables from here"],
        [("logs/",), "app.log, errors.log, audit.log", "LOG_ROTATION size|time|off, LOG_MAX_MB, LOG_BACKUP_COUNT, LOG_ROTATE_WHEN, LOG_FORMAT text|json"],
        [(".env",), "configuration + provider keys", "written by Settings via env_file.set_env_value (mode 0600, other lines preserved); never committed; in the submission zip only"],
        [(".cache/fastembed/",), "ONNX models (~200 MB)", "downloaded on first run; safe to delete"],
    ]
    table(ax, 8, 88, 176, ["path", "what", "details"], rows, [30, 44, 102], row_h=6.2, size=7.9, head_size=9,
          mono_cols=(0,), wrap_cols={1: 36, 2: 92})
    # config knobs
    text(ax, 8, 35.5, "Configuration knobs (src/config.py, validated at startup)", size=11, weight="bold", color=NAVY)
    knobs = [("CHUNK_SIZE", "1000"), ("CHUNK_OVERLAP", "150"), ("FETCH_K", "20"), ("TOP_K", "5"),
             ("MAX_RETRIEVAL_RETRIES", "2"), ("MAX_ANSWER_RETRIES", "1"), ("AGENT_RECURSION_LIMIT", "25"),
             ("LLM_TIMEOUT_S", "30"), ("LLM_RETRY_ATTEMPTS", "4"), ("LLM_TEMPERATURE", "0.1"),
             ("RELEVANCE_ACCEPT_MARGIN", "0.05"), ("RELEVANCE_REJECT_MARGIN", "0.0"),
             ("MAX_UPLOAD_MB", "25"), ("MAX_PDF_PAGES", "300"), ("WEB_HOST / WEB_PORT", "127.0.0.1 / 7400"),
             ("LLM_MODEL / FAST", "gemini-3.8-flash / 3.5-flash-lite")]
    for i, (k, v) in enumerate(knobs):
        col, row = i % 4, i // 4
        x = 8 + col * 44
        y = 31 - row * 5.2
        box(ax, x, y - 4.2, 42, 4.6, fc=WHITE if row % 2 == 0 else GREY_LIGHT, ec=GREY_LIGHT, radius=0.8)
        text(ax, x + 1.5, y - 1.9, k, size=7.6, weight="bold", color=TEAL, va="center", mono=True)
        text(ax, x + 41, y - 1.9, v, size=7.6, color=INK, va="center", ha="right", mono=True)
    text(ax, 8, 9.3, "Invariants: CHUNK_OVERLAP < CHUNK_SIZE, TOP_K <= FETCH_K, REJECT <= ACCEPT margin, LOG_* enums; a bad "
                     "value raises a critical ConfigError naming it.", size=8.2, color=GREY, wrap=175)
    footer(ax)
    save(fig, OUT / "08_data_and_config.png")


# =============================================================================
def img_09_stack():
    fig, ax = new_canvas()
    title(ax, "Technology stack and the reason for each choice",
          "Pinned in requirements.txt (Python 3.12 venv). Research-driven choices as of October 2026; model IDs are configurable.")
    rows = [
        [("langgraph 1.2.17",), "StateGraph with conditional edges, recursion limit, typed state", "explicit, testable control flow for the supervisor / specialist loop; no hidden agent framework magic"],
        [("langchain 1.4.7 + core 1.7.0",), "init_chat_model, structured output, create_agent tool loop", "provider-agnostic models (google_genai / openai / anthropic adapters pinned); langchain-community avoided (being sunset)"],
        [("qdrant-client 1.20.0 (embedded)",), "local path mode, named dense + sparse vectors, RRF query API", "hybrid search without a server; dense-only / sparse-only modes for evaluation"],
        [("fastembed 0.9.1 (ONNX)",), "bge-small-en-v1.5, Qdrant/bm25, ms-marco-MiniLM-L-6-v2 reranker", "CPU-only, ~200 MB, no PyTorch; small adapter in src/llm.py replaces the community wrapper"],
        [("duckdb 2.0.0",), "in-process SQL over CSV / Excel tables", "exact aggregates for the analyst; external access can be disabled and the config locked"],
        [("fastapi 0.162.0 + uvicorn 0.54.0",), "pages (Jinja2) and REST API from one service layer", "typed, async-ready, OpenAPI for free; HTMX 2 vendored for partial updates with no Node toolchain"],
        [("pypdf, python-docx, pandas 3.1, openpyxl",), "loaders per format", "pure-Python parsing; scanned PDFs rejected rather than OCR'd (roadmap)"],
        [("sqlite3 (stdlib)",), "history, uploads, documents, preferences", "zero-ops persistence for a single-user local app; schema migrated in place"],
        [("pytest (200 offline tests)",), "ScriptedChatModel = real BaseChatModel with scripted replies", "structured output and tool loops exercise LangChain's own code paths without an API key"],
    ]
    table(ax, 8, 88, 176, ["component", "used for", "why this one"], rows, [40, 62, 74], row_h=6.6, size=7.9,
          head_size=9, mono_cols=(0,), wrap_cols={1: 56, 2: 68})
    text(ax, 8, 19.5, "Models: gemini-3.8-flash (strong) and gemini-3.5-flash-lite (fast) by default because the free tier "
                    "allows development without billing; the planned gemini-2.5-flash had been retired for new users. "
                    "Settings fetches each provider's live model list (cached 10 min) with a built-in fallback and a "
                    "Custom entry, because hard-coded IDs go stale within months.",
         size=8.6, color=INK, wrap=175, lh=1.3)
    text(ax, 8, 11, "Not chosen: Streamlit (UX limits: no partial updates, theming, collapsible details), Docker for this "
                    "submission (roadmap), Qdrant server (multi-user only), PyTorch rerankers (size).",
         size=8.6, color=GREY, wrap=175, lh=1.3)
    footer(ax)
    save(fig, OUT / "09_stack_and_rationale.png")


if __name__ == "__main__":
    for fn in (img_01_architecture, img_02_ingestion, img_03_retrieval, img_04_agent_graph, img_05_guardrails,
               img_06_reliability, img_07_evaluation, img_08_data_runtime, img_09_stack):
        fn()
        print("ok", fn.__name__)
