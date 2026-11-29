# GenAI Customer Feedback Assistant

## Overview
The GenAI assistant helps users understand customer feedback by answering questions using Retrieval-Augmented Generation (RAG).

## Technologies
- Sentence Transformers
- FAISS
- LangChain
- LangGraph
- Groq LLM
- MCP

## How It Works
1. User submits a question.
2. The question is used to retrieve relevant customer reviews.
3. FAISS performs semantic similarity search.
4. LangChain prepares the retrieved context.
5. LangGraph orchestrates the workflow.
6. Groq LLM generates a natural-language response.
7. MCP exposes the assistant functionality through a tool.

## Example Questions
- What are the common customer complaints?
- What do customers say about clothing fit and sizing?
- What are the common fabric-quality issues?
- Summarise negative customer feedback.

## Actual Assistant Responses

### Example 1: Fitting and Sizing Complaints

**Question:**

What are the common customer complaints about fitting and sizing?

**Retrieval Results:**

The assistant retrieved 5 relevant customer reviews using FAISS.

- Clothing ID 1044 – Petite length affected the overall fit.
- Clothing ID 682 – Leg edges and low-waist design caused visible bulging.
- Clothing ID 1059 – Petite size was too loose and back elastic lacked support.
- Clothing ID 1110 – Customer praised the flattering fit.
- Clothing ID 1089 – Customer reported a comfortable fit.

**GenAI Assistant Response:**

The assistant identified three fitting and sizing complaints among the five retrieved reviews:

1. Petite length and overall silhouette problems.
2. Leg and waist design causing visible bulging.
3. Loose back elastic affecting garment fit.

The other two reviews contained positive fit experiences.

**Business Insights:**
- Improve petite size and length information.
- Review waist and leg designs.
- Improve elastic fitting and support.

**Business Recommendation:**

Improve garment sizing consistency and provide clearer fit information to reduce customer dissatisfaction.

## Project Purpose
To convert unstructured customer reviews into useful, conversational business insights.
