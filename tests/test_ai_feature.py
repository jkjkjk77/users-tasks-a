import json
import pytest
from app import ai_feature

def test_demo_mode_returns_valid_summary_and_actions(monkeypatch):
    monkeypatch.delenv("AI_API_KEY", raising=False)
    result = ai_feature.generate_task_assistance(
        "برای امتحان آماده شوم. فصل‌های ۱ تا ۵ را بخوانم. تمرین‌ها را حل کنم."
    )
    assert result["mode"] == "demo"
    assert result["summary"]
    assert 1 <= len(result["action_items"]) <= 5

def test_validation_rejects_empty_summary():
    with pytest.raises(ai_feature.AIOutputError):
        ai_feature.validate_output({"summary": "", "action_items": ["مطالعه"]})

def test_validation_rejects_too_many_actions():
    with pytest.raises(ai_feature.AIOutputError):
        ai_feature.validate_output({
            "summary": "آماده شدن برای امتحان",
            "action_items": ["گام"] * 6,
        })

def test_validation_rejects_unexpected_fields():
    with pytest.raises(ai_feature.AIOutputError):
        ai_feature.validate_output({
            "summary": "خلاصه",
            "action_items": ["مطالعه"],
            "extra": "نامعتبر",
        })

def test_live_mode_uses_validated_provider_result(monkeypatch):
    monkeypatch.setenv("AI_API_KEY", "test-key")
    monkeypatch.setattr(
        ai_feature,
        "call_live_ai",
        lambda description: {
            "summary": "آماده شدن برای امتحان",
            "action_items": ["مطالعه فصل‌ها", "حل تمرین‌ها"],
        },
    )
    result = ai_feature.generate_task_assistance("برای امتحان آماده شوم و تمرین حل کنم.")
    assert result["mode"] == "live_ai"
    assert len(result["action_items"]) == 2
