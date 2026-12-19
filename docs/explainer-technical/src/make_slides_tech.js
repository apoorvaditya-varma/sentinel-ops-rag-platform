// Build docs/explainer-technical/slides/sentinel-ops-technical-walkthrough.pptx (16:9) for engineers / evaluators.
// Run:  NODE_PATH=<folder with pptxgenjs> node make_slides_tech.js [path/to/apply_theme.js]
"use strict";
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");

const ROOT = path.resolve(__dirname, "..");
const IMG = (n) => path.join(ROOT, "images", n);
const OUT_DIR = path.join(ROOT, "slides");
fs.mkdirSync(OUT_DIR, { recursive: true });
const OUT = path.join(OUT_DIR, "sentinel-ops-technical-walkthrough.pptx");
const REPO = "github.com/apoorvaditya-varma/sentinel-ops-rag-platform";

const THEME = {
  name: "Sentinel Ops Technical",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "1B2A3A", lt1: "FFFFFF", dk2: "0F2B46", lt2: "EEF3F7",
    accent1: "1C7293", accent2: "F4A259", accent3: "2E8B57", accent4: "C0392B",
    accent5: "D7EAF2", accent6: "6B7A8A", hlink: "1C7293", folHlink: "6B7A8A",
  },
};
const HEX = THEME.colors;
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Sentinel Ops RAG Platform: technical walkthrough";
pres.author = "Apoorvaditya Varma";
const C = pres.SchemeColor;
const FOOTER_TEXT = "Sentinel Ops RAG Platform  |  technical walkthrough  |  github.com/apoorvaditya-varma/sentinel-ops-rag-platform";
let SLIDE_NO = 0;
const _addSlide = pres.addSlide.bind(pres);
pres.addSlide = (o) => { SLIDE_NO += 1; return _addSlide(o); };

pres.defineSlideMaster({
  title: "DARK",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.6, w: 8.8, h: 1.1, fontSize: 36, bold: true, color: C.background1, margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 2.75, w: 8.8, h: 1.7, fontSize: 16, color: C.accent5, margin: 0 }, text: "" } },
    { text: { text: FOOTER_TEXT, options: { x: 0.5, y: 5.28, w: 8.4, h: 0.3, fontSize: 9, color: C.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.28, w: 0.5, h: 0.3, fontSize: 9, color: C.accent5, align: "right" },
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.6, fontSize: 26, bold: true, color: C.text2, margin: 0 }, text: "" } },
    { text: { text: FOOTER_TEXT, options: { x: 0.5, y: 5.28, w: 8.4, h: 0.3, fontSize: 9, color: C.accent6, margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.28, w: 0.5, h: 0.3, fontSize: 9, color: C.accent6, align: "right" },
});
pres.defineSlideMaster({
  title: "FULL",
  background: { color: C.background1 },
  objects: [],
  slideNumber: { x: 9.0, y: 5.28, w: 0.5, h: 0.3, fontSize: 9, color: C.accent6, align: "right" },
});

