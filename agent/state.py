from typing import TypedDict,Optional,Literal

class AgentState(TypedDict):
    email_content:str
    sender:str
    
    #from classification
    urgency:Optional[Literal["low","medium","high"]]
    classification=Optional[Literal["bug","feature_request","general_inquiry","payment_issue","other"]]
    
    #from search
    relevant_documents:Optional[list[str]]
    
    #bug assigned
    bug_assigned_to:Optional[str]
    
    #from summarization
    draft_response:Optional[str]
    
    #dev response
    developer_response:Optional[str]