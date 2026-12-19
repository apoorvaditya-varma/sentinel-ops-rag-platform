"""Render the technical GIF animations into docs/explainer-technical/animations/ (1280 x 720, looping)."""

from __future__ import annotations

import io
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "explainer" / "src"))
import explainer_lib as L  # noqa: E402
from explainer_lib import (  # noqa: E402
    AMBER, AMBER_LIGHT, GREEN, GREEN_LIGHT, GREY, GREY_LIGHT, INK, NAVY, RED, RED_LIGHT, TEAL, TEAL_LIGHT,
    WHITE, arrow, box, check_mark, cross_mark, doc_icon, new_canvas, number_bubble,
)
import matplotlib.pyplot as plt  # noqa: E402

OUT = HERE.parent / "animations"
OUT.mkdir(parents=True, exist_ok=True)
DPI = 1280 / 19.2
SCALE = 1.3
_t, _b = L.text, L.badge


def text(ax, x, y, s, size=10, **kw):
    return _t(ax, x, y, s, size=size * SCALE, **kw)


def badge(ax, x, y, s, size=9, **kw):
    return _b(ax, x, y, s, size=size * SCALE, **kw)


L.text, L.badge = text, badge


class Gif:
    def __init__(self):
        self.frames, self.durations = [], []

    def add(self, fig, seconds):
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=DPI, facecolor=fig.get_facecolor())
        plt.close(fig)
        buf.seek(0)
        self.frames.append(Image.open(buf).convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT))
        self.durations.append(int(seconds * 1000))

    def save(self, path):
        self.frames[0].save(path, save_all=True, append_images=self.frames[1:], duration=self.durations, loop=0)
        print("ok", path.name, len(self.frames), "frames", f"{path.stat().st_size // 1024} KB")


def header(ax, main, caption, step=None, total=None):
    text(ax, 8, 102, main, size=19, color=NAVY, weight="bold")
    if step:
        badge(ax, 172, 100, f"step {step} of {total}", fc=GREY_LIGHT, color=NAVY, size=8)
    box(ax, 8, 6, 176, 13, fc=NAVY, ec=NAVY)
    text(ax, 96, 12.5, caption, size=10, color=WHITE, ha="center", va="center", wrap=115, lh=1.3, mono=False)
    text(ax, 96, 1.2, "Sentinel Ops RAG Platform  |  technical explainer  |  " + L.REPO_URL, size=6.8, color=GREY,
         ha="center", va="bottom")


def node(ax, x, y, w, h, head, body, state="idle"):
    fc, ec = {"idle": (WHITE, GREY_LIGHT), "active": (AMBER_LIGHT, AMBER), "done": (GREEN_LIGHT, GREEN),
              "skip": (GREY_LIGHT, GREY_LIGHT)}[state]
    box(ax, x, y, w, h, fc=fc, ec=ec, lw=2)
    text(ax, x + 2, y + h - 1.5, head, size=9, weight="bold", color=NAVY)
    text(ax, x + 2, y + h - 6, body, size=7, color=INK, mono=True, lh=1.25)
    if state == "done":
        check_mark(ax, x + w - 3, y + 2.5, s=1.2)


