# VerifAI — Risk Register (Full)

Likelihood (L) and Impact (I) scored 1–3 (Low/Medium/High). Score = L × I. Full narrative treatment in Appendix C of the proposal; this file is the living, update-in-place version for Part B.

| # | Risk | L | I | Score | Mitigation | Owner | Status |
|---|------|---|---|-------|------------|-------|--------|
| R1 | Access to realistic labelled test data delayed beyond Part B Week 3 | M | H | 6 | Synthetic-data pipeline prepared in advance; pivot to publicly available government/council correspondence datasets; fallback dataset identified before Part B begins | Student | Open |
| R2 | Risk-classification accuracy below the 85% target on held-out test set | H | M | 6 | Iterative threshold/feature tuning across Sprints 1–2; hybrid design falls back to a conservative rules-only mode (over-escalates rather than under-escalates) | Student | Open |
| R3 | Recruitment shortfall for usability/trust evaluation (need 8+ participants) | M | M | 4 | Recruitment opens Week 5 via peer cohort, LinkedIn network, and ACS student chapter; remote/async testing protocol as fallback | Student | Open |
| R4 | Scope creep into a full enterprise-grade platform (auth, SSO, multi-tenant, live integrations) | M | M | 4 | Scope locked at the Project Charter; any addition requires a written change-request note reviewed against the 250–350-hour envelope | Student | Open |
| R5 | Model/API cost overrun from LLM classifier calls during development | L | M | 3 | Local, open-source zero-shot classifier preferred over paid API calls; hard budget cap of AUD 100; usage tracked weekly | Student | Open |
| R6 | Local hardware insufficient for classifier training/inference at scale | M | M | 4 | Lightweight pre-trained transformer models prioritised over training from scratch; quantisation as fallback; cloud GPU credits as secondary fallback | Student | Open |
| R7 | Privacy/confidentiality risk from test communications data | L | H | 3 | Data minimisation by design; only public or synthetic communications used; no real organisational/personal data without explicit, documented consent | Student | Open |
| R8 | Personal — illness or burnout during the 10-week Part B delivery window | M | H | 6 | Full buffer week (Week 8) built into the plan; Special Consideration process pre-familiarised; weekly self-check on workload alongside supervisor check-ins | Student | Open |
| R9 | Facilitator or academic-supervisor availability constrained mid-Part B | L | M | 2 | Scheduled weekly/fortnightly office hours used proactively; peer-review triad as secondary sounding board | Student | Open |
| R10 | Ethics approval delay if human-subjects usability testing requires formal sign-off | M | M | 4 | Testing protocol designed to sit within the institute's low-risk category; any required ethics application drafted Part A Week 10, submitted Part B Week 1 | Student | Open |

## Change log
- **Part A, Week 10** — register created (10 risks; carried into Appendix C of the A3 proposal).
- *(Update this section each sprint in Part B with any new/closed/re-scored risks.)*
