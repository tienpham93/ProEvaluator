import os
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from src.shared.schemas import TestData, EvalResult
from opik.integrations.langchain import OpikTracer

# State definition
class EvalState(TypedDict):
    input_data: TestData
    verdict: str
    reasoning: str
    confidence: float

def analyze_test_node(state: EvalState):
    # This is where your LangChain / LLM logic goes
    # For now, we simulate a logic check
    logs = state["input_data"].logs
    if "Timeout" in logs:
        return {"verdict": "FAIL", "reasoning": "Network Timeout detected in logs", "confidence": 0.95}
    return {"verdict": "PASS", "reasoning": "No errors found", "confidence": 0.90}

# Build the Graph
workflow = StateGraph(EvalState)
workflow.add_node("analyzer", analyze_test_node)
workflow.add_edge(START, "analyzer")
workflow.add_edge("analyzer", END)

app_graph = workflow.compile()

# The tracer will automatically pick up OPIK_URL from the .env file
def run_eval(data: TestData):
    tracer = OpikTracer(
        project_name="test-automation-eval"
    )
    
    # Run the graph
    result = app_graph.invoke(
        {"input_data": data}, 
        config={"callbacks": [tracer]}
    )
    
    return EvalResult(
        verdict=result["verdict"],
        reasoning=result["reasoning"],
        confidence=result["confidence"],
        trace_id=tracer.get_trace_id()
    )