# import streamlit as st
# from scam_classifier import build_scam_classifier_chain
# from internet_search import internet_search

# st.set_page_config(
#     page_title="ScamGuard AI",
#     page_icon="🚨",
#     layout="centered"
# )

# st.title("🚨 ScamGuard AI")
# st.subheader("Detect scam messages using Generative AI")

# user_input = st.text_area(
#     "Enter message",
#     height=150,
#     placeholder="Example: Your bank account will be suspended. Click this link immediately."
# )

# if st.button("Analyze Message"):

#     if not user_input.strip():
#         st.warning("Please enter a message.")
#     else:
#         with st.spinner("Analyzing message..."):
#             chain = build_scam_classifier_chain()
#             result = chain.invoke({"user_message": user_input})

#         st.success("Analysis complete")

#         # ---------- Model Output ----------
#         st.markdown("### 🧠 Classification")
#         st.write(result.classification)

#         st.markdown("### 🎯 Intent")
#         st.write(result.intent_type)

#         st.markdown("### 📝 Reasoning")
#         st.write(result.reasoning)

#         # ---------- News Section ----------
#         st.markdown("---")
#         st.markdown("### 📰 Latest Scam-Related News")

#         news_count = st.slider(
#             "Number of scam-related news articles",
#             min_value=1,
#             max_value=10,
#             value=3
#         )

#         with st.spinner("Fetching scam-related news..."):
#             news_results = internet_search(
#                 query="latest online scams fraud cybercrime",
#                 max_results=news_count,
#                 topic="news"
#             )

#         if not news_results.get("results"):
#             st.info("No recent scam news found.")
#         else:
#             for idx, article in enumerate(news_results["results"], start=1):
#                 st.markdown(f"**{idx}. {article.get('title', 'No Title')}**")

#                 content = article.get("content", "")
#                 st.text(content[:400] + "..." if len(content) > 400 else content)

#                 st.markdown(f"[Read more]({article.get('url')})")
#                 st.markdown("---")
import streamlit as st
from scam_classifier import build_scam_classifier_chain
from internet_search import internet_search

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="ScamGuard AI",
    page_icon="🚨",
    layout="centered"
)

st.title("🚨 ScamGuard AI")
st.subheader("Detect scam messages using Generative AI")

# ---------------- Session State ----------------
if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

# ---------------- Input ----------------
user_input = st.text_area(
    "Enter message",
    height=150,
    placeholder="Example: Your bank account will be suspended. Click this link immediately."
)

# ---------------- Analyze Button ----------------
if st.button("Analyze Message"):

    if not user_input.strip():
        st.warning("Please enter a message.")
    else:
        with st.spinner("Analyzing message..."):
            chain = build_scam_classifier_chain()
            result = chain.invoke({"user_message": user_input})

        st.session_state.analysis_result = result
        st.session_state.analysis_done = True

        st.success("Analysis complete")

# ---------------- Show Results ----------------
if st.session_state.analysis_done:
    result = st.session_state.analysis_result

    st.markdown("### 🧠 Classification")
    st.write(result.classification)

    st.markdown("### 🎯 Intent")
    st.write(result.intent_type)

    st.markdown("### 📝 Reasoning")
    st.write(result.reasoning)

    # ---------------- News Section ----------------
    st.markdown("---")
    st.markdown("### 📰 Latest Scam-Related News")

    news_count = st.slider(
        "Number of scam-related news articles",
        min_value=1,
        max_value=10,
        value=3
    )

    with st.spinner("Fetching scam-related news..."):
        news_results = internet_search(
            query="latest online scams fraud cybercrime",
            max_results=news_count,
            topic="news"
        )

    if not news_results.get("results"):
        st.info("No recent scam news found.")
    else:
        for idx, article in enumerate(news_results["results"], start=1):
            st.markdown(f"**{idx}. {article.get('title', 'No Title')}**")

            content = article.get("content", "")
            st.text(content[:400] + "..." if len(content) > 400 else content)

            st.markdown(f"[Read more]({article.get('url')})")
            st.markdown("---")
