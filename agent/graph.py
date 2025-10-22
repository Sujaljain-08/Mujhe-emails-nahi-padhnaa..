# ...existing code...
from langgraph.types import RetryPolicy
from agent.nodes import get_user_info, classification_node, bug, payment_issue_node, draft_email_node, end_node
from agent.state import AgentState as AgentState
from langgraph.graph import StateGraph, START, END

# Create the graph
workflow = StateGraph(AgentState)

# Add nodes (keep START/END usage if that's the library convention)

workflow.add_node("search_documentation", get_user_info)
workflow.add_node("classify_intent", classification_node)
workflow.add_node("bug_node", bug)
workflow.add_node("payment_issue_node", payment_issue_node)
workflow.add_node("draft_email_node", draft_email_node)
workflow.add_node("end_node", end_node)

# Connect nodes (fixed names and complete paths)
workflow.add_edge(START, "search_documentation")
workflow.add_edge("search_documentation", "classify_intent")

# classify_intent uses Command(goto=...) - no edges needed from it, Command handles routing

# handlers -> end (or next step)
workflow.add_edge("bug_node", "draft_email_node")
workflow.add_edge("payment_issue_node", "end_node")
workflow.add_edge("draft_email_node", "end_node")
workflow.add_edge("end_node", END)

# Compile without checkpointer - LangGraph API handles persistence automatically
app = workflow.compile()