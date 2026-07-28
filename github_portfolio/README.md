# VerifAI — Risk-Based Human-in-the-Loop Verification for GenAI Communications

![Status](https://img.shields.io/badge/status-Part_A_complete-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Pathway](https://img.shields.io/badge/pathway-Build_(DSR)-orange)

> A lightweight framework that classifies GenAI-generated organisational communications by risk level and routes only the ones that need it to a human reviewer — before they go out the door.

## The problem

Organisations have adopted Generative AI for reports, policies, and client communications faster than they've built the governance to verify what it produces. Hallucinations remain one of the most reported failure modes of GenAI tools, yet today's choice is binary: manually check *everything* (killing the productivity gain) or check *nothing* (creating real accountability risk). Existing frameworks like the NIST AI RMF and ISO/IEC 42001 say human oversight matters — they don't say how to decide, document-by-document, who needs to look at it.

## The evidence

- Two-thirds of organisations are already using GenAI in one or more business functions, and adoption is accelerating (McKinsey, 2024; Stanford HAI, 2025).
- Hallucination is a structural property of how LLMs generate text, not a fixable bug — better fluency does not mean better factual accuracy (Shao, 2025; Ji et al., 2023).
- Trust in AI-generated content is a socio-technical problem: employees comply more when they know a human will check the output, not because the model is more accurate (Olden, 2026; Lazaros et al., 2026).

## The solution

VerifAI sits between GenAI drafting and dissemination as a proportionate checkpoint — not a blanket review gate.

![Architecture](docs/architecture.png)

- **Ingestion Module** — tool-agnostic; accepts drafts from any LLM.
- **Risk Scoring Engine** — rules (audience, regulatory keywords, citation density) + a lightweight zero-shot classifier assign a Low / Medium / High risk tier.
- **Verification Routing Dashboard** — Medium/High items go to a human reviewer with flagged claims highlighted; Low-risk items pass with a lightweight log only.
- **Audit Log** — every classification decision and reviewer action is recorded, producing the accountability trail governance frameworks call for but don't template.

## Tech stack

- Python 3.11, FastAPI (backend API)
- Hugging Face `transformers` (zero-shot classification)
- SQLite (audit log, dev) → PostgreSQL (production path)
- Streamlit (reviewer dashboard, Part B Sprint 2)
- pytest (test suite)

## Setup

```bash
git clone https://github.com/Rockerdf/verifai-hitl-verification.git
cd verifai-hitl-verification
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# Part B Week 1 onward — scoring engine scaffold lands in /src
python -m src.scoring_engine --help
```

## Project plan

- Full project board: see the **Projects** tab of this repository (Kanban: Backlog → Sprint Planning → In Progress → Review → Done)
- Gantt: [`docs/gantt.png`](docs/gantt.png)
- Key Part B milestones: M1 working scoring engine (Wk 3) · M2 integrated dashboard (Wk 6) · M3 evaluation data complete (Wk 8) · M4 final report + repo (Wk 10)

## Ethics, privacy and responsible AI

Governed by the ACS Code of Professional Conduct, the Australian Privacy Principles, and the NIST AI RMF's Govern/Map/Measure/Manage functions. The scoring engine is deliberately conservative — anything near a risk-tier boundary escalates to the higher tier by default ("fail safe, not fail silent"), and every decision is logged and auditable. Full treatment: [`docs/methodology.md`](docs/methodology.md) and Section 10 of the proposal.

## Sustainability

Uses a lightweight, locally-run classifier rather than repeated large-model API calls to minimise compute footprint (Green IT). The reviewer dashboard targets WCAG 2.2 AA accessibility.

## Documents

- [Proposal PDF](docs/PROF909_A3_Proposal_SHEA25101_Karki.pdf)
- [Updated Project Charter](docs/charter.md)
- [Risk Register](docs/risk-register.md)
- [RACI Matrix](docs/raci.md)
- [Methodology](docs/methodology.md)

## Contact

**Bishal Karki** — [GitHub: @Rockerdf](https://github.com/Rockerdf) — add your LinkedIn/email here before publishing.

## Acknowledgements

Academic supervisor and facilitator (PROF909, Trimester 2 2026), peer-review triad. AI Use Statement: ChatGPT and Claude used for brainstorming, writing-clarity refinement, diagram generation, and reference-format checks — see the AI Use Statement (Appendix E) in the full proposal for complete disclosure.
