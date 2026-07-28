"""
VerifAI Risk Scoring Engine — Part B Sprint 1 skeleton.

This module classifies a piece of GenAI-generated organisational text into a
risk tier (LOW / MEDIUM / HIGH) using two layers:

 1. A rules layer (audience sensitivity, regulatory keywords, external
    citation/statistic density, distribution scope) that can escalate a
    document to a higher tier but never silently lowers one.
 2. A model layer (zero-shot classifier placeholder) intended to be wired up
    to a local transformer model in Part B Sprint 1.

Design principle (see proposal Section 10 — Ethics): "fail safe, not fail
silent". Any ambiguous or boundary-scoring document is escalated to the
higher tier by default, and every decision is logged (see audit_log.py,
Part B Sprint 2) rather than hidden inside an opaque score.

This is a Part A / early Part B scaffold, not a finished implementation —
the rules below are illustrative placeholders to be tuned against the
held-out labelled test set described in Objective 1 of the proposal.
"""

from dataclasses import dataclass, field
from enum import Enum
import re


class RiskTier(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


# Keywords that force at least a MEDIUM classification — tune against the
# labelled test set in Part B; this starter list follows the risk taxonomy
# in Weidinger et al. (2022) and the regulatory-sensitivity criteria
# discussed in Section 6 of the proposal.
HIGH_SENSITIVITY_KEYWORDS = [
    "legal", "regulatory", "compliance", "financial forecast", "guarantee",
    "medical", "diagnosis", "safety-critical", "contractual obligation",
    "client commitment", "board approval",
]

EXTERNAL_CLAIM_PATTERN = re.compile(
    r"\b(according to|study (found|shows)|research (shows|indicates)|"
    r"\d{1,3}(\.\d+)?\s?%|statistics show)\b",
    re.IGNORECASE,
)


@dataclass
class ScoringResult:
    tier: RiskTier
    reasons: list = field(default_factory=list)
    rule_score: int = 0
    model_score: float = 0.0  # placeholder for classifier confidence, 0-1


def rules_layer(text: str, audience: str = "internal") -> ScoringResult:
    """Deterministic, explainable first pass. Never silently downgrades."""
    reasons = []
    score = 0

    lowered = text.lower()
    for kw in HIGH_SENSITIVITY_KEYWORDS:
        if kw in lowered:
            score += 2
            reasons.append(f"High-sensitivity keyword matched: '{kw}'")

    external_claims = EXTERNAL_CLAIM_PATTERN.findall(text)
    if external_claims:
        score += len(external_claims)
        reasons.append(f"{len(external_claims)} external claim/statistic pattern(s) detected")

    if audience in ("client", "public", "regulator"):
        score += 3
        reasons.append(f"External-facing audience: '{audience}'")

    # Escalation thresholds — placeholders to be tuned in Part B Sprint 1
    # against the held-out test set (Objective 1, proposal Section 5).
    if score >= 5:
        tier = RiskTier.HIGH
    elif score >= 2:
        tier = RiskTier.MEDIUM
    else:
        tier = RiskTier.LOW

    return ScoringResult(tier=tier, reasons=reasons, rule_score=score)


def model_layer_placeholder(text: str) -> float:
    """
    Placeholder for the zero-shot classifier / self-consistency check
    (Manakul, Liusie and Gales, 2023). To be implemented in Part B Sprint 1
    using a local Hugging Face transformer model — deliberately not a paid
    API call, per the sustainability and cost-risk considerations in the
    proposal (Sections 13 and R5).
    """
    # TODO (Part B Sprint 1): replace with real inference call.
    return 0.0


def classify(text: str, audience: str = "internal") -> ScoringResult:
    """
    Combine the rules layer and model layer. Per the 'fail safe, not fail
    silent' design principle, the model layer can only escalate the rules
    layer's tier, never downgrade it.
    """
    result = rules_layer(text, audience=audience)
    result.model_score = model_layer_placeholder(text)

    if result.model_score >= 0.7 and result.tier != RiskTier.HIGH:
        result.tier = RiskTier.HIGH
        result.reasons.append("Escalated by model layer (confidence >= 0.7)")
    elif result.model_score >= 0.4 and result.tier == RiskTier.LOW:
        result.tier = RiskTier.MEDIUM
        result.reasons.append("Escalated by model layer (confidence >= 0.4)")

    return result


if __name__ == "__main__":
    sample = (
        "According to a recent study, adoption of this approach increased "
        "efficiency by 40%. This will be shared with the client next week."
    )
    outcome = classify(sample, audience="client")
    print(f"Tier: {outcome.tier.value}")
    print(f"Rule score: {outcome.rule_score}")
    for r in outcome.reasons:
        print(f"  - {r}")
