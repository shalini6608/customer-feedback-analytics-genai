# Customer Feedback Analytics Pipeline with GenAI Insight Assistant

## Project Overview
An end-to-end customer feedback analytics solution that combines Data Analytics, Machine Learning, and Generative AI to analyse e-commerce customer reviews, identify sentiment patterns, and generate business insights through a GenAI-powered assistant.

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

## Power BI Dashboard

The interactive dashboard presents:
- Total customer reviews
- Positive, negative, and neutral sentiment distribution
- Customer rating analysis
- Department-level feedback analysis
- Customer review details

![Customer Feedback Dashboard](Customer%20Feedback%20Dashboard.png)

## GenAI Insight Assistant

The assistant uses Retrieval-Augmented Generation (RAG) to retrieve relevant customer reviews and generate responses to feedback-related questions.

Key components:
- FAISS-based semantic retrieval
- LangChain retrieval and generation
- LangGraph workflow
- Groq LLM
- Read-only MCP tool integration

## Project Files

- `Customer Feedback Pipeline.ipynb` – Data processing and analysis
- `customer_feedback_mcp.py` – MCP integration
- `requirements.txt` – Python dependencies
- `Customer Feedback Pipeline.pbix` – Power BI dashboard
- `Customer Feedback Dashboard.png` – Dashboard preview

## Installation

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd customer-feedback-analytics-genai
pip install -r requirements.txt
```

Configure your PostgreSQL database and Groq API key using environment variables before running the project.

## Project Status
**Completed**