# ---------------------------------------------------------------------------------
def anim_graph_execution():
    g = Gif()
    Q = "How many open critical findings are past their SLA, and what does the policy say?"
    nodes = {
        "guard": (8, 70, 22, 16, "input guard", "query_guard\nno LLM"),
        "supervisor": (34, 70, 28, 16, "supervisor", "fast · Plan\nstructured output"),
        "researcher": (66, 70, 30, 16, "researcher", "fast · search\nGrade · rewrite"),
        "analyst": (66, 48, 30, 16, "analyst", "strong · create_agent\nrun_sql sandbox"),
        "writer": (100, 70, 28, 16, "writer", "strong · S#/T#\ncitations"),
        "reviewer": (132, 70, 26, 16, "reviewer", "fast · Review\ngrounded?"),
        "finalize": (132, 48, 26, 16, "finalize", "mask · caveats\nsources · trace"),
    }
    order = ["guard", "supervisor", "researcher", "analyst", "writer", "reviewer", "finalize"]
    state_lines = [
        "question = \"How many open critical findings ... policy say?\"",
        "plan = {intent: answer, steps: [researcher: \"critical SLA\", analyst: \"count overdue\"]}",
        "findings[0] = {agent: researcher, chunks: 2 (graded relevant), summary: \"Critical: 7 calendar days\"}",
        "findings[1] = {agent: analyst, queries: [SELECT COUNT(*) ... WHERE sla_due < CURRENT_DATE -> 4]}",
        "answer = \"4 open critical findings are past the 7-day SLA [T1][S1] ...\"",
        "review = {grounded: true, answers_question: true, unsupported_claims: []}",
        "caveat = None; sources = {S1, S2, T1}; trace = 7 steps, 55 s",
    ]
    trace = ["guard  ok  3 ms", "supervisor  plan  1.9 s", "researcher  search+grade  6.2 s",
             "analyst  3 tool calls  21 s", "writer  draft  18 s", "reviewer  approve  4.1 s", "finalize  0.1 s"]
    caps = [
        "Input guard: regex rules only, no model call. Override and extraction patterns are refused; quoted text is exempt.",
        "Supervisor (fast model) returns a structured Plan: intent, standalone question and up to 3 steps chosen from the registry.",
        "Researcher: hybrid search -> rerank -> pin, then a structured Grade; insufficient evidence triggers a rewrite (bounded by MAX_RETRIEVAL_RETRIES=2).",
        "Analyst: LangChain create_agent loop over list_tables / describe_table / run_sql, with the researcher's finding as context.",
        "Writer (strong model) writes only from numbered sources S# and T#, wrapped as untrusted data.",
        "Reviewer (fast model) checks groundedness; a rejection sends feedback back to the writer once (MAX_ANSWER_RETRIES=1).",
        "Finalize: output guard masks secrets, drops dangling citations, adds caveats, and emits answer + sources + trace.",
    ]

    def frame(i):
        fig, ax = new_canvas()
        header(ax, "LangGraph execution of one question", caps[i], i + 1, len(order))
        text(ax, 8, 93, Q, size=9, color=INK, style="italic")
        for j, k in enumerate(order):
            x, y, w, h, hd, bd = nodes[k]
            st = "done" if j < i else "active" if j == i else "idle"
            node(ax, x, y, w, h, hd, bd, st)
        # edges
        arrow(ax, 30.5, 78, 33.5, 78, color=NAVY, ms=12)
        arrow(ax, 62.5, 78, 65.5, 78, color=NAVY, ms=12)
        arrow(ax, 81, 69.5, 81, 64.5, color=NAVY, ms=12)
        arrow(ax, 96.5, 56, 99.5, 72, color=NAVY, ms=12)
        arrow(ax, 128.5, 78, 131.5, 78, color=NAVY, ms=12)
        arrow(ax, 145, 69.5, 145, 64.5, color=NAVY, ms=12)
        arrow(ax, 131.5, 74, 128.5, 74, color=RED, ls="--", lw=1.2, ms=10, rad=0.6)
        # state panel
        box(ax, 8, 22, 176, 22, fc=WHITE, ec=GREY_LIGHT)
        text(ax, 10, 42.5, "AgentState (accumulates; later agents read earlier findings)", size=8.5, weight="bold",
             color=NAVY)
        yy = 38.5
        for j in range(i + 1):
            text(ax, 10, yy, state_lines[j], size=6.6, color=INK if j == i else GREY, mono=True)
            yy -= 2.6
        # trace panel
        box(ax, 162, 48, 22, 38, fc=NAVY, ec=NAVY)
        text(ax, 164, 84.5, "trace[]", size=8.5, weight="bold", color=WHITE)
        yy = 80
        for j in range(i + 1):
            text(ax, 164, yy, trace[j], size=5.6, color=AMBER if j == i else TEAL_LIGHT, mono=True, wrap=22, lh=1.1)
            yy -= 4.6
        return fig

    for i in range(len(order)):
        g.add(frame(i), 2.6 if i not in (3, 4) else 3.0)
    g.save(OUT / "anim_graph_execution.gif")


