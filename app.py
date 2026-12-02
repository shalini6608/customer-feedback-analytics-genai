
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# BACKEND CONNECTION
# --------------------------------------------------

try:
    from customer_feedback_mcp import feedback_app
except ImportError as e:
    feedback_app = None
    backend_error = str(e)
else:
    backend_error = None


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FeedbackAI | Customer Feedback Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SENTIMENT SNAPSHOT
# --------------------------------------------------

# Previously reported prediction snapshot.
# These are snapshot values, not live database counts.

POSITIVE = 17837
NEGATIVE = 3557
NEUTRAL = 1246

TOTAL_REVIEWS = POSITIVE + NEGATIVE + NEUTRAL

sentiment_data = pd.DataFrame({
    "Sentiment": ["Positive", "Negative", "Neutral"],
    "Reviews": [POSITIVE, NEGATIVE, NEUTRAL]
})

sentiment_data["Percentage"] = (
    sentiment_data["Reviews"] / TOTAL_REVIEWS * 100
)


SENTIMENT_COLORS = {
    "Positive": "#168C91",
    "Negative": "#D9534F",
    "Neutral": "#8795A8"
}


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F3F6FA;
}

.stApp, .stMarkdown, p, li {
    font-family: 'Segoe UI', sans-serif;
    color: #253247;
}

h1, h2, h3, h4 {
    color: #10213B !important;
    font-weight: 700;
}

section[data-testid="stSidebar"] {
    background-color: #10213B;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #34465F;
}

.kpi-card {
    background: #FFFFFF;
    padding: 22px 15px;
    border-radius: 12px;
    border: 1px solid #E1E7EF;
    box-shadow: 0 3px 12px rgba(16,33,59,0.04);
    text-align: center;
    min-height: 112px;
}

.kpi-label {
    color: #66758A;
    font-size: 13px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.kpi-value {
    font-size: 29px;
    font-weight: 750;
    margin-top: 8px;
}

.feature-card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #E1E7EF;
    min-height: 160px;
}

.feature-card h4 {
    color: #10213B !important;
}

.feature-card p {
    color: #526176 !important;
    font-size: 14px;
}

.hero-text {
    color: #526176 !important;
    font-size: 17px;
    line-height: 1.8;
}