function lead(s, t) {
  s.addText(t, { x: 0.5, y: 0.92, w: 9, h: 0.4, fontSize: 12.5, color: C.accent6, margin: 0, isTextBox: true, objectName: "lead" });
}
function card(slide, x, y, w, h, heading, body, opts = {}) {
  const fill = opts.fill || C.background2;
  slide.addShape(pres.ShapeType.roundRect, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: 0.08, objectName: `card ${heading}` });
  slide.addText(heading, { x: x + 0.18, y: y + 0.1, w: w - 0.36, h: 0.38, fontSize: opts.headSize || 14, bold: true, color: opts.headColor || C.text2, valign: "middle", margin: 0, isTextBox: true, objectName: `head ${heading}` });
  const items = Array.isArray(body) ? body : [body];
  const runs = items.map((t, i) => ({ text: t, options: { bullet: Array.isArray(body) ? { indent: 12 } : false, breakLine: i < items.length - 1, paraSpaceAfter: 4 } }));
  slide.addText(runs, { x: x + 0.18, y: y + 0.55, w: w - 0.36, h: h - 0.65, fontSize: opts.bodySize || 11, color: C.text1, valign: "top", margin: 0, isTextBox: true, fontFace: opts.mono ? "Courier New" : undefined, objectName: `body ${heading}` });
}
function table(slide, rows, opts) {
  const head = rows[0].map((t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 }, fontSize: opts.fontSize || 10 } }));
  const body = rows.slice(1).map((r, i) => r.map((t, j) => ({ text: t, options: { fontSize: opts.fontSize || 10, color: HEX.dk1, fill: { color: i % 2 ? HEX.lt2 : HEX.lt1 }, bold: j === 0 && opts.boldFirst, fontFace: opts.monoCols && opts.monoCols.includes(j) ? "Courier New" : undefined } })));
  slide.addTable([head, ...body], { x: opts.x, y: opts.y, w: opts.w, colW: opts.colW, border: { type: "solid", pt: 0.5, color: HEX.lt2 }, margin: 0.05, valign: "middle", autoPage: false, objectName: opts.name || "table" });
}
function fullImage(section, file, notes) {
  const s = pres.addSlide({ masterName: "FULL", sectionTitle: section });
  s.addImage({ path: IMG(file), x: 0, y: 0, w: 10, h: 5.625, objectName: file });
  s.addShape(pres.ShapeType.rect, { x: 0, y: 5.25, w: 10, h: 0.375, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "footer strip" });
  s.addText(FOOTER_TEXT, { x: 0.5, y: 5.28, w: 8.4, h: 0.3, fontSize: 9, color: C.accent6, margin: 0, isTextBox: true, objectName: "footer" });
  s.addText(String(SLIDE_NO), { x: 9.0, y: 5.28, w: 0.5, h: 0.3, fontSize: 9, color: C.accent6, align: "right", margin: 0, isTextBox: true, objectName: "footer number" });
  s.addNotes(notes);
  return s;
}

