import streamlit as st

st.title(":material/voicemail: Zoom voicemail process assessment")
st.caption("Escalation Manager team — training & competency check")

st.markdown("""
This assessment evaluates your understanding of the **Zoom Voicemail (VM) management process**
for the Escalation Manager team.

It is designed to surface any knowledge gaps before you handle live voicemails independently.
""")

st.space("small")

with st.expander("What this assessment covers", icon=":material/list:"):
    st.markdown("""
    **Section 1 — Process & SLA** (4 questions)  
    Core workflow steps, SLA requirements, and shift responsibilities.

    **Section 2 — Caller identity verification** (3 questions)  
    How to verify a caller, what information to gather, and what tools to use.

    **Section 3 — Documentation & follow-up** (3 questions)  
    Where and how to document callback outcomes for full visibility.

    **Section 4 — Scenario-based judgment** (4 questions)  
    Real-world situations that test your ability to apply the process correctly.
    """)

with st.expander("How scoring works", icon=":material/bar_chart:"):
    st.markdown("""
    | Score | Result |
    |-------|--------|
    | 93–100% (13–14 correct) | :green-badge[Ready] — Cleared for independent VM handling |
    | 79–93% (11–12 correct) | :orange-badge[Proficient] — Ready with light coaching |
    | 64–79% (9–10 correct) | :orange-badge[Developing] — Shadow 2–3 live callbacks before solo |
    | < 64% (< 9 correct) | :red-badge[Needs coaching] — Review the process doc and retake |

    Your results page will highlight **which sections you missed** so you know exactly where to focus.
    """)

st.space("small")
st.info("Navigate to **Assessment** in the top bar when you are ready to begin. "
        "Complete all 14 questions before submitting.", icon=":material/arrow_forward:")
