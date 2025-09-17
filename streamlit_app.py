import asyncio
import streamlit as st
from autogen_backend import run_litrev

st.set_page_config(page_title="📚 Literature Review Assistant", page_icon="📚")
st.title("📚 AI Literature Review Assistant")

query = st.text_input("🔍 Enter a research topic")
n_papers = st.slider("Number of papers", 1, 10, 5)

if st.button("Run Review") and query:

    async def _runner():
        chat_placeholder = st.container()
        papers_found = []

        async for role, content, papers in run_litrev(query, num_papers=n_papers):
            with chat_placeholder:
                with st.chat_message("assistant"):
                    st.markdown(f"**{role}**: {content}")

            if papers:  # Save parsed papers
                papers_found.extend(papers)

        # Display results nicely at the end
        if papers_found:
            st.subheader("📑 Retrieved Papers")
            for idx, paper in enumerate(papers_found, 1):
                title = paper.get("title", "Untitled")
                authors = paper.get("authors", [])
                published = paper.get("published", "Unknown date")
                summary = paper.get("summary", "No summary available")
                pdf_url = paper.get("pdf_url", None)

                with st.expander(f"📄 {idx}. {title}", expanded=False):
                    st.markdown(f"**👥 Authors:** {', '.join(authors) if isinstance(authors, list) else authors}")
                    st.markdown(f"**📅 Published:** {published}")
                    st.markdown(f"**📝 Summary:** {summary}")
                    if pdf_url:
                        st.markdown(f"[📥 Download PDF]({pdf_url})")

    with st.spinner("Fetching papers..."):
        try:
            asyncio.run(_runner())
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            loop.run_until_complete(_runner())
