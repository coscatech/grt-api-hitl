
# GRT API Framework (Human-in-the-Loop)

A modular framework to:
- Accept structured user intent
- Use AI to suggest rules and thresholds
- Allow review/edit by human
- Then execute and validate

## Routes

### POST `/grt/derive`
Input: IntentRequest
→ Derives rules + thresholds

### POST `/grt/execute-final`
Input: RuleReviewRequest
→ Executes the task using final reviewed config

## Run
```bash
uvicorn app.main:app --reload
```
