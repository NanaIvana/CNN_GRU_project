
import streamlit as st
from app_utils import load_css, sidebar_footer, t

st.set_page_config(
    page_title="DeepVision",
    page_icon=":material/visibility:",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

if "language" not in st.session_state:
    st.session_state.language = "en"

# Register pages but hide Streamlit's automatic navigation menu
pages = {
    "DISCOVER": [
        st.Page("pages/1_Overview.py", title="Home", icon=":material/home:", default=True),
        st.Page("pages/4_About.py", title="About the project", icon=":material/info:"),
    ],
    "PREDICTION LAB": [
        st.Page("pages/2_Skin.py", title="Skin image analysis", icon=":material/biotech:"),
        st.Page("pages/3_Stock.py", title="MCD stock forecast", icon=":material/trending_up:"),
    ],
    "PROJECT GUIDE": [
        st.Page("pages/5_Methodology.py", title="Methodology & responsible use", icon=":material/menu_book:"),
    ],
}

pg = st.navigation(pages, position="hidden")

# --------------------------------------------------
# CUSTOM SIDEBAR
# --------------------------------------------------

with st.sidebar:

    # Brand at the very top
    st.markdown(
        """
        <div class="sidebar-brand">
            <span class="sidebar-brand-mark">◈</span>
            <span>DeepVision</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Discover
    st.markdown('<div class="sidebar-section">DISCOVER</div>', unsafe_allow_html=True)
    st.page_link("pages/1_Overview.py", label="Home", icon=":material/home:")
    st.page_link("pages/4_About.py", label="About the project", icon=":material/info:")

    # Prediction Lab
    st.markdown('<div class="sidebar-section">PREDICTION LAB</div>', unsafe_allow_html=True)
    st.page_link("pages/2_Skin.py", label="Skin image analysis", icon=":material/biotech:")
    st.page_link("pages/3_Stock.py", label="MCD stock forecast", icon=":material/trending_up:")

    # Project Guide
    st.markdown('<div class="sidebar-section">PROJECT GUIDE</div>', unsafe_allow_html=True)
    st.page_link("pages/5_Methodology.py", label="Methodology & responsible use", icon=":material/menu_book:")

    st.markdown("---")

    sidebar_footer()

# Run selected page
pg.run()
