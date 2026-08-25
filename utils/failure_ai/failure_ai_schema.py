from typing import List
from pydantic import BaseModel

class FailureAnalysis(BaseModel):
    failure_category: str
    root_cause: str
    evidence: List[str]
    recommended_fix: List[str]
    confidence: str