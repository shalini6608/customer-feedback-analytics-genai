import streamlit as st
import pandas as pd
import plotly.express as px

# Attempt to import the existing backend
try:
    from customer_feedback_mcp import feedback_app
except ImportError:
    feedback_app = None

# --- Page Configuration ---
st.set_page_config(
    page_title="FeedbackAI | Customer Feedback Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom CSS ---
st.markdown(
    """
    <style>
    /* ---------- Base ---------- */
    .stApp { background-color: #F8F9FA; }
    .stApp, .stMarkdown, .stMarkdown p, .stMarkdown li {
        color: #2D3748;
        font-family: 'Inter', 'Segoe UI', sans-serif;
    }
    h1, h2, h3, h4 {
        color: #0A192F !important;
        font-weight: 700;
        font-family: 'Inter', 'Segoe UI', sans-serif;
    }

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] { background-color: #0A192F; }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div[role="radiogroup"] label p {
        color: #E6F1FF !important;
    }
    section[data-testid="stSidebar"] hr { border-color: #233554; }
    /* Info box in sidebar has a light background: keep dark text */
    section[data-testid="stSidebar"] div[data-testid="stAlert"] * {
        color: #0A192F !important;
    }

    /* ---------- Cards ---------- */
    .feature-card {
        background-color: white;
        padding: 24px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border: 1px solid #E9ECEF;
        height: 100%;
        transition: transform 0.2s ease;
    }
    .feature-card:hover { transform: translateY(-5px); }
    .feature-card h4 { color: #0A192F !important; }
    .feature-card p  { color: #4A5568 !important; font-size: 0.9rem; }

    .hero-text { font-size: 1.2rem; color: #4A5568 !important; line-height: 1.6; }

    /* ---------- KPI cards ---------- */
    .kpi-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        border-bottom: 4px solid #0A192F;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .kpi-value { font-size: 2rem; font-weight: bold; color: #0A192F; }
    .kpi-label {
        color: #718096;
        text-transform: uppercase;
        font-size: 0.8rem;
        letter-spacing: 1px;
    }

    /* ---------- Vision quote ---------- */
    .vision-quote {
        border-left: 4px solid #0A192F;
        background: #F1F5F9;
        color: #1A202C;
        padding: 16px 20px;
        border-radius: 0 8px 8px 0;
        font-style: italic;
        font-size: 1.05rem;
    }

    /* ---------- Buttons ---------- */
    button[kind="primary"] p { color: #FFFFFF !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Navigation state ---
PAGES = ["Home", "Analytics", "InsightAI", "About"]
if "page" not in st.session_state:
    st.session_state.page = "Home"


def go_to(page_name: str):
    """Callback used by the Home page buttons (safe to change widget state here)."""
    st.session_state.page = page_name


with st.sidebar:
    st.image(
        "https://img.icons8.com/external-line-gradient-kash08/64/external-Feedback-customer-feedback-line-gradient-kash08-2.png",
        width=60,
    )
    st.title("FeedbackAI")
    st.markdown("---")
    st.radio("Navigation", PAGES, key="page")
    st.markdown("---")
    st.info("InsightAI is active and ready to analyze your customer voice data.")

page = st.session_state.page


# --- Helper Functions ---
def get_mock_data():
    """Sample data used when the database connection is unavailable."""
    return pd.DataFrame(
        {
            "Sentiment": ["Positive", "Negative", "Neutral", "Positive", "Positive", "Negative"],
            "Rating": [5, 1, 3, 4, 5, 2],
            "Category": ["Quality", "Shipping", "Service", "Quality", "Value", "Shipping"],
        }
    )


SENTIMENT_COLORS = {"Positive": "#64FFDA", "Negative": "#0A192F", "Neutral": "#8892B0"}

# --- Page: Home ---
if page == "Home":
    st.title("FeedbackAI")
    st.subheader("Turn Customer Feedback into Actionable Business Intelligence")

    col1, _ = st.columns([2, 1])
    with col1:
        st.markdown(
            """
            <p class="hero-text">
            Transform thousands of customer reviews into meaningful insights with AI-powered
            sentiment analysis, intelligent analytics, and conversational intelligence.
            <br><br>
            Understand customer expectations, identify recurring issues, uncover product
            improvement opportunities, and make data-driven business decisions — all in one platform.
            </p>
            """,
            unsafe_allow_html=True,
        )

        btn_col1, btn_col2, _ = st.columns([1, 1, 2])
        btn_col1.button("Explore Analytics", type="primary", on_click=go_to, args=("Analytics",))
        btn_col2.button("Ask InsightAI", on_click=go_to, args=("InsightAI",))

    st.markdown("---")
    st.markdown("### Platform Highlights")

    highlights = [
        ("AI-Powered Sentiment Analysis", "Automatically classify customer reviews into positive, negative, and neutral sentiments."),
        ("Intelligent Feedback Analytics", "Discover patterns, customer preferences, and recurring product concerns."),
        ("Generative AI Insights", "Generate context-aware responses using relevant customer review evidence."),
        ("Evidence-Based Decision Support", "Help identify opportunities for improving products and customer experiences."),
    ]
    for col, (title, desc) in zip(st.columns(4), highlights):
        with col:
            st.markdown(
                f"""
                <div class="feature-card">
                    <h4>{title}</h4>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --- Page: Analytics ---
elif page == "Analytics":
    st.title("Customer Feedback Analytics")
    st.markdown("**Understand the Voice of Your Customers**")

    # In a real app these values would come from your database query
    kpis = [
        ("Total Reviews", "1,284", "#0A192F"),
        ("Positive", "842", "#2F855A"),
        ("Negative", "312", "#E53E3E"),
        ("Neutral", "130", "#718096"),
    ]
    for col, (label, value, color) in zip(st.columns(4), kpis):
        with col:
            st.markdown(
                f'<div class="kpi-card"><div class="kpi-label">{label}</div>'
                f'<div class="kpi-value" style="color:{color};">{value}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown("---")
    df = get_mock_data()

    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.subheader("Sentiment Distribution")
        fig_pie = px.pie(df, names="Sentiment", hole=0.4, color="Sentiment",
                         color_discrete_map=SENTIMENT_COLORS)
        st.plotly_chart(fig_pie, use_container_width=True)

    with chart_col2:
        st.subheader("Feedback Categories")
        fig_bar = px.bar(df, x="Category", color="Sentiment", barmode="group",
                         color_discrete_map=SENTIMENT_COLORS)
        st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("Analytical Insights")
    st.info("💡 **Trend Detected:** Negative feedback related to 'Shipping' has decreased by 12% following the new logistics integration.")

# --- Page: InsightAI ---
elif page == "InsightAI":
    st.title("Meet InsightAI")
    st.markdown("### Your Intelligent Customer Insights Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Suggested questions
    st.markdown("#### Explore Customer Insights")
    suggestions = [
        "What do customers like most about the products?",
        "What are the most common customer complaints?",
        "What sizing issues do customers experience?",
        "Summarize the major positive and negative feedback.",
    ]
    suggest_cols = st.columns(len(suggestions))
    for i, query in enumerate(suggestions):
        if suggest_cols[i].button(query, key=f"sug_{i}"):
            st.session_state.temp_query = query

    # Chat history (st.chat_message renders Markdown natively)
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Input: typed question or clicked suggestion
    query_input = st.chat_input("Ask InsightAI about customer voice data...")
    final_query = query_input or st.session_state.pop("temp_query", None)

    if final_query:
        st.session_state.messages.append({"role": "user", "content": final_query})
        with st.chat_message("user"):
            st.markdown(final_query)

        with st.chat_message("assistant"):
            with st.spinner("Generating AI-Generated Insight..."):
                try:
                    if feedback_app:
                        response = feedback_app.invoke({"question": final_query})
                        answer = response.get("answer", "No insight generated.")
                        evidence = str(response.get("context", ""))
                    else:
                        answer = (
                            "This is a demonstration response. In production, InsightAI connects "
                            "to the LangGraph RAG pipeline to analyze live customer reviews."
                        )
                        evidence = "N/A"

                    full_response = f"{answer}\n\n---\n**Retrieved Evidence:**\n\n{evidence[:300]}..."
                    st.markdown(full_response)
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                except Exception as e:
                    st.error(f"Error processing insights: {e}")

    if st.session_state.messages and st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

# --- Page: About ---
elif page == "About":
    st.title("About FeedbackAI")
    st.markdown("### Making Customer Feedback More Valuable")

    st.write(
        """
        FeedbackAI is an AI-powered customer feedback analytics platform designed to transform
        unstructured customer reviews into meaningful, actionable insights.

        By combining data analytics, machine learning, and Generative AI, the platform helps
        users understand customer sentiment, explore feedback patterns, and retrieve relevant
        customer experiences through an intelligent conversational assistant.
        """
    )

    st.subheader("Technology Stack")
    tech = [
        "Python & Streamlit", "PostgreSQL", "RoBERTa (Sentiment)",
        "FAISS (Vector DB)", "LangChain & LangGraph", "Groq LLM (Llama 3)",
    ]
    stack_cols = st.columns(3)
    for i, t in enumerate(tech):
        stack_cols[i % 3].info(t)

    st.markdown("---")
    st.markdown("#### Our Vision")
    st.markdown(
        """
        <div class="vision-quote">
            To bridge the gap between customer opinions and business decisions
            through accessible, intelligent analytics.
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- Footer ---
st.markdown("---")
f_col1, f_col2 = st.columns([3, 1])
with f_col1:
    st.markdown("**FeedbackAI** — Turning Customer Feedback into Business Intelligence.")
    st.caption("© 2026 FeedbackAI. Powered by Data Analytics, Machine Learning, and Generative AI.")
with f_col2:
    st.markdown("*Transform. Discover. Drive.*")
