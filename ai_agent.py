from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage

# step 1 : Setup Api Keys  fro groq  and Tavily

load_dotenv()

Groq_api_key = os.getenv("GROQ_API_KEY")
OpenAI_api_key = os.getenv("OPENAI_API_KEY")
Tavily_api_key = os.getenv("TAVILY_API_KEY")


# Step 2: Setup  LLM & tools


# openai_llm = ChatOpenAI(model="gpt-4o-mini")
# groq_llm = ChatGroq(model="llama-3.3-70b-versatile")
# search_tool = TavilySearchResults(max_results=2)   


# Step 3: Set Up  Agent with Search tool functionality


def get_response(llm_id, query, allow_search, system_prompt, provider): 
    if provider == "OpenAI":
        llm = ChatOpenAI(model=llm_id)

    elif provider == "Groq":
        llm = ChatGroq(model=llm_id)  

    else:
        return "Invalid error"

    tools = [TavilySearchResults(max_results=2)] if allow_search else []
    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=system_prompt
    )   
    state = {
        "messages": [
            ("system", system_prompt),
            ("user", query)
        ]
    }
    response = agent.invoke(state)
    messages = response.get("messages")
    ai_message = [message.content for message in messages if isinstance(message, AIMessage)]
    return  ai_message[-1]