// =========================================================================================
pres.addSection({ title: "Context" });
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Context" });
  s.addText("Sentinel Ops RAG Platform", { placeholder: "title" });
  s.addText([
    { text: "Technical walkthrough: an agentic, corrective RAG system for IT operations, security and governance knowledge.", options: { breakLine: true } },
    { text: "LangGraph 1.2 · LangChain 1.4 · embedded Qdrant (dense + BM25, RRF) · FastEmbed reranker · DuckDB sandbox · FastAPI + HTMX · Gemini 3.8 Flash / 3.5 Flash-Lite", options: { fontSize: 13 } },
  ], { placeholder: "body" });
  s.addNotes("This deck is for engineers and evaluators. It follows the request path: ingestion, retrieval, the agent graph, guardrails, reliability, the web/API layer, data, evaluation and the stack. Every slide has notes with the module names, so it doubles as a code tour. The full reference is docs/ARCHITECTURE.md; the handbook and setup guide cover operations.");
}
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Context" });
  s.addText("Capstone tasks mapped to the code", { placeholder: "title" });
  lead(s, "Ten required tasks; each has an owning module, a test file and a place in this deck.");
  table(s, [
    ["#", "Task", "Where", "Slide"],
    ["1", "Foundation: config, logging, errors", "src/config.py, logging_setup.py, errors.py", "12, 14"],
    ["2", "UI and API", "src/web/ (pages, api, services, presenters, templates)", "13"],
    ["3", "Multi-format ingestion + screening", "src/ingestion/, src/guardrails/", "5, 6"],
    ["4", "Chunking", "src/ingestion/chunking.py", "6"],
    ["5", "Vector store (hybrid)", "src/vectorstore/store.py", "6, 7"],
    ["6", "Retrieval + reranking + evaluation", "src/retrieval/, src/evaluation/retrieval_eval.py", "7, 8"],
    ["7", "RAG answer generation", "src/agents/graph.py (writer), src/rag/chain.py", "9, 10"],
    ["8", "Multi-agent workflow", "src/agents/ (registry, state, prompts, tools, graph)", "9, 10"],
    ["9", "Reliability and safety", "src/guardrails/, src/tables/sql_store.py, src/llm.py", "11, 12"],
    ["10", "Deployment and documentation", "docs/, scripts/check_setup.py, answer_eval.py", "15, 16, 19"],
  ], { x: 0.5, y: 1.4, w: 9, colW: [0.4, 2.9, 4.6, 1.1], fontSize: 9.5, monoCols: [2], name: "task map" });
  s.addNotes("The brief defines ten tasks. This table is the index: for each task, the owning modules and the slide where it is covered. Tests live in tests/ and run offline (200 tests, no API key) thanks to ScriptedChatModel, a real LangChain BaseChatModel with scripted replies.");
}
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Context" });
  s.addText("Design principles", { placeholder: "title" });
  lead(s, "Each principle answers a concrete failure seen in ops text or during development.");
  table(s, [
    ["Principle", "Why", "Where"],
    ["Hybrid retrieval (dense + BM25, RRF)", "Ops text is full of exact tokens (CVE IDs, hostnames, error codes) that dense embeddings blur", "src/retrieval, src/vectorstore"],
    ["Cross-encoder reranking + ID pinning", "Over-fetch 20, keep 5; pinning stops the reranker demoting verbatim identifier matches", "src/retrieval/retriever.py"],
    ["Corrective RAG loop", "A fast model grades passages; insufficient evidence triggers a bounded query rewrite", "src/agents/graph.py (researcher)"],
    ["Text-to-SQL for tables", "Embedding rows cannot answer \"how many\"; DuckDB gives exact aggregates", "src/tables, Data Analyst"],
    ["Supervisor + specialists", "One capability per agent, registry-generated planning prompt, findings passed forward", "src/agents/registry.py"],
    ["Two-tier models + circuit breaker", "Fast model for plan/grade/review, strong for write/analyse; breaker on overload", "src/llm.py, model_registry.py"],
    ["Reviewer groundedness check", "Every claim must be supported by a cited source; one revision, then a caveat", "Reviewer node"],
    ["Untrusted documents (OWASP LLM01)", "Chunks scanned at ingestion and wrapped as data, never instructions", "src/guardrails"],
    ["Fully local data plane", "Embedded Qdrant + DuckDB + ONNX models; only the LLM call leaves the machine", "data/"],
  ], { x: 0.5, y: 1.4, w: 9, colW: [2.6, 4.4, 2.0], fontSize: 9, monoCols: [2], name: "principles" });
  s.addNotes("These are the architecture's load-bearing decisions, each tied to a reason. Hybrid retrieval and pinning came directly out of the retrieval evaluation. The corrective loop and reviewer are the answer-quality controls. Two-tier models and the breaker are a cost and availability response to Google's free tier behaviour. The local data plane is a deliberate constraint: no Docker, no servers, for this submission.");
}

// =========================================================================================
pres.addSection({ title: "Pipeline" });
fullImage("Pipeline", "01_system_architecture.png",
  "Top-down: browser and API clients hit the FastAPI web layer. pages.py returns HTML partials for HTMX; api.py returns JSON; both call the same services.py, so behaviour is identical. main.py middleware adds request IDs, timing and the single place where exceptions become AppErrors.\n\nThe core packages: guardrails and ingestion, retrieval and vectorstore, agents, tables. Below them the local data plane: embedded Qdrant, DuckDB, SQLite and the uploads folder with its quarantine.\n\nThe only outbound dependency is the LLM provider, reached through LangChain's init_chat_model, so Google, OpenAI and Anthropic are interchangeable. Cross-cutting modules on the right: config, errors, logging, llm/model_registry, history, and the ONNX models served by FastEmbed.");
