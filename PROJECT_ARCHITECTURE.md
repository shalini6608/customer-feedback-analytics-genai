
# Project Architecture

## 1. Architecture Overview

The project consists of two main components:
- Customer Feedback Analytics
- GenAI-powered Customer Feedback Assistant

## 2. End-to-End Workflow

```mermaid
flowchart TD
    A["E-commerce Reviews Dataset"] --> B["Python - Data Cleaning"]
    B --> C["PostgreSQL - Data Storage"]
    C --> D["RoBERTa - Sentiment Classification"]
    D --> E["Sentiment Results"]

    E --> F["Power BI Dashboard"]

    E --> G["Sentence Transformers - Embeddings"]
    G --> H["FAISS - Vector Database"]
    H --> I["LangChain - RAG Retrieval"]
    I --> J["LangGraph - Workflow"]
    J --> K["Groq LLM"]
    K --> L["MCP Integration"]
    L --> M["Customer Feedback Insight Assistant"]
```

## 3. Component Description

| Component | Responsibility |
|---|---|
| Python | Data cleaning and preprocessing |
| PostgreSQL | Data storage and validation |
| RoBERTa | Sentiment classification |
| Sentence Transformers | Generate text embeddings |
| FAISS | Semantic similarity search |
| LangChain | Retrieval-Augmented Generation |
| LangGraph | Workflow orchestration |
| Groq LLM | Generate natural language responses |
| MCP | Expose the feedback assistant through a tool |
| Power BI | Interactive business dashboard |

## 4. Final Outputs

1. Customer sentiment classification results.
2. Interactive Power BI analytics dashboard.
3. GenAI-powered customer feedback question-answering assistant.

## 5. Project Status

Completed.
