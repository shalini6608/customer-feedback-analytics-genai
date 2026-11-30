
# Customer Feedback Analytics Pipeline with GenAI Insight Assistant

## Project Overview

An end-to-end customer feedback analytics solution that combines Data Analytics, Machine Learning, and Generative AI to analyse e-commerce customer reviews, identify sentiment patterns, and generate meaningful business insights through a GenAI-powered assistant.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data cleaning and manipulation |
| PostgreSQL | Data storage and validation |
| RoBERTa | 3-class sentiment classification |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| LangChain | RAG implementation |
| LangGraph | AI workflow orchestration |
| Groq LLM | Generative AI responses |
| MCP | Model Context Protocol integration |
| Power BI | Interactive dashboard |

## Project Workflow

1. Data collection and exploratory analysis
2. Data cleaning and preprocessing using Python
3. Data storage and validation using PostgreSQL
4. Sentiment classification using RoBERTa
5. Sentiment model evaluation
6. Text embedding generation
7. Vector indexing using FAISS
8. RAG-based question answering
9. Workflow orchestration using LangGraph
10. Read-only MCP integration
11. Interactive Power BI dashboard development

## Project Architecture

```mermaid
flowchart TD
    A["E-commerce Reviews Dataset"]
    B["Python Data Cleaning"]
    C["PostgreSQL Database"]
    D["RoBERTa Sentiment Classification"]
    E["Sentiment Results"]

    F["Power BI Dashboard"]

    G["Text Embeddings"]
    H["FAISS Vector Database"]
    I["LangChain RAG"]
    J["LangGraph Workflow"]
    K["Groq LLM"]
    L["MCP Integration"]
    M["GenAI Insight Assistant"]

    A --> B --> C --> D --> E
    E --> F
    E --> G --> H --> I --> J --> K --> L --> M
```

## Dataset

**Women's Clothing E-Commerce Reviews Dataset**

The dataset contains customer reviews, ratings, product information, and recommendation details.

## Key Results

| Metric | Result |
|---|---:|
| Total Reviews Analysed | 22,640 |
| Positive Reviews | 17,837 (78.79%) |
| Negative Reviews | 3,557 (15.71%) |
| Neutral Reviews | 1,246 (5.50%) |

## Model Evaluation

The RoBERTa sentiment classification model was evaluated using a manually labelled validation sample.

| Metric | Result |
|---|---:|
| Validation Reviews | 43 |
| Correct Predictions | 40 |
| Incorrect Predictions | 3 |
| Accuracy | 93.02% |

Note: The accuracy represents the validation sample, not the entire dataset.

## Power BI Dashboard

The interactive Power BI dashboard presents:

- Total customer reviews
- Positive, negative, and neutral sentiment distribution
- Customer rating analysis
- Department-level feedback analysis
- Customer review details

![Customer Feedback Dashboard](Customer%20Feedback%20Dashboard.png)

## GenAI Insight Assistant

The GenAI assistant uses Retrieval-Augmented Generation (RAG) to retrieve relevant customer reviews and generate responses to feedback-related questions.

### Key Components

- Sentence Transformers for text embeddings
- FAISS for semantic retrieval
- LangChain for RAG
- LangGraph for workflow orchestration
- Groq LLM for response generation
- MCP for tool integration

### Example Questions

- What are the common customer complaints?
- What do customers say about clothing fit and sizing?
- What are the common fabric-quality issues?
- Why are customers giving low ratings?

## Project Documentation

- [Project Architecture](PROJECT_ARCHITECTURE.md)
- [Model Evaluation](MODEL_EVALUATION.md)
- [GenAI Assistant Examples](GENAI_ASSISTANT_EXAMPLES.md)

## Project Files

| File | Description |
|---|---|
| Customer Feedback Pipeline.ipynb | Data processing and analysis |
| customer_feedback_mcp.py | MCP integration |
| requirements.txt | Python dependencies |
| Customer Feedback Pipeline.pbix | Power BI dashboard |
| Customer Feedback Dashboard.png | Dashboard preview |
| MODEL_EVALUATION.md | Model evaluation details |
| PROJECT_ARCHITECTURE.md | Project architecture |
| GENAI_ASSISTANT_EXAMPLES.md | GenAI assistant documentation |

## Installation

Clone the repository:

```bash
git clone https://github.com/shalini6608/customer-feedback-analytics-genai.git
cd customer-feedback-analytics-genai
```

Install dependencies:

```bash
pip install -r requirements.txt
```
## MCP Integration

The project integrates a read-only MCP server using FastMCP.

The `ask_customer_feedback` tool allows users to:
- Analyze negative customer feedback.
- Identify fit and sizing complaints.
- Generate business improvement recommendations.

MCP integration was tested successfully using MCP Inspector.

See [MCP Testing Documentation](MCP_TESTING.md) for test cases and results.

Configure your PostgreSQL database and Groq API key using environment variables before running the project.

### Live Demo

Try the deployed GenAI Customer Feedback Assistant:

[Open Customer Feedback AI Assistant](https://customer-feedback-analytics-genai-kkf9acnortwlxki2jmlwi9.streamlit.app/)


## Project Status

**Completed**

