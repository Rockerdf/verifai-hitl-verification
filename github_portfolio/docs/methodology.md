# VerifAI — Methodology

## Approach: Design Science Research (DSR)

This project follows Design Science Research (Hevner, 2007; Hevner and Chatterjee, 2010), chosen because the primary output is a working artefact addressing a documented organisational gap, not a study for its own sake.

![DSR Cycles](dsr_cycles.png)

### The three cycles

- **Relevance Cycle** — grounded in the evidence and gap analysis from the Part A review (Capability–Governance Gap Matrix, NIST function-mapping, Jobs-to-be-Done analysis). Requirements (risk taxonomy, review workflow, audit trail) come from documented organisational needs, not assumption.
- **Design Cycle** — three design-build-evaluate sprints in Part B:
  1. **Sprint 1** — risk scoring engine (rules + zero-shot classifier)
  2. **Sprint 2** — routing dashboard + audit log
  3. **Sprint 3** — integration and refinement based on evaluation feedback
- **Rigor Cycle** — grounded in hallucination-detection and AI-risk-taxonomy literature (Weidinger et al., 2022; Manakul, Liusie and Gales, 2023; Ji et al., 2023; Bender et al., 2021) and model-documentation practice (Mitchell et al., 2019).

### Why DSR over the alternatives

- **Over Agile/Scrum alone** — the central success criterion is artefact evaluation against defined classification-accuracy and reviewer-trust metrics, not feature velocity. DSR's evaluation loop is built for exactly this.
- **Over a research-only mixed-methods design** — the deliverable is a working prototype an organisation could plausibly adopt, not a study whose only output is findings.
- Agile practices are still used *inside* the Design Cycle (sprint goal, daily written stand-up, sprint review), but DSR is the overarching methodology because the artefact-evaluation loop determines success, not delivery cadence.

## Evaluation plan

| Objective | Metric | Target | Method |
|---|---|---|---|
| Classification accuracy | Agreement with manual risk labelling | ≥85% | Held-out test set, 100 sample communications |
| Routing/audit traceability | Decision traceability | 100% | Test with 50 cases |
| Reviewer efficiency | Avg. verification time per Medium-risk item | <5 min | Task timing during usability testing |
| Reviewer trust | Perceived trust score | Qualitative synthesis | Post-task survey, n≥8 participants |

## References

Bender, E.M., Gebru, T., McMillan-Major, A. and Shmitchell, S. (2021) 'On the Dangers of Stochastic Parrots', *FAccT '21*.
Hevner, A.R. (2007) 'A Three Cycle View of Design Science Research', *Scandinavian Journal of Information Systems*, 19(2).
Hevner, A. and Chatterjee, S. (2010) *Design Research in Information Systems*. New York: Springer.
Ji, Z. et al. (2023) 'Survey of Hallucination in Natural Language Generation', *ACM Computing Surveys*, 55(12).
Manakul, P., Liusie, A. and Gales, M. (2023) 'SelfCheckGPT', *EMNLP 2023*.
Mitchell, M. et al. (2019) 'Model Cards for Model Reporting', *FAccT '19*.
Schwaber, K. and Sutherland, J. (2020) *The Scrum Guide*. scrumguides.org.
Weidinger, L. et al. (2022) 'Taxonomy of Risks Posed by Language Models', *FAccT '22*.
