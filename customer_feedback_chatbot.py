import streamlit as st
import os

os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

from customer_feedback_mcp import feedback_app
feedback_app = mcp.workflow.compile()

st.set_page_config(
    page_title="Customer Feedback AI Assistant",
    page_icon="🤖"
)

st.title("🤖 Customer Feedback AI Assistant")

st.write(
    "Ask questions about customer reviews "
    "and get AI-powered business insights."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Ask about customer feedback...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing customer feedback..."):

            try:
                result = feedback_app.invoke({
                    "question": question,
                    "retrieved_reviews": [],
                    "answer": ""
                })

                answer = result["answer"]
                st.write(answer)

            except Exception as e:
                answer = f"Error: {str(e)}"
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
