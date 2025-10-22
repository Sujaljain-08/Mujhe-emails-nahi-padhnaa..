from agent.model import classification_model
from langchain.messages import SystemMessage, HumanMessage
from langgraph.types import interrupt, Command, RetryPolicy
from agent.state import AgentState
import json

def get_user_info(state)->Command:
    #tool to fetch user info based on email 
    user = ["name", "account_status", "subscription_level"]
    
    return Command(update={"relevant_document":user},goto="classification_node")
    
def classification_node(state:AgentState)->Command:
    email_content=state['email_content']
    
    system_prompt = f"""You are an email classification expert. Analyze the following email and classify it into one of these categories:
    - bug: Technical issues, errors, or system problems
    - payment_issue: Billing, charges, refunds, or payment problems
    - general_inquiry: Other questions or requests
    - also classify urgency of the email on three levels high, medium, low
    -in summary key add a small summary of the email content in maximum 20 words
    
    output :
    {{
        "classification":<"classification">,
        "urgency":"<"urgency">,
        "summary":"<summary>"
    }}
    """
    
    # Include both system and user message
    response_string = classification_model.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"""Classify this email into one of: bug, payment_issue, or general_inquiry, Email content: {state['email_content']}
    Sender: {state.get('sender_email', 'Unknown')}""")])
    
    result = response_string.content.split("{")[1].split("}")[0]
    
    result = "{"+result+"}"
    
    response = json.loads(result)
    
    print("result:", response["urgency"])
    
    if(response["urgency"] not in ["low","medium","high"] or response["classification"] not in ["bug","feature_request","general_inquiry","payment_issue","other"]):
        return interrupt("Classification model returned invalid output, retrying...",RetryPolicy.RETRY)
    
    if(response["classification"]=="payment_issue"):
        goto="payment_issue_node"
    
    elif(response["classification"] == "bug"):
       goto="bug_node"
    
    elif(response["classification"] == "other"):
        interrupt("Classification is 'other please allot proper urgency and classification manually")
        goto="draft_email_node"
    else:
        goto="draft_email_node"
        
    return Command(
        update={
            "urgency":response["urgency"],
            "classification":response["classification"],
            "summary":response["summary"]
        },goto=goto)
        
def bug(state)->Command:
    #create a bug in the bug tracking system
    interrupt("Creating a bug in the bug tracking system...")
    
    return Command(
        update={
            "bug_assigned_to":"developer_1"
        },
        goto="draft_email_node"
    )

def payment_issue_node(state)->Command:
    
    #handle payment issue
    dev_input = interrupt("Handling payment issue...")
    return Command(update={"developer_response":dev_input},goto="draft_email_node")

def draft_email_node(state)->Command:
    
    system_prompt=f"""
    You are an email drafting assistant. Your task is to draft a professional response email based on the following details:
    {state} 
    use all the information provided to draft a comprehensive response.
    """
    
    draft_response = classification_model.invoke([SystemMessage(content=system_prompt), HumanMessage(content="Please draft the response email accordingly.")])
 
    return Command(update={"draft_response":draft_response},goto="end_node")

def end_node(state:AgentState):
    print(state)
    