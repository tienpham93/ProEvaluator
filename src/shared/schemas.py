from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class TestData(BaseModel):
    test_name: str
    json_results: Dict[str, Any]
    logs: str

class EvalResult(BaseModel):
    verdict: str # PASS, FAIL, FLAKY
    reasoning: str
    confidence: float
    trace_id: Optional[str] = None