# ---------------------------------------------------------------------------------
def anim_hybrid_retrieval():
    g = Gif()
    Q = "which hosts still run log4j 2.14 (CVE-2021-44228)?"
    chunks = {
        "c1": "policy: critical fixes within 7 days", "c2": "runbook: rotate keys after patching",
        "c3": "scan row: app-web-03 log4j 2.14.1 CVE-2021-44228", "c4": "scan row: batch-01 log4j 2.14.0 CVE-2021-44228",
        "c5": "postmortem: payment API outage", "c6": "deploy log: web rollout 2026-10",
        "c7": "scan row: db-02 openssl 1.1.1", "c8": "runbook: crashloopbackoff triage",
    }
    dense = ["c1", "c3", "c5", "c2", "c4", "c8"]          # by meaning
    sparse = ["c3", "c4", "c7", "c6", "c1", "c2"]         # by exact tokens
    rrf = ["c3", "c1", "c4", "c2", "c5", "c7", "c6", "c8"]
    rerank = ["c3", "c1", "c2", "c4", "c5"]               # reranker demotes the ID-bearing c4
    pinned = ["c3", "c4", "c1", "c2", "c5"]               # pinning restores it

    def column(ax, x, y, w, title, items, color, hi=(), scores=None, h_per=4.2, n=None):
        box(ax, x, y - 3 - h_per * (n or len(items)) - 1, w, 3 + h_per * (n or len(items)) + 2, fc=WHITE,
            ec=color, lw=1.8)
        text(ax, x + 2, y, title, size=8.5, weight="bold", color=NAVY)
        yy = y - 4.5
        for r, c in enumerate(items):
            fc = AMBER_LIGHT if c in hi else (GREY_LIGHT if r % 2 else WHITE)
            box(ax, x + 1.5, yy - 3.4, w - 3, 3.6, fc=fc, ec=fc, radius=0.6)
            label = f"{r + 1:>2}. {c}  {chunks[c]}"
            if scores:
                label += f"   {scores[r]}"
            text(ax, x + 2.5, yy - 1.6, label, size=6.2, color=INK, va="center", mono=True)
            yy -= h_per

    def frame(stage, cap, step):
        fig, ax = new_canvas()
        header(ax, "Hybrid retrieval: dense + BM25 -> RRF -> rerank -> identifier pinning", cap, step, 5)
        text(ax, 8, 93, "query: " + Q, size=8.5, color=INK, mono=True)
        badge(ax, 150, 93.5, "identifiers found: CVE-2021-44228, 2.14", fc=AMBER_LIGHT, color=NAVY, size=7)
        if stage >= 1:
            column(ax, 8, 86, 56, "dense (bge-small, cosine)  prefetch 40", dense, TEAL, n=6)
            column(ax, 8, 54, 56, "sparse (BM25 + IDF)  prefetch 40", sparse, AMBER, n=6,
                   hi=("c3", "c4") if stage >= 1 else ())
        if stage >= 2:
            column(ax, 70, 86, 56, "RRF fused  ->  FETCH_K = 20 (8 shown)", rrf, NAVY,
                   scores=["0.033", "0.031", "0.030", "0.028", "0.016", "0.016", "0.015", "0.014"], n=8)
            arrow(ax, 64.5, 70, 69.5, 70, color=NAVY, ms=12)
        if stage >= 3:
            column(ax, 132, 86, 52, "cross-encoder rerank  (top 5)", rerank, TEAL,
                   hi=("c4",), scores=["8.1", "5.9", "4.2", "3.7", "1.1"], n=5)
            arrow(ax, 126.5, 70, 131.5, 70, color=NAVY, ms=12)
            text(ax, 134, 56, "c4 carries the CVE verbatim but is ranked 4th:\ncross-encoders do not treat IDs as must-match.",
                 size=6.8, color=RED, lh=1.25)
        if stage >= 4:
            column(ax, 132, 48, 52, "after identifier pinning  ->  TOP_K = 5", pinned, GREEN, hi=("c3", "c4"), n=5)
            arrow(ax, 158, 54, 158, 50.5, color=NAVY, ms=12)
        return fig

    g.add(frame(0, "The retriever extracts identifiers from the query (CVE IDs, IPv4, ticket prefixes, ATT&CK IDs, semver, hostnames) before searching.", 1), 2.4)
    g.add(frame(1, "Two branches run against the same Qdrant collection: dense finds paraphrases (policy, runbook); BM25 finds the exact tokens (both scan rows).", 2), 3.0)
    g.add(frame(2, "Reciprocal Rank Fusion merges the two ranked lists into FETCH_K=20 candidates. Neither branch alone had the full picture.", 3), 2.8)
    g.add(frame(3, "ms-marco-MiniLM-L-6-v2 scores each (query, chunk) pair, ~0.4 s on CPU. It improves ordering but demotes the second scan row.", 4), 3.2)
    g.add(frame(4, "Identifier pinning ranks chunks that contain the query's IDs verbatim first; the reranker orders within groups. hit@5 96% -> 100%, MRR 0.84 -> 0.91.", 5), 3.6)
    g.save(OUT / "anim_hybrid_retrieval.gif")


