import streamlit as st

def apply_styles():
    st.markdown("""
    <style>
    /* ── Base ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #0F1117;
        color: #E8EAF0;
    }

    /* ── Hide Streamlit chrome ── */
    #MainMenu, footer, header { visibility: hidden; }

    /* ── Hero title ── */
    .ra-hero {
        padding: 3rem 0 0.5rem 0;
    }

    .ra-hero h1 {
        font-size: 3.2rem;
        font-weight: 900;
        letter-spacing: -0.03em;
        line-height: 1.1;
        background: linear-gradient(135deg, #FFFFFF 0%, #2DD4BF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
    }

    .ra-hero p {
        font-size: 1.05rem;
        color: #6B7280;
        margin-top: 0.5rem;
        font-weight: 400;
    }

    /* ── Divider ── */
    hr {
        border: none;
        border-top: 1px solid #1F2937;
        margin: 1.5rem 0;
    }

    /* ── Input label ── */
    .stTextInput label, .stForm label {
        font-size: 0.85rem;
        font-weight: 600;
        color: #9CA3AF;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    /* ── Input field ── */
    .stTextInput input {
        background-color: #161B27 !important;
        border: 1px solid #1F2937 !important;
        border-radius: 10px !important;
        color: #E8EAF0 !important;
        font-size: 1rem !important;
        padding: 0.75rem 1rem !important;
        transition: border-color 0.2s ease;
    }

    .stTextInput input:focus {
        border-color: #2DD4BF !important;
        box-shadow: 0 0 0 3px rgba(45, 212, 191, 0.1) !important;
    }

    /* ── Research button ── */
    .stFormSubmitButton button, .stButton button {
        background: linear-gradient(135deg, #2DD4BF, #0EA5A0) !important;
        color: #0F1117 !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.02em !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 2rem !important;
        cursor: pointer !important;
        transition: opacity 0.2s ease, transform 0.1s ease !important;
    }

    .stFormSubmitButton button:hover, .stButton button:hover {
        opacity: 0.9 !important;
        transform: translateY(-1px) !important;
    }

    /* ── Download button ── */
    .stDownloadButton button {
        background: transparent !important;
        color: #2DD4BF !important;
        font-weight: 600 !important;
        border: 1.5px solid #2DD4BF !important;
        border-radius: 10px !important;
        padding: 0.65rem 2rem !important;
        transition: background 0.2s ease !important;
    }

    .stDownloadButton button:hover {
        background: rgba(45, 212, 191, 0.08) !important;
    }

    /* ── Success banner ── */
    .stAlert[data-baseweb="notification"] {
        background-color: rgba(45, 212, 191, 0.08) !important;
        border: 1px solid rgba(45, 212, 191, 0.3) !important;
        border-radius: 10px !important;
        color: #2DD4BF !important;
    }

    /* ── Report container ── */
    .report-container {
        background-color: #161B27;
        border: 1px solid #1F2937;
        border-radius: 14px;
        padding: 2.5rem 3rem;
        margin-top: 1.5rem;
        line-height: 1.8;
    }

    .report-container h1, .report-container h2, .report-container h3 {
        color: #FFFFFF;
        font-weight: 700;
        letter-spacing: -0.02em;
    }

    .report-container h1 { font-size: 1.8rem; margin-bottom: 0.5rem; }
    .report-container h2 { font-size: 1.3rem; margin-top: 2rem; color: #2DD4BF; }
    .report-container h3 { font-size: 1.1rem; margin-top: 1.5rem; }

    .report-container p {
        color: #D1D5DB;
        font-size: 0.97rem;
    }

    .report-container a {
        color: #2DD4BF;
        text-decoration: none;
    }

    .report-container a:hover {
        text-decoration: underline;
    }

    /* ── Spinner ── */
    .stSpinner > div {
        border-top-color: #2DD4BF !important;
    }

    /* ── Subheader ── */
    .section-label {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #2DD4BF;
        margin-bottom: 0.75rem;
    }
    </style>
    """, unsafe_allow_html=True)