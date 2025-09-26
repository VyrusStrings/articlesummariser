import streamlit as st
from extractor import extract_article_text
from summarizer import summarize_text

st.set_page_config(page_title="AI Article Summarizer", layout="centered")

st.title("📰 AI Article Summarizer")
st.markdown("Paste an article URL and get a short summary powered by AI.")

url = st.text_input("Enter article URL:", placeholder="https://...")

summary_length = st.slider("Select summary length", min_value=30, max_value=300, value=130, step=10)

if st.button("Summarize Article"):
    if not url.strip():
        st.warning("Please enter a valid URL.")
    else:
        try:
            with st.spinner("Extracting article..."):
                text = extract_article_text(url)

            with st.spinner("Generating summary..."):
                summary = summarize_text(text, max_length=summary_length)

            st.subheader("Summary")
            st.success(summary)

        except Exception as e:
            st.error(f"An error occurred: {e}")
