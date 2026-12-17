
import streamlit as st
from search import search_jobs

st.set_page_config(
    page_title="Semantic Job Search",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 Semantic Job Search")
st.write("Find internships using natural language.")

user_input = st.text_area(
    "Describe the internship you're looking for:",
    placeholder="Example: I want a GenAI internship involving Python, LLMs and NLP."
)

if st.button("Search Internships"):
    if user_input.strip():
        with st.spinner("Finding matching internships..."):
            results = search_jobs(user_input)

        st.subheader("Top Matching Internships")

        for job in results:
            st.markdown("---")
            st.subheader(job["title"])
            st.write(f"**Company:** {job['company']}")
            st.write(f"**Skills:** {job['skills']}")
            st.write(f"**Similarity Score:** {job['similarity']:.2%}")
    else:
        st.warning("Please describe the internship you're looking for.")

st.caption("Demo dataset only — these are sample records, not verified job vacancies.")
