
import json

from app.models.model_router import get_model_output

def derive_rules_and_thresholds(intent, model_provider):
    prompt = f"""User Intent:
Task: {intent.task_type}
Topic: {intent.topic}
Goal: {intent.desired_outcome}
Constraints: {intent.constraints}
Tone: {intent.tone}
Urgency: {intent.urgency}
Context: {intent.contextual_details}

Return a JSON with:
- 'rules': list of {{"rule": "...", "strict": true/false}}
- 'thresholds': dictionary like {{"accuracy": 0.9, "clarity_score": 0.85}}
"""
    raw_response = get_model_output(model_provider, "derive_rules", prompt)
    try:
        parsed = json.loads(raw_response.split("```json")[-1].split("```")[0])
    except:
        parsed = {"rules": [], "thresholds": {}}
    return parsed.get("rules", []), parsed.get("thresholds", {})

def generate_output(intent, model_provider):
    prompt = f"""Task: {intent.task_type}
Topic: {intent.topic}
Desired Outcome: {intent.desired_outcome}
Tone: {intent.tone}
Urgency: {intent.urgency}

Context: {intent.contextual_details}

Generate the appropriate output below.
"""
    return get_model_output(model_provider, "execute_task", prompt)

def validate_output(output, rules, thresholds):
    validations = {}
    score = 1.0
    for rule in rules:
        validations[rule] = rule.lower() in output.lower()
    return validations, score
