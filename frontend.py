#step 1 : Setup UI with streamlit (model provider , model, system prompt,allow_search ,query)
import requests
import streamlit as st
import os

st.set_page_config(page_title="LangGraph  Agent UI",  layout="centered")
st.title("AI Chatbot Agents")
st.write("Welcome to the AI Chatbot Agents interface.")

system_prompt = st.text_area("Define Your AI Agent", height =70, placeholder="You are a helpful assistant.")

Model_Name_GROQ = [ "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "qwen/qwen3.6-27b"]
Model_Name_OpenAI = ["gpt-4o-mini"]

provider = st.radio("Select Model Provider", ["Groq", "OpenAI"])

if provider == "Groq":
    selected_model = st.selectbox("Select a Groq Model", Model_Name_GROQ)
elif provider == "OpenAI":
    selected_model = st.selectbox("Select an OpenAI Model", Model_Name_OpenAI)
    
allow_search = st.checkbox("Allow Search Tool", value=False)   

user_query = st.text_area("Enter your query here", height=150, placeholder="Type your message here...")


url = os.getenv("BACKEND_URL", "http://localhost:8000") + "/chat"

if st.button("Send"):
    if not user_query.strip():
        #step 2 : connect the backend via url 
        st.warning("Please enter a query before sending.")
    else:
        with st.spinner("Generating response..."):
            
            
            payload = {
                "model_name": selected_model,
                "model_provider": provider,
                "messages": user_query,
                "system_prompt": system_prompt,
                "allow_search": allow_search
            }

            response = requests.post(url, json=payload)
            
        if response.status_code == 200:
            st.success("Response received!")
            st.write(response.json())
        else:
            st.error(f"Error {response.status_code}")
            st.write(response.text)

        