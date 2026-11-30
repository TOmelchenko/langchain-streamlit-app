import os

import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

# Reads OPENROUTER_API_KEY (and optional OPENROUTER_MODEL) from .env at runtime.
load_dotenv()

DEFAULT_MODEL = "anthropic/claude-sonnet-5.5"


@st.cache_resource
def get_model(model: str) -> BaseChatModel:
    return init_chat_model(model, model_provider="openrouter")


st.set_page_config(page_title="Ask a question", page_icon=":material/chat:")
st.title("Ask a question")

if not os.getenv("OPENROUTER_API_KEY"):
    st.error("Add OPENROUTER_API_KEY to the .env file and restart the app.", title="Missing API key")
    st.stop()

with st.form("question_form", border=False):
    question = st.text_input("Your question", key="question", placeholder="What would you like to know?")
    submitted = st.form_submit_button("Ask", icon=":material/send:")

if submitted and question.strip():
    model = get_model(os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL))
    with st.spinner("Thinking..."):
        response = model.invoke(question)
    st.markdown(response.text)
