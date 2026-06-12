import streamlit as st
from utils.synthesizer import synthesize
from utils.scraper import scrape_urls
from utils.searcher import get_url
from utils.report_generator import report_generation
from utils.style import apply_styles

st.set_page_config(page_title="Research Agent", layout="wide")
apply_styles()

st.markdown("""
<div class="ra-hero">
    <h1>Research Agent</h1>
    <p>Your autonomous online research partner</p>
</div>
""", unsafe_allow_html=True)
st.divider()

st.markdown('<p class="section-label">Enter your research topic</p>', unsafe_allow_html=True)
topic = st.text_input("Enter the topic")

if st.button("Research"):
    with st.spinner("Searching the web..."):
        urls = get_url(topic)
    with st.spinner("Scraping sources..."):
        scraped_data = scrape_urls(urls)
    with st.spinner("Synthesizing report..."):
        try:
            report, citations = synthesize(topic, scraped_data)
        except Exception as e:
            st.error(f"Error during synthesis: {e}")
            st.stop()
    with st.spinner("Generating PDF..."):
        path = report_generation(report, citations)

  
    st.session_state.report = report
    st.session_state.path = path


if "report" in st.session_state:
    st.success("Your report is ready")
    st.markdown(f'<div class="report-container">{st.session_state.report}</div>', unsafe_allow_html=True)
    st.divider()
    with open(st.session_state.path, "rb") as f:
        st.download_button(
            label="Download PDF",
            data=f,
            file_name="report.pdf",
            mime="application/pdf"
        )