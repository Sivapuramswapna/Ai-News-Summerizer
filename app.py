import streamlit as st
from text_summarizer import generate_summary
from utils import fetch_article_text

st.set_page_config(page_title="AI News Summarizer", layout="centered")

st.title("📰 AI News Summarizer")

option = st.radio("Choose input method:", ("Paste Article Text", "Enter URL"))

article_text = ""

if option == "Paste Article Text":
    article_text = st.text_area("Paste your news article below:", height=300)
else:
    url = st.text_input("Enter the news article URL:")
    if url:
        st.info("Fetching article...")
        article_text = fetch_article_text(url)
        st.text_area("Fetched Article Text:", article_text, height=300)

if st.button("Generate Summary"):
    if article_text.strip():
        with st.spinner("Generating summary..."):
            summary = generate_summary(article_text)
        st.subheader("📝 Summary:")
        st.success(summary)
    else:
        st.warning("Please provide the article text or a valid URL.")


