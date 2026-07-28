"""
Starter tests for the VerifAI risk scoring engine skeleton.
Run with: pytest tests/
Expand substantially in Part B Sprint 1 against the real held-out test set.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.scoring_engine import classify, rules_layer, RiskTier


def test_low_risk_internal_note():
    text = "Team lunch is moved to 1pm on Friday."
    result = rules_layer(text, audience="internal")
    assert result.tier == RiskTier.LOW


def test_high_sensitivity_keyword_escalates():
    text = "This document contains a legal compliance commitment to the board."
    result = rules_layer(text, audience="internal")
    assert result.tier in (RiskTier.MEDIUM, RiskTier.HIGH)


def test_external_audience_escalates():
    text = "Please review before we send this to the client."
    result = rules_layer(text, audience="client")
    assert result.tier != RiskTier.LOW or result.rule_score > 0


def test_classify_never_downgrades_below_rules_tier():
    text = "According to a study, this guarantee holds in 95% of cases for our client."
    rules_only = rules_layer(text, audience="client")
    combined = classify(text, audience="client")
    tier_order = {RiskTier.LOW: 0, RiskTier.MEDIUM: 1, RiskTier.HIGH: 2}
    assert tier_order[combined.tier] >= tier_order[rules_only.tier]
