
import os
import logging
from pathlib import Path

import numpy as np
import pandas as pd
import faiss

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from mcp.server.fastmcp import FastMCP


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Initialize MCP server
mcp_server = FastMCP("Customer Feedback Analytics")

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_tokens=1000
)

logging.info("MCP server configuration loaded!")


# Load saved FAISS index
faiss_index = faiss.read_index(
    str(BASE_DIR / "customer_feedback.index")
)

# Load review metadata
review_metadata = pd.read_json(
    BASE_DIR / "review_metadata.json",
    orient="records"
).to_dict(orient="records")

# Load embedding model
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

logging.info("FAISS index loaded: %s", faiss_index.ntotal)
logging.info("Review metadata loaded: %s", len(review_metadata))
logging.info("Embedding model loaded successfully!")



# Semantic search function
def search_reviews(query, top_k=5):

    query_embedding = embedding_model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = faiss_index.search(
        np.asarray(query_embedding, dtype="float32"),
        top_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        result = review_metadata[idx].copy()
        result["Similarity Score"] = float(score)

        results.append(result)

    return pd.DataFrame(results)



# Define workflow state
class FeedbackState(TypedDict):
    question: str
    retrieved_reviews: list
    answer: str


# Node 1: Retrieve customer reviews
def retrieve_reviews(state: FeedbackState):

    try:
        question = state["question"]

        results = search_reviews(question, top_k=5)

        retrieved_reviews = results.to_dict(
            orient="records"
        )

        if not retrieved_reviews:
            return {
                "retrieved_reviews": [],
                "answer": "No relevant customer reviews found."
            }

        return {
            "retrieved_reviews": retrieved_reviews
        }

    except Exception as e:

        return {
            "retrieved_reviews": [],
            "answer": f"Review retrieval failed: {str(e)}"
        }


# Node 2: Generate business insights
def generate_insight(state: FeedbackState):

    if not state["retrieved_reviews"]:
        return {
            "answer": state.get(
                "answer",
                "No relevant customer reviews found."
            )
        }

    try:

        question = state["question"]
        reviews = state["retrieved_reviews"]

        context = ""

        for i, review in enumerate(reviews, start=1):

            context += f"""
Review {i}:
Rating: {review['Rating']}
AI Sentiment: {review['AI Sentiment 3Class']}
Review Text: {review['Review Text']}
"""

        prompt = f"""
You are a careful customer feedback analyst.

Answer using ONLY the retrieved customer reviews.

Question:
{question}

Retrieved Reviews:
{context}

Instructions:
1. Identify the main feedback themes.
2. Distinguish positive and negative feedback.
3. Count only reviews that clearly support each issue.
4. Include supporting excerpts.
5. Do not invent statistics or facts.
6. State relevant reviews out of {len(reviews)}.
7. Mention when evidence is insufficient.

Provide a concise business insight.
"""

        response = llm.invoke(prompt)

        if not response.content:
            return {
                "answer": "The AI model returned an empty response."
            }

        return {
            "answer": response.content
        }

    except Exception as e:

        return {
            "answer": f"Insight generation failed: {str(e)}"
        }


# Build LangGraph workflow
workflow = StateGraph(FeedbackState)

workflow.add_node("retrieve_reviews", retrieve_reviews)
workflow.add_node("generate_insight", generate_insight)

workflow.add_edge(START, "retrieve_reviews")
workflow.add_edge("retrieve_reviews", "generate_insight")
workflow.add_edge("generate_insight", END)

feedback_app = workflow.compile()

logging.info("LangGraph workflow created successfully!")



# Register MCP tool
@mcp_server.tool()
def ask_customer_feedback(question: str) -> str:
    """
    Analyze customer reviews and generate business insights.

    Args:
        question: A question about customer feedback.
    """

    result = feedback_app.invoke({
        "question": question,
        "retrieved_reviews": [],
        "answer": ""
    })

    return result["answer"]


# Start MCP server
if __name__ == "__main__":
    mcp_server.run(transport="stdio")

