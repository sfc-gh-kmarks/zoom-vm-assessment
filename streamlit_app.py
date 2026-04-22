import streamlit as st

st.set_page_config(
    page_title="Zoom VM process assessment",
    page_icon=":material/voicemail:",
    layout="centered",
)

if "answers" not in st.session_state:
    st.session_state.answers = {}
if "submitted" not in st.session_state:
    st.session_state.submitted = False

pages = [
    st.Page("app_pages/home.py", title="Overview", icon=":material/home:"),
    st.Page("app_pages/assessment.py", title="Assessment", icon=":material/quiz:"),
    st.Page("app_pages/results.py", title="Results", icon=":material/analytics:"),
]

page = st.navigation(pages, position="top")
page.run()
