
from fastapi import FastAPI
from app.schemas import IntentRequest, RuleReviewRequest, GRTFinalResponse, DerivedRulesResponse
from app.models.model_router import get_model_output
from app.grt_engine import derive_rules_and_thresholds, validate_output, generate_output

app = FastAPI()

@app.post("/grt/derive", response_model=DerivedRulesResponse)
def derive_rules(request: IntentRequest):
    rules, thresholds = derive_rules_and_thresholds(request.intent, request.model_provider)
    return DerivedRulesResponse(
        derived_rules=rules,
        thresholds=thresholds,
        editable=True,
        execution_ready=False
    )

@app.post("/grt/execute-final", response_model=GRTFinalResponse)
def execute_final(request: RuleReviewRequest):
    generated = generate_output(request.intent, request.model_provider)
    validation, score = validate_output(generated, [r["rule"] for r in request.final_rules], request.thresholds)
    strict_ok = all(r.get("strict") is False or validation.get(r["rule"], False) for r in request.final_rules)

    return GRTFinalResponse(
        output=generated,
        validation=validation,
        score=score,
        logs={
            "rules_used": request.final_rules,
            "thresholds": request.thresholds,
            "strict_rules_respected": strict_ok
        }
    )