.vision-quote {
    border-left: 4px solid #168C91;
    background: white;
    padding: 20px;
    border-radius: 8px;
    font-style: italic;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

PAGES = ["Home", "Analytics", "InsightAI", "About"]

if "page" not in st.session_state:
    st.session_state.page = "Home"


def go_to(page_name):
    st.session_state.page = page_name


with st.sidebar:

    st.title("📊 FeedbackAI")

    st.markdown("---")

    st.radio(
        "Navigation",
        PAGES,
        key="page"
    )

    st.markdown("---")

    st.caption(
        "Turning Customer Feedback into Business Intelligence."
    )

    if feedback_app is None:
    st.error("InsightAI backend is unavailable.")
    else:
    st.markdown(
        "<p style='color:#16A34A; font-weight:600;'>✓ InsightAI backend connected.</p>",
        unsafe_allow_html=True
    )


page = st.session_state.page


# --------------------------------------------------
# HELPER: FORMAT RETRIEVED EVIDENCE
# --------------------------------------------------

def format_evidence(reviews):

    if not reviews:
        return "No retrieved review evidence was returned."

    formatted = []

    for i, review in enumerate(reviews, start=1):

        if hasattr(review, "page_content"):

            content = review.page_content
            metadata = getattr(review, "metadata", {})

        elif isinstance(review, dict):

            content = (
                review.get("page_content")
                or review.get("Review Text")
                or review.get("review_text")
                or review.get("text")
                or str(review)
            )

            metadata = review.get("metadata", {})

        else:

            content = str(review)
            metadata = {}

        if not isinstance(metadata, dict):
            metadata = {}

        source = metadata.get("source", "")

        item = f"**Review {i}**\n\n{content}"

        if source:
            item += f"\n\nSource: {source}"

        formatted.append(item)

    return "\n\n---\n\n".join(formatted)


# --------------------------------------------------
# PAGE 1: HOME
# --------------------------------------------------

if page == "Home":

    st.title("FeedbackAI")

    st.subheader(
        "Turn Customer Feedback into Actionable Business Intelligence"
    )

    st.markdown("""
    <p class="hero-text">
    Transform customer reviews into meaningful business insights
    through AI-powered sentiment analysis, intelligent analytics,
    and conversational intelligence.

    Understand customer expectations, identify recurring issues,
    discover product improvement opportunities, and make
    data-driven business decisions through one platform.
    </p>
    """, unsafe_allow_html=True)

    st.markdown("")

    col1, col2, col3 = st.columns([1, 1, 3])

    with col1:
        st.button(
            "Explore Analytics",
            type="primary",
            on_click=go_to,
            args=("Analytics",)
        )

    with col2:
        st.button(
            "Ask InsightAI",
            on_click=go_to,
            args=("InsightAI",)
        )

    st.markdown("---")

    st.subheader("Platform Highlights")

    highlights = [
        (
            "AI-Powered Sentiment Analysis",
            "Classify customer reviews into positive, negative, and neutral sentiments."
        ),
        (
            "Intelligent Feedback Analytics",
            "Discover customer preferences and recurring product concerns."
        ),
        (
            "Generative AI Insights",
            "Generate context-aware answers using retrieved customer reviews."
        ),
        (
            "Evidence-Based Decisions",
            "Turn customer opinions into actionable business recommendations."
        )
    ]

    columns = st.columns(4)

    for col, (title, description) in zip(columns, highlights):

        with col:

            st.markdown(
                f"""
                <div class="feature-card">
                    <h4>{title}</h4>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# --------------------------------------------------
# PAGE 2: ANALYTICS
# --------------------------------------------------

elif page == "Analytics":

    st.title("Customer Feedback Analytics")

    st.markdown(
        "**Understand the Voice of Your Customers**"
    )

    st.caption(
        "Sentiment prediction snapshot | 22,639 classified reviews"
    )

    st.markdown("")

    # KPI CARDS

    kpis = [
        ("Total Reviews", TOTAL_REVIEWS, "#10213B"),
        ("Positive", POSITIVE, "#168C91"),
        ("Negative", NEGATIVE, "#D9534F"),
        ("Neutral", NEUTRAL, "#8795A8")
    ]

    columns = st.columns(4)

    for col, (label, value, color) in zip(columns, kpis):

        with col:

            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value" style="color:{color}">
                        {value:,}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("---")

    # CHARTS

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.subheader("Sentiment Distribution")

        fig_pie = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Reviews",
            hole=0.55,
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS
        )

        fig_pie.update_traces(
            textinfo="percent+label",
            textposition="inside"
        )

        fig_pie.update_layout(
            showlegend=True,
            paper_bgcolor="white",
            plot_bgcolor="white",
            margin=dict(t=25, b=20, l=10, r=10)
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    with chart_col2:

        st.subheader("Sentiment Review Counts")

        fig_bar = px.bar(
            sentiment_data,
            x="Sentiment",
            y="Reviews",
            color="Sentiment",
            color_discrete_map=SENTIMENT_COLORS,
            text="Reviews"
        )

        fig_bar.update_traces(
            texttemplate="%{text:,}",
            textposition="outside"
        )

        fig_bar.update_layout(
            showlegend=False,
            yaxis_title="Number of Reviews",
            xaxis_title="Sentiment",
            paper_bgcolor="white",
            plot_bgcolor="white",
            margin=dict(t=25, b=20, l=10, r=10)
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

    # SENTIMENT TABLE

    st.markdown("---")

    st.subheader("Sentiment Classification Summary")

    display_df = sentiment_data.copy()

    display_df["Reviews"] = display_df["Reviews"].map(
        lambda x: f"{x:,}"
    )

    display_df["Percentage"] = display_df["Percentage"].map(
        lambda x: f"{x:.2f}%"
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    # BUSINESS INSIGHT

    positive_pct = POSITIVE / TOTAL_REVIEWS * 100
    negative_pct = NEGATIVE / TOTAL_REVIEWS * 100
    neutral_pct = NEUTRAL / TOTAL_REVIEWS * 100

    st.markdown("---")

    st.subheader("Analytical Insights")

    st.info(
        f"""
        **Sentiment Overview**

        - Positive feedback: {positive_pct:.2f}%
        - Negative feedback: {negative_pct:.2f}%
        - Neutral feedback: {neutral_pct:.2f}%

        Positive sentiment represents the largest category in this
        saved prediction snapshot. Negative feedback should be
        investigated further to identify recurring customer concerns.
        """
    )

    st.caption(
        "Data note: These are previously reported saved prediction "
        "snapshot values, not live database metrics. "
        "Verify against the source prediction file before publishing "
        "them as final business statistics."
    )


# --------------------------------------------------
# PAGE 3: INSIGHTAI
# --------------------------------------------------

elif page == "InsightAI":

    st.title("Meet InsightAI")

    st.markdown(
        "### Your Intelligent Customer Insights Assistant"
    )

    st.write(
        "Ask questions about customer preferences, complaints, "
        "product quality, sizing, and customer experiences."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    suggestions = [
        "What do customers like most about the products?",
        "What are the most common customer complaints?",
        "What sizing issues do customers experience?",
        "What do customers say about fabric quality?",
        "What business recommendations can you suggest?"
    ]

    st.subheader("Explore Customer Insights")

    suggestion_cols = st.columns(2)

    for i, query in enumerate(suggestions):

        if suggestion_cols[i % 2].button(
            query,
            key=f"suggestion_{i}",
            use_container_width=True
        ):
            st.session_state.temp_query = query

    # DISPLAY CHAT HISTORY

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    query_input = st.chat_input(
        "Ask InsightAI about customer feedback..."
    )

    final_query = query_input

    if not final_query and "temp_query" in st.session_state:
        final_query = st.session_state.pop("temp_query")

    # PROCESS QUESTION

    if final_query:

        st.session_state.messages.append({
            "role": "user",
            "content": final_query
        })

        with st.chat_message("user"):
            st.markdown(final_query)

        with st.chat_message("assistant"):

            if feedback_app is None:

                st.error(
                    "InsightAI backend is unavailable. "
                    "Check customer_feedback_mcp.py and its dependencies."
                )

            else:

                with st.spinner(
                    "Analyzing customer reviews..."
                ):

                    try:

                        response = feedback_app.invoke({
                            "question": final_query,
                            "retrieved_reviews": [],
                            "answer": ""
                        })

                        answer = response.get(
                            "answer",
                            "No insight was generated."
                        )

                        retrieved_reviews = response.get(
                            "retrieved_reviews",
                            []
                        )

                        evidence = format_evidence(
                            retrieved_reviews
                        )

                        st.markdown(answer)

                        with st.expander(
                            "View Retrieved Customer Evidence",
                            expanded=True
                        ):

                            st.markdown(evidence)

                        full_response = (
                            f"{answer}\n\n"
                            f"---\n"
                            f"**Retrieved Customer Evidence**\n\n"
                            f"{evidence}"
                        )

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": full_response
                        })

                    except Exception as e:

                        st.error(
                            f"Error processing your question: {e}"
                        )

    if st.session_state.messages:

        if st.button("Clear Conversation"):

            st.session_state.messages = []

            st.rerun()


# --------------------------------------------------
# PAGE 4: ABOUT
# --------------------------------------------------

elif page == "About":

    st.title("About FeedbackAI")

    st.subheader(
        "Making Customer Feedback More Valuable"
    )

    st.write("""
    FeedbackAI is an AI-powered customer feedback analytics
    platform designed to transform unstructured customer reviews
    into meaningful business insights.

    By combining data analytics, machine learning, and
    Generative AI, the platform helps users understand customer
    sentiment, explore feedback patterns, and retrieve relevant
    customer experiences through an intelligent assistant.
    """)

    st.markdown("---")

    st.subheader("Technology Stack")

    technologies = [
        "Python & Streamlit",
        "Pandas & NumPy",
        "PostgreSQL",
        "RoBERTa Sentiment Analysis",
        "FAISS Vector Database",
        "Sentence Transformers",
        "LangChain & LangGraph",
        "Groq LLM",
        "Model Context Protocol (MCP)"
    ]

    columns = st.columns(3)

    for i, technology in enumerate(technologies):

        columns[i % 3].info(technology)

    st.markdown("---")

    st.subheader("Our Vision")

    st.markdown("""
    <div class="vision-quote">
        To bridge the gap between customer opinions and business
        decisions through accessible, intelligent analytics.
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

footer_col1, footer_col2 = st.columns([3, 1])

with footer_col1:

    st.markdown(
        "**FeedbackAI** — Turning Customer Feedback into Business Intelligence."
    )

    st.caption(
        "© 2026 FeedbackAI. Powered by Data Analytics, "
        "Machine Learning, and Generative AI."
    )

with footer_col2:

    st.markdown(
        "*Transform. Discover. Drive.*"
    )