fullImage("Pipeline", "02_ingestion_pipeline.png",
  "Six stations. The file-type guardrail checks bytes, not names: PDF magic, OOXML parts, vbaProject.bin for macros, zip-bomb ratio, double extensions, size and page limits, SHA-256 duplicates. Files are staged in quarantine and parsed; unreadable files are rejected with the reason.\n\nContent scan masks secrets with typed placeholders and flags injection phrases without rejecting, because security documents legitimately discuss those attacks.\n\nDomain relevance is contrastive: the margin between the best domain-prototype similarity and the best off-topic-prototype similarity, averaged over the most on-topic half of six excerpts. Thresholds 0.05 accept, 0 reject, borderline to the fast LLM with structured output and a 0.6 confidence floor, otherwise needs review. The calibration table explains why absolute similarity fails.\n\nChunking: recursive splitter 1000/150, YAML on document breaks, tables as a schema chunk plus row groups with their row range. Every chunk gets a Source header, masked secrets, an untrusted flag where relevant, and a deterministic UUID so re-indexing is idempotent.");
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Pipeline" });
  s.addText("Chunk anatomy and index layout", { placeholder: "title" });
  lead(s, "What one chunk looks like, and how the embedded Qdrant collection stores it.");
  card(s, 0.5, 1.4, 4.4, 3.6, "One chunk (point) in ops_knowledge", [
    "id: uuid5(file_hash, position, content)  -> idempotent re-index",
    "vectors: dense[384] bge-small-en-v1.5 (cosine), sparse bm25 + IDF modifier",
    "payload.text: \"Source: information_security_policy.pdf (page 1)\\n...\"",
    "payload: doc_id, source, page | row_range, domains[], untrusted: bool, hash",
    "tables: schema chunk (name, row count, columns) + row-group chunks repeating the table name and their own row range",
  ], { bodySize: 10, mono: false });
  card(s, 5.1, 1.4, 4.4, 3.6, "Query path and knobs", [
    "prefetch dense 2xFETCH_K=40 and sparse 40, fused with RRF -> FETCH_K=20",
    "rerank 20 pairs with ms-marco-MiniLM-L-6-v2 (~0.4 s CPU)",
    "identifier pinning, then TOP_K=5",
    "scope filter: payload.doc_id in the user's selected documents",
    "store is a process-wide singleton behind a threading.Lock (embedded Qdrant is single-process; CLI ingest while the app runs raises STORE_LOCKED)",
    "CSV / XLSX rows are also loaded into DuckDB, one table per sheet, for exact aggregates",
  ], { bodySize: 10 });
  s.addNotes("The chunk is the unit everything else works on. The Source header is embedded with the text, which helps retrieval and gives the citation its label. The deterministic UUID means re-indexing a file overwrites rather than duplicates. Named vectors let one collection serve dense, sparse and hybrid queries, which is how the evaluation compares modes. The store deliberately uses qdrant-client directly rather than the LangChain wrapper: separate prefetch limits and evaluation modes needed it.");
}
fullImage("Pipeline", "03_hybrid_retrieval.png",
  "The retriever in one line: hybrid search at FETCH_K=20, cross-encoder rerank, identifier pinning, TOP_K=5.\n\nThe table is the retrieval evaluation on 24 golden questions where a hit means the answer-bearing chunk, not just the right file. Dense-only misses 3 of 5 identifier queries. BM25 alone looks strong because the corpus is small and clean. Hybrid gets recall to 100 percent; the reranker lifts hit@1 from 62 to 83 percent; pinning fixed the one case where the reranker pushed the exact-IP SIEM row out of the top five, taking MRR from 0.84 to 0.91.\n\nThe L-6 reranker was chosen over L-12 because quality was within noise and latency halved. Reranking is most of the retrieval latency at about 0.4 seconds on CPU.");
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Pipeline" });
  s.addText("Retrieval evaluation: five configurations", { placeholder: "title" });
  lead(s, "24 golden questions (19 paraphrase, 5 identifier). Hit = answer-bearing chunk in top k. CPU, 2026-10-26.");
  const labels = ["Dense", "BM25", "Hybrid (RRF)", "Dense + rerank", "Hybrid + rerank + pin"];
  s.addChart(pres.ChartType.bar, [
    { name: "hit@1 %", labels, values: [50, 62, 67, 75, 83] },
    { name: "hit@5 %", labels, values: [71, 100, 100, 92, 100] },
    { name: "MRR@5 x100", labels, values: [56, 80, 77, 82, 91] },
  ], {
    x: 0.5, y: 1.4, w: 6.0, h: 3.6, barDir: "col", barGrouping: "clustered", barGapWidthPct: 50,
    chartColors: [HEX.accent6, HEX.accent1, HEX.accent2],
    showTitle: false, showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 8, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt", dataLabelFormatCode: "0",
    valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 25, valAxisLabelFontSize: 9, valAxisLabelColor: HEX.accent6, valAxisLabelFontFace: "+mn-lt",
    valGridLine: { color: HEX.lt2, size: 0.75 }, catGridLine: { style: "none" },
    catAxisLabelFontSize: 9, catAxisLabelColor: HEX.dk1, catAxisLabelFontFace: "+mn-lt",
    showLegend: true, legendPos: "b", legendFontSize: 9, legendColor: HEX.dk1, legendFontFace: "+mn-lt",
    objectName: "retrieval eval chart",
  });
  card(s, 6.7, 1.4, 2.8, 3.6, "Read-outs", [
    "Identifier queries: dense 40% hit@5, BM25 and hybrid 100%",
    "Reranker: hit@1 62% -> 83%; L-6 vs L-12 within noise at half the latency",
    "Pinning: hit@5 96% -> 100%, MRR 0.84 -> 0.91",
    "Latency: 3-4 ms without rerank, ~420 ms with",
    "Caveat: small synthetic corpus; compares configs, not absolute quality",
  ], { bodySize: 10 });
  s.addNotes("Numbers are reproducible with python -m src.evaluation.retrieval_eval, which needs no API key and runs in about a minute. The golden set is data/eval/retrieval_golden.yaml. The important story is the progression: hybrid fixes recall, the reranker fixes ordering, pinning fixes the identifier edge case the reranker introduced.");
}

// =========================================================================================
pres.addSection({ title: "Agents" });
fullImage("Agents", "04_agent_graph.png",
  "The workflow is a LangGraph StateGraph with seven nodes. START goes to the supervisor; conditional edges from supervisor, researcher and analyst are all driven by next_step, which reads the plan and the step index; writer to reviewer is fixed; after_review returns writer or finalize.\n\nThe supervisor uses structured output: intent, a standalone rewrite of follow-up questions using the last six turns, up to three steps with agent and task, and an optional direct reply. Unknown agents and the analyst-without-tables are pruned.\n\nThe researcher is the corrective loop: search tool, structured Grade with relevant indices, sufficient flag and better_query; at most two rewrites. The analyst is a LangChain create_agent tool loop over the sandboxed DuckDB; it receives earlier findings as context, which is how the SLA from the policy reaches the SQL. The writer sees numbered S# and T# sources wrapped as untrusted. The reviewer returns grounded, answers_question, unsupported_claims and feedback. Finalize is the output guard.\n\nState accumulates findings and a trace; the UI renders the trace under Technical details.");
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Agents" });
  s.addText("Agent roles, models, tools and bounds", { placeholder: "title" });
  lead(s, "Declared in src/agents/registry.py; prompts in prompts.py; structured outputs in state.py.");
  table(s, [
    ["Agent", "Model", "Tools / output", "Bound or fallback"],
    ["Supervisor", "fast", "Plan {intent, standalone_question, steps<=3, direct_reply}", "on failure: default plan = researcher answers as asked"],
    ["Document Researcher", "fast", "search_documents -> Grade {relevant[], sufficient, better_query}", "MAX_RETRIEVAL_RETRIES=2; grader failure keeps all passages"],
    ["Data Analyst", "strong (breaker -> fast)", "create_agent: list_tables, describe_table, run_sql", "sandboxed DuckDB; persistent failure -> finding with error"],
    ["Answer Writer", "strong (breaker -> fast)", "numbered S#/T# sources as <source trust=\"untrusted\">", "failure -> web layer shows passages + notice"],
    ["Reviewer", "fast", "Review {grounded, answers_question, unsupported_claims, feedback}", "MAX_ANSWER_RETRIES=1; failure -> \"could not be checked\""],
    ["Input / output guards", "none", "regex rules; citation validation; secret masking; caveats", "blocked questions audit-logged, never reach a model"],
  ], { x: 0.5, y: 1.4, w: 9, colW: [1.7, 1.5, 3.4, 2.4], fontSize: 9, boldFirst: true, name: "agent roles" });
  s.addText("Every LLM call: retry_transient (4 attempts, 2/4/8 s backoff) and LLM_TIMEOUT_S=30. AGENT_RECURSION_LIMIT=25 bounds the graph. Each question costs 4-6 LLM calls.", { x: 0.5, y: 4.45, w: 9, h: 0.5, fontSize: 10.5, color: C.accent6, margin: 0, isTextBox: true, objectName: "note" });
  s.addNotes("Two-tier model use is the cost and latency lever: planning, grading and reviewing are cheap classification-like calls, so they use the fast model; analysis and writing use the strong model, with a per-request circuit breaker that drops to the fast model after two failed strong attempts. Every row has an explicit fallback, which is what makes the system degrade rather than fail. All of this is covered by tests/test_agents.py with scripted models, including the retry bounds, SQL error recovery, researcher to analyst collaboration, follow-ups, reviewer rejection and outage behaviour.");
}

// =========================================================================================
pres.addSection({ title: "Safety & reliability" });
fullImage("Safety & reliability", "05_guardrail_matrix.png",
  "Defense in depth across nine layers, with the module that enforces each one and the OWASP LLM Top 10 (2025) risk it addresses. Three points worth making out loud.\n\nFirst, indirect prompt injection is handled at three levels: flagged at ingestion, framed as untrusted in every prompt, and caught by the reviewer if it still leaks into an answer. Flagging instead of rejecting keeps SecOps content about these attacks in the knowledge base.\n\nSecond, the SQL sandbox: DuckDB with external access disabled and configuration locked, so read_csv of /etc/passwd, COPY, ATTACH and INSTALL are all impossible; a single SELECT verified by DuckDB's own parser; hidden internal tables; a row cap and a 10-second timeout. Tests prove file reads are blocked.\n\nThird, the known gaps are documented: pattern-based detection, a question guard that a determined attacker can phrase around, single-user with no authentication, and keys in a 0600 .env file.");
fullImage("Safety & reliability", "06_reliability.png",
  "Reliability was shaped by the first live day, when Google returned 503 and 504 for the strong model and one question took 279 seconds.\n\nEvery LLM call goes through retry_transient with four attempts and exponential backoff, a 30-second timeout per attempt, and a per-request circuit breaker: two failed strong-model attempts switch that request to the fast model, including for the analyst. classify_exception maps provider errors to typed AppErrors with severity, hint and reference, so the user sees a reason and an ID, never a traceback.\n\nThe degradation table on the right lists what happens when each agent fails. Cancellation is cooperative: the browser holds a token, Stop posts it to /ask/stop, the server sets an event, and the graph checks it before every node and raises CancelledError. Leaving the page does not cancel; the answer completes in the worker thread and the conversation polls /c/{id}/wait.");

// =========================================================================================
pres.addSection({ title: "Web, data, evaluation" });
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Web, data, evaluation" });
  s.addText("Web layer and API", { placeholder: "title" });
  lead(s, "FastAPI + Jinja2 + HTMX 2 (vendored). One service layer serves both HTML partials and JSON.");
  card(s, 0.5, 1.4, 4.4, 3.65, "Endpoints (selection)", [
    "GET /  Ask page; POST /ask (HTMX, token)  POST /ask/stop  GET /c/{id}/wait",
    "GET /documents  POST /documents (multipart)  DELETE /documents/{id}  POST /documents/{id}/confirm",
    "GET /settings  POST /settings/models  /models/test  /keys  /ai-answers  /technical",
    "GET /api/health  POST /api/ask  POST /api/documents  GET /api/conversations  (OpenAPI at /api/docs)",
    "errors: {\"error\": {code, severity, message, hint, retryable, reference, request_id, detail}}",
  ], { bodySize: 9.5, mono: true });
  card(s, 5.1, 1.4, 4.4, 3.65, "Behaviour", [
    "HTMX partial swaps; out-of-band swaps refresh the History sidebar; errors re-targeted to #flash so a failure never replaces content",
    "presenters.py turns internal results into plain language; technical detail collapsed and switchable",
    "long questions: worker thread + in-flight registry keyed by client token; elapsed timer and status phases in ~150 lines of JS",
    "theme / font / size via data-* attributes set before first paint from localStorage; responsive drawer on phones",
    "Jinja auto-escape, Markdown with raw HTML off, 127.0.0.1 bind, content-hash asset URLs",
  ], { bodySize: 9.5 });
  s.addNotes("The web layer is intentionally thin. pages.py and api.py are adapters over services.py, which owns the in-flight question registry, the AI-answers switch and the model preference handling. HTMX gives partial updates without a Node toolchain. The error contract is the same across HTML and JSON: every AppError carries a severity, a hint and a reference that can be grepped in errors.log.");
}
fullImage("Web, data, evaluation", "08_data_and_config.png",
  "Everything lives under the project folder. The Qdrant collection holds named vectors and a payload with the source, position, domains and the untrusted flag. DuckDB holds one table per CSV or sheet. SQLite app.db holds conversations and messages with JSON meta (sources, trace, agents, timings), the upload history with verdicts, the document catalogue and preferences such as the selected models and the last conversation. The uploads folder has a staging quarantine. Logs rotate by size or time with an optional JSON format. The .env file holds configuration and keys; Settings writes it with mode 0600.\n\nThe configuration knobs are typed and validated at startup with explicit invariants; a bad value raises a critical ConfigError that names it.");
fullImage("Web, data, evaluation", "07_evaluation.png",
  "Two harnesses. Retrieval: 24 golden questions, five configurations, no API needed. Answers: 13 golden questions through the full agent graph, with deterministic metrics first (intent, routing, fact recall, numeric accuracy with truth computed live by SQL, source hit, citation rate) and two LLM-judged metrics (faithfulness, answer relevance, RAGAS-style, fast model as judge).\n\nResults on 2026-10-30 with gemini-3.5-flash-lite for both roles: 13/13 intent, 10/10 routing, fact recall 1.0, 3/3 numeric, 8/8 source hit, 10/11 citation where the miss is the correct couldn't-find reply, faithfulness and relevance 1.0, 14 seconds average. The default strong model was verified live separately under heavy provider load.\n\nCaveats are stated: synthetic corpus the prompts were developed against, small n, judge dependence.");
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Web, data, evaluation" });
  s.addText("Answer evaluation harness", { placeholder: "title" });
  lead(s, "python -m src.evaluation.answer_eval  (API key; --pause, --resume, --strong/--fast overrides; results in data/eval/results/)");
  table(s, [
    ["Metric", "How it is computed", "Result (2026-10-30)"],
    ["Intent accuracy", "expected answer / out_of_scope / blocked vs. supervisor + guard outcome", "13 / 13"],
    ["Routing accuracy", "expected specialist set is a subset of the agents that ran", "10 / 10"],
    ["Fact recall", "expected facts (normalised strings) present in the answer", "1.00 over 8"],
    ["Numeric accuracy", "numbers in the answer vs. truth_sql executed live against DuckDB", "3 / 3"],
    ["Source hit", "a cited S# resolves to a chunk of the expected file", "8 / 8"],
    ["Citation rate", "answered questions with at least one valid citation", "10 / 11 (miss = correct not-found)"],
    ["Faithfulness (judge)", "fast model judges each claim against the cited sources", "1.00 over 10"],
    ["Answer relevance (judge)", "fast model judges whether the answer addresses the question", "1.00 over 10"],
  ], { x: 0.5, y: 1.4, w: 9, colW: [2.0, 5.0, 2.0], fontSize: 9.5, boldFirst: true, name: "answer eval" });
  s.addText("Golden set: data/eval/answer_golden.yaml (document facts, table questions, a researcher + analyst collaboration, a not-covered question, an out-of-scope request, a blocked override). The harness is itself tested with scripted models.", { x: 0.5, y: 4.45, w: 9, h: 0.6, fontSize: 10, color: C.accent6, margin: 0, isTextBox: true, objectName: "note" });
  s.addNotes("Deterministic metrics are preferred wherever possible, and the numeric truth is computed at run time by SQL so it cannot drift from the data. LLM-judged metrics are kept to the two that are hard to compute otherwise. The harness supports pausing between questions and resuming after quota errors, which was necessary on the free tier: the default strong model allows 20 requests a day, so the run used flash-lite for both roles.");
}
fullImage("Web, data, evaluation", "09_stack_and_rationale.png",
  "The stack with the reason for each component. Two choices that matter most: LangGraph for explicit, testable control flow rather than an opaque agent framework; and FastEmbed ONNX models for a CPU-only, 200 MB local ML footprint with no PyTorch. langchain-community was avoided because it is being sunset, so there is a small adapter for FastEmbed in src/llm.py. Model IDs are configuration, and Settings fetches live model lists from each provider because hard-coded IDs go stale within months; the planned gemini-2.5-flash had already been retired when the project started.");

