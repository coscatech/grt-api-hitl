
from pydantic import BaseModel
from typing import List, Dict, Optional, Any

class StructuredIntent(BaseModel):
    task_type: str
    topic: str
    desired_outcome: str
    constraints: Optional[str]
    tone: Optional[str]
    urgency: Optional[str]
    contextual_details: str

class IntentRequest(BaseModel):
    intent: StructuredIntent
    model_provider: str

class RuleReviewRequest(BaseModel):
    intent: StructuredIntent
    final_rules: List[Dict[str, Any]]
    thresholds: Dict[str, float]
    model_provider: str

class DerivedRulesResponse(BaseModel):
    derived_rules: List[Dict[str, Any]]
    thresholds: Dict[str, float]
    editable: bool
    execution_ready: bool

class GRTFinalResponse(BaseModel):
    output: str
    validation: Dict[str, bool]
    score: Optional[float]
    logs: Dict[str, Any]
