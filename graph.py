from langgraph.graph import StateGraph, START, END
from state import State
from nodes import *

def route_query(state: State):
    return f"{state['query_type']}_rag" if state['query_type'] in ['academic', 'fee'] else "general"

builder = StateGraph(State)
builder.add_node("classifier", classifier_node)
builder.add_node("academic_rag", academic_rag_node)
builder.add_node("fee_rag", fee_rag_node)
builder.add_node("general", general_node)
builder.add_node("response", response_node)

builder.add_edge(START, "classifier")
builder.add_conditional_edges("classifier", route_query, {"academic_rag": "academic_rag", "fee_rag": "fee_rag", "general": "general"})
builder.add_edge("academic_rag", "response")
builder.add_edge("fee_rag", "response")
builder.add_edge("general", "response")
builder.add_edge("response", END)

app = builder.compile()