// =========================================================================================
pres.addSection({ title: "Limits & next" });
{
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Limits & next" });
  s.addText("Limitations and challenges", { placeholder: "title" });
  card(s, 0.5, 1.1, 4.4, 3.9, "Known limitations", [
    "4-6 LLM calls per question; free-tier quota (20/day on the default model) and provider overload dominate latency; no streaming yet",
    "No OCR: scanned PDFs rejected; legacy .doc/.xls not accepted",
    "Relevance thresholds calibrated on 38 documents; terse logs sit near the accept margin",
    "Pattern-based secret and injection detection; question guard can be phrased around",
    "Single-user, no auth, embedded single-process Qdrant; CLI ingest and evals need the app stopped",
    "Pending \"Add anyway\" uploads live in process memory",
    "Small golden sets: compare configurations, not absolute quality",
  ], { headColor: C.accent4, bodySize: 9.5 });
  card(s, 5.1, 1.1, 4.4, 3.9, "Challenges and how they were resolved", [
    "Topic screening: absolute similarity ranked HR/sales above a K8s manifest -> contrastive margin",
    "Reranker vs exact IDs: SIEM row with the query's IP dropped from top 5 -> identifier pinning",
    "LLM-written SQL could read files via read_csv -> external access off, config locked, parser-checked single SELECT",
    "Injection text in SecOps docs -> flag as untrusted instead of rejecting; quoted text exempt in the guard",
    "Provider 503/504 and a 279 s question -> transient classification, breaker, Stop with server-side cancel",
    "No API key during development -> ScriptedChatModel, 200 offline tests",
  ], { headColor: C.accent3, bodySize: 9.5 });
  s.addNotes("Limitations are stated as they are in docs/ARCHITECTURE.md. The challenges column is the engineering story: each entry was a real failure during development with a specific fix that is now covered by a test. The pinning and contrastive-margin fixes are the two that moved measured numbers.");
}
{
  const s = pres.addSlide({ masterName: "DARK", sectionTitle: "Limits & next" });
  s.addText("Roadmap and how to reproduce", { placeholder: "title" });
  s.addText([
    { text: "Next: Docker image + Qdrant service + auth for team use; quota-aware automatic model switching; streaming answers and cached searches; OCR; alert-triage and change-risk specialists; observability (OpenTelemetry traces per agent step). Full list with ordering in docs/ROADMAP.md.", options: { breakLine: true, fontSize: 14 } },
    { text: " ", options: { breakLine: true, fontSize: 8 } },
    { text: "python -m pytest -q                              # 200 offline tests", options: { breakLine: true, fontFace: "Courier New", fontSize: 12 } },
    { text: "python -m src.evaluation.retrieval_eval          # ~1 min, no key", options: { breakLine: true, fontFace: "Courier New", fontSize: 12 } },
    { text: "python -m src.evaluation.answer_eval --pause 20  # needs GOOGLE_API_KEY", options: { fontFace: "Courier New", fontSize: 12 } },
  ], { placeholder: "body" });
  s.addText("Source, docs and this deck:  " + REPO + "   |   docs/ARCHITECTURE.md · HANDBOOK.md · SETUP.md · ROADMAP.md", { x: 0.6, y: 4.65, w: 8.8, h: 0.4, fontSize: 11, color: C.accent2, margin: 0, isTextBox: true, objectName: "repo" });
  s.addNotes("Roadmap items are ordered by value in docs/ROADMAP.md: packaging and multi-user come first, then quality and cost, then new capabilities and observability. Everything in this deck can be reproduced from the repository with the three commands shown; the app must be stopped first because the embedded index allows one process.");
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  const themePath = process.argv[2];
  if (themePath) {
    const { applyTheme } = require(path.resolve(themePath));
    await applyTheme(OUT, THEME);
  }
  console.log("wrote", OUT);
})();