# ---------------------------------------------------------------------------------
def anim_upload_screening():
    g = Gif()
    stages = ["file type", "stage + parse", "content scan", "relevance margin", "LLM classifier", "verdict"]
    files = [
        ("runbook_k8s.txt", TEAL, [("ok", "text/plain, 1.2 KB"), ("ok", "utf-8, parsed"), ("ok", "no secrets"),
                                   ("ok", "margin +0.31 >= 0.05"), ("skip", "not needed"), ("accept", "Added · devops")]),
        ("travel_policy.pdf", AMBER, [("ok", "%PDF-, 3 pages"), ("ok", "text extracted"), ("ok", "no secrets"),
                                      ("warn", "margin +0.012 (0..0.05)"), ("ok", "relevant=false conf 0.92"),
                                      ("reject", "Not added · off-topic")]),
        ("lasagna_recipe.pdf", RED, [("ok", "%PDF-, 1 page"), ("ok", "text extracted"), ("ok", "no secrets"),
                                     ("fail", "margin -0.15 < 0"), ("skip", "not reached"), ("reject", "Not added · off-topic")]),
        ("budget_2026.xlsm", RED, [("fail", "macro-enabled (vbaProject.bin)"), ("skip", ""), ("skip", ""),
                                   ("skip", ""), ("skip", ""), ("reject", "Not added · blocked type")]),
        ("db_runbook.docx", TEAL, [("ok", "OOXML, 12 parts"), ("ok", "python-docx"), ("warn", "password= masked x2"),
                                   ("ok", "margin +0.22"), ("skip", "not needed"), ("accept", "Added · warning: secrets hidden")]),
    ]
    cols = {"ok": (GREEN_LIGHT, GREEN), "warn": (AMBER_LIGHT, AMBER), "fail": (RED_LIGHT, RED),
            "skip": (GREY_LIGHT, GREY), "accept": (GREEN, WHITE), "reject": (RED, WHITE)}

    def frame(upto_file, upto_stage, cap, step):
        fig, ax = new_canvas()
        header(ax, "Upload screening decisions (src/ingestion/screening.py)", cap, step, 6)
        x0, y0, cw, rh = 36, 88, 24.5, 11
        text(ax, 8, y0 + 4, "file", size=8, weight="bold", color=NAVY)
        for j, s_ in enumerate(stages):
            text(ax, x0 + j * cw + cw / 2, y0 + 4, f"{j + 1} {s_}", size=7.6, weight="bold", color=NAVY, ha="center")
        for i, (name, col, cells) in enumerate(files):
            y = y0 - 1 - i * rh
            if i > upto_file:
                break
            doc_icon(ax, 8, y - 8, w=5, h=6.5, ec=col, label=None)
            text(ax, 14.5, y - 2, name, size=7, color=col, weight="bold", mono=True)
            for j, (kind, note) in enumerate(cells):
                if i == upto_file and j > upto_stage:
                    break
                fc, ec = cols[kind]
                box(ax, x0 + j * cw + 1, y - 9.5, cw - 2, 8.5, fc=fc, ec=fc, radius=1)
                tc = WHITE if kind in ("accept", "reject") else INK
                if kind == "ok":
                    check_mark(ax, x0 + j * cw + 3.5, y - 5, s=0.9)
                elif kind == "fail":
                    cross_mark(ax, x0 + j * cw + 3.5, y - 5, s=0.8)
                text(ax, x0 + j * cw + (6 if kind in ("ok", "fail") else 2.5), y - 5.2, note, size=6.2, color=tc,
                     va="center", wrap=26, lh=1.1, weight="bold" if kind in ("accept", "reject") else "normal")
        text(ax, 8, 30, "Thresholds: RELEVANCE_ACCEPT_MARGIN=0.05, RELEVANCE_REJECT_MARGIN=0.0; LLM confidence >= 0.6 or "
                        "-> needs review. Margin = best similarity to domain prototypes minus best similarity to off-topic "
                        "prototypes, averaged over the most on-topic half of 6 excerpts.", size=7.4, color=GREY, wrap=150,
             lh=1.3)
        return fig

    g.add(frame(0, 5, "A plain-text runbook: valid type, parses, no secrets, margin far above 0.05, accepted and tagged devops. No LLM call.", 1), 2.8)
    g.add(frame(1, 3, "A travel-expense policy lands in the borderline band (0 to 0.05): the cheapest off-topic near miss on the calibration set.", 2), 2.6)
    g.add(frame(1, 5, "Only borderline files go to the fast LLM classifier (structured output, excerpts wrapped as untrusted). conf 0.92 not relevant: rejected.", 3), 3.0)
    g.add(frame(2, 5, "A recipe scores a negative margin and is rejected locally; the LLM stage is never reached.", 4), 2.4)
    g.add(frame(3, 5, "A macro-enabled workbook fails the file-type guardrail on its bytes (vbaProject.bin inside the OOXML zip). Nothing else runs.", 5), 2.6)
    g.add(frame(4, 5, "A DOCX with two embedded passwords: accepted, but the secrets are masked before indexing and the UI shows a warning.", 6), 3.4)
    g.save(OUT / "anim_upload_screening.gif")


if __name__ == "__main__":
    anim_graph_execution()
    anim_hybrid_retrieval()
    anim_upload_screening()
