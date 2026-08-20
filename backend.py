#step 1 : Setup Pydantic models for API keys
from pydantic import BaseModel
from typing import List
from fastapi import FastAPI
from ai_agent import get_response

class RequestModel(BaseModel):
    model_name :str
    model_provider:str
    messages :str
    system_prompt :str
    allow_search :bool


#step 2 : Setup AI Agent from Frontend request

app = FastAPI(title="Langraph AI  Agent")

ALLOWED_MODELS = ["llama-70b-8192", "mixtral-8x7b", "gpt-4o-mini", "llama-3.3-70b-versatile", "llama-3.1-8b-instant",]

@app.post("/chat")
def chat(request: RequestModel):
   
    """Endpoint to handle chat requests from the frontend. It processes the incoming request, invokes the AI agent, and returns the response."""

    if request.model_name not in ALLOWED_MODELS:
      return{"Invalid model name, Kindly select a valid model name from the following list"}
   
   # create AI Agent and get response form it based on the request data
    
    response = get_response(
        llm_id=request.model_name,
        query=request.messages,
        system_prompt=request.system_prompt,
        allow_search=request.allow_search,
        provider=request.model_provider
    )
    
    return response

# Step 3: Run App  & Explore Swagger docs to test the API

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000) 