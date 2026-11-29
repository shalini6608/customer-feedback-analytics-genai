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

---

### Example 2: Fabric-Quality Complaints

**Question:**

What are the common fabric-quality issues reported by customers?

**Retrieval Results:**

The assistant retrieved 5 relevant customer reviews using FAISS.

**GenAI Assistant Response:**

The assistant identified three common fabric-quality complaints:

1. **Cheap or low-quality feel:** Customers felt that some fabrics did not meet their quality expectations.
2. **Thin and easily stretched fabric:** Some materials were too thin and lost their original shape.
3. **Wrinkly fabric and poor drape:** Customers reported that certain fabrics wrinkled easily and did not fall properly.

No positive fabric-quality feedback was identified in these five retrieved reviews.

**Business Insights:**
- Customers are dissatisfied with perceived fabric quality.
- Thin materials may affect garment durability and shape retention.
- Poor fabric finishing can affect the appearance of clothing.

**Business Recommendation:**

Improve material selection, strengthen fabric quality-control checks, and evaluate finishing processes to reduce fabric-related complaints.

**Evidence Limitation:**

These findings are based on five retrieved reviews, not the entire dataset.

---

### Example 3: Negative Customer Feedback Summary

**Question:**

Summarise negative customer feedback.

**Retrieval Results:**

The assistant retrieved 5 relevant customer reviews using FAISS and applied negative sentiment filtering.

**GenAI Assistant Response:**

The assistant identified three main feedback themes:

1. **Customer service and delivery problems:** Customers reported parcel delivery issues, unresolved complaints, additional postage costs, and lost discounts.
2. **Product design and fit issues:** Some customers found clothing unflattering, boxy, and poorly proportioned.
3. **Fabric quality and comfort:** A customer reported thin fabric and itching.

One retrieved review contained no specific complaint, so it was excluded from the identified issues.

**Business Insights:**
- Delivery and customer-service problems can reduce customer trust.
- Poor product proportions and design can affect customer satisfaction.
- Fabric quality and comfort are important to the customer experience.

**Business Recommendation:**

Improve delivery coordination and complaint resolution. Review product designs and strengthen fabric quality-control checks.

**Technical Observation:**

Some retrieved reviews had positive wording despite being classified as negative by the sentiment model. This demonstrates that sentiment classification is not always accurate.

**Evidence Limitation:**

The findings are based on five retrieved reviews, not the entire dataset.

---

## Retrieval Improvement: Sentiment-Aware Filtering

### Problem Identified
Initially, the FAISS retrieval system returned semantically similar reviews regardless of their sentiment. This caused positive reviews to appear in negative-feedback summaries.

### Improvement Implemented
Added sentiment-based filtering to the LangGraph retrieval node.

- Retrieves the top 20 semantically similar reviews.
- Detects negative-feedback queries.
- Filters reviews using the `AI Sentiment 3Class` field.
- Returns up to 5 matching reviews.
- Keeps mixed sentiment results for general questions.

### Validation Results

| Test | Retrieved Reviews | Result |
|---|---|---|
| Negative feedback query | 5 reviews labelled NEGATIVE | Passed |
| General fit and sizing query | 4 POSITIVE, 1 NEGATIVE | Passed |

### Outcome
The assistant now supports sentiment-aware retrieval, producing more focused responses to negative-feedback questions while preserving mixed sentiment for general questions.

### Limitation
Filtering relies on the sentiment model's predicted labels. Incorrect sentiment predictions can still affect the retrieved results.

## Project Purpose
To convert unstructured customer reviews into useful, conversational business insights.
