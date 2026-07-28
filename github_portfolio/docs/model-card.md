# VerifAI Risk Classifier — Model Card (Stub)

*Following Mitchell et al. (2019), 'Model Cards for Model Reporting'. To be completed in Part B once the model layer (src/scoring_engine.py `model_layer_placeholder`) is implemented.*

## Model details
- **Developer:** Bishal Karki (solo capstone, PROF909/PROF910)
- **Model type:** Zero-shot text classifier (rules layer + transformer-based confidence signal), not a fine-tuned model
- **Version:** Part A scaffold — no trained model yet

## Intended use
- Assist, not replace, human review of GenAI-generated organisational communications
- Not intended for use on code, images, or fully autonomous agent outputs
- Not intended as a sole basis for legal, medical, or safety-critical decisions — high-sensitivity keywords always escalate to human review regardless of model confidence

## Training data
*To be documented in Part B once a labelled/held-out test set is finalised (Objective 1). Only public or synthetic communications will be used — see Section 10 (Ethics) and R7 in the risk register.*

## Evaluation
- Target: ≥85% agreement with manual risk labelling (Objective 1)
- Metrics to report: precision/recall per tier, false-negative rate (a mis-scored High-risk item as Low is the most serious failure mode — see Section 10)

## Limitations and known risks
- A rules+zero-shot hybrid is not a hallucination *detector* — it is a risk *triage* tool. It does not verify factual accuracy itself; it decides which documents need a human to do that.
- Keyword-based escalation is language- and domain-specific; will need retuning for non-English or highly technical/legal content.
- The "fail safe, not fail silent" design (Section 10) means false positives (over-escalation) are treated as acceptable; false negatives (under-escalation of genuinely high-risk content) are the design's central risk to monitor.
