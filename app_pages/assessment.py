import streamlit as st

QUESTIONS = [
    {
        "id": "q1",
        "section": "Section 1 — Process & SLA",
        "text": "What is the target SLA for calling back a customer after a voicemail is left?",
        "options": ["15 minutes", "30 minutes", "1 hour", "End of shift"],
        "answer": "30 minutes",
        "explanation": "The VM follow-up SLA is 30 minutes. EMs must manually call the customer back within this window.",
        "topic": "SLA & timing",
    },
    {
        "id": "q2",
        "section": "Section 1 — Process & SLA",
        "text": "Which Slack channel receives the new voicemail alert notification?",
        "options": ["#support-general", "#first-responders", "#support-escalations", "#escalation-managers"],
        "answer": "#support-escalations",
        "explanation": "The Slack alert is sent to #support-escalations, where the EM team monitors for new VMs.",
        "topic": "Alert routing",
    },
    {
        "id": "q3",
        "section": "Section 1 — Process & SLA",
        "text": "What is your FIRST action when a new voicemail alert appears in the Slack channel?",
        "options": [
            "Immediately call back the customer",
            "Acknowledge the alert with an emoji",
            "Create a case in SFDC",
            "Forward the email to your team lead",
        ],
        "answer": "Acknowledge the alert with an emoji",
        "explanation": "Step 1 is to acknowledge the Slack alert with an emoji so the team knows it has been seen. The callback comes next.",
        "topic": "Workflow sequence",
    },
    {
        "id": "q4",
        "section": "Section 1 — Process & SLA",
        "text": "How long does the call routing system try to connect an incoming call to available agents before sending the customer to voicemail?",
        "options": ["30 seconds", "1 minute", "Up to 2 minutes", "5 minutes"],
        "answer": "Up to 2 minutes",
        "explanation": "The call first tries the available person (10 sec limit). If unanswered, the system tries all available agents for up to 2 minutes before sending the customer to voicemail.",
        "topic": "Call routing",
    },
    {
        "id": "q5",
        "section": "Section 2 — Caller identity verification",
        "text": "Which three pieces of information must you gather to verify a caller's identity?",
        "options": [
            "Name, Phone Number, and Company",
            "Name, Email, and Account Name",
            "Email, Ticket Number, and Account ID",
            "Name, Address, and Phone Number",
        ],
        "answer": "Name, Email, and Account Name",
        "explanation": "The process requires gathering the customer's Name, Email, and Account Name to verify their identity via SFDC.",
        "topic": "Identity verification",
    },
    {
        "id": "q6",
        "section": "Section 2 — Caller identity verification",
        "text": "Which tool is used to perform the caller identity lookup?",
        "options": ["JIRA", "Snowsight", "SFDC contact profile", "The Zoom phone directory"],
        "answer": "SFDC contact profile",
        "explanation": "The EM uses the SFDC contact profile to look up the caller and confirm they have a record and are enabled for support.",
        "topic": "Identity verification",
    },
    {
        "id": "q7",
        "section": "Section 2 — Caller identity verification",
        "text": "When verifying a caller in SFDC, what two things must you confirm?",
        "options": [
            "They have an active voicemail subscription",
            "They have a record in SFDC and have been enabled for support",
            "They have an open case already created",
            "They have a premium support contract and a JIRA ticket",
        ],
        "answer": "They have a record in SFDC and have been enabled for support",
        "explanation": "Verification requires confirming the caller has an SFDC record AND has been enabled for support. Both are required.",
        "topic": "Identity verification",
    },
    {
        "id": "q8",
        "section": "Section 3 — Documentation & follow-up",
        "text": "After completing a voicemail callback, where must you confirm the actions taken?",
        "options": [
            "In a Slack DM to your team lead",
            "In the SFDC case notes only",
            "In a Slack thread in #support-escalations AND reply all to the VM email",
            "In a shared Google Doc and via a JIRA comment",
        ],
        "answer": "In a Slack thread in #support-escalations AND reply all to the VM email",
        "explanation": "Step 5 requires posting a Slack thread update in #support-escalations AND replying all to the original VM email — both are needed for full team visibility.",
        "topic": "Documentation",
    },
    {
        "id": "q9",
        "section": "Section 3 — Documentation & follow-up",
        "text": "When a voicemail is left, who receives the email alert?",
        "options": [
            "The EM team directly",
            "The First Responders Group",
            "The customer's assigned CSE",
            "The account team",
        ],
        "answer": "The First Responders Group",
        "explanation": "The VM email alert is sent to the First Responders Group. The Slack notification goes to #support-escalations.",
        "topic": "Alert routing",
    },
    {
        "id": "q10",
        "section": "Section 3 — Documentation & follow-up",
        "text": "What must EMs do at the beginning of every shift before they can handle voicemail callbacks?",
        "options": [
            "Review overnight cases in SFDC",
            "Log in to the Zoom phone",
            "Set Slack status to active",
            "Check the First Responders Group email inbox",
        ],
        "answer": "Log in to the Zoom phone",
        "explanation": "EMs must log in to Zoom at the start of their shift. Without this, they cannot make outbound calls to customers.",
        "topic": "Shift readiness",
    },
    {
        "id": "q11",
        "section": "Section 4 — Scenario-based judgment",
        "text": "A new voicemail notification arrives in #support-escalations at 9:50 AM. What is the latest acceptable callback time?",
        "options": ["10:10 AM", "10:20 AM", "10:30 AM", "10:50 AM"],
        "answer": "10:20 AM",
        "explanation": "The 30-minute SLA starts from the time the voicemail is left. 9:50 AM + 30 minutes = 10:20 AM.",
        "topic": "SLA & timing",
    },
    {
        "id": "q12",
        "section": "Section 4 — Scenario-based judgment",
        "text": "You call back a customer from a voicemail. They give you their name and email, but there is no SFDC contact record found. What is the correct next step?",
        "options": [
            "Create the case immediately and proceed without verification",
            "Follow the 'Verify Caller' guide for manual verification steps",
            "Decline to help and ask them to email the support team",
            "Escalate to your manager and close the case",
        ],
        "answer": "Follow the 'Verify Caller' guide for manual verification steps",
        "explanation": "When standard SFDC lookup fails, the process directs you to the 'Verify Caller' guide for manual identity verification before proceeding.",
        "topic": "Identity verification",
    },
    {
        "id": "q13",
        "section": "Section 4 — Scenario-based judgment",
        "text": "You are an hour into your shift and just received a voicemail notification. You then realize you never logged into Zoom. What should you do?",
        "options": [
            "Ask a colleague to take the callback since you are not ready",
            "Skip Zoom login — you can use the web interface instead",
            "Log into Zoom immediately, then proceed with the full VM workflow",
            "Create the SFDC case first, then log into Zoom before calling",
        ],
        "answer": "Log into Zoom immediately, then proceed with the full VM workflow",
        "explanation": "Zoom login is required to make outbound calls. You must log in immediately and then follow the full VM workflow: acknowledge in Slack, call back within the SLA, verify, create case, and document.",
        "topic": "Shift readiness",
    },
    {
        "id": "q14",
        "section": "Section 4 — Scenario-based judgment",
        "text": "You complete a voicemail callback, create a case, and resolve the customer's issue. Which of the following correctly describes your required follow-up steps?",
        "options": [
            "Close the SFDC case and send the customer a satisfaction survey",
            "Reply to the VM email only — the SFDC case is sufficient documentation",
            "Post a Slack thread in #support-escalations with the outcome AND reply all to the VM email",
            "DM your team lead with the case number and mark the Slack alert as resolved",
        ],
        "answer": "Post a Slack thread in #support-escalations with the outcome AND reply all to the VM email",
        "explanation": "Both actions are required: a Slack thread in #support-escalations for the team and a reply all to the original VM email for broader visibility. Neither alone is sufficient.",
        "topic": "Documentation",
    },
]

SECTION_ORDER = [
    "Section 1 — Process & SLA",
    "Section 2 — Caller identity verification",
    "Section 3 — Documentation & follow-up",
    "Section 4 — Scenario-based judgment",
]

SECTION_ICONS = {
    "Section 1 — Process & SLA": ":material/timer:",
    "Section 2 — Caller identity verification": ":material/person_search:",
    "Section 3 — Documentation & follow-up": ":material/edit_note:",
    "Section 4 — Scenario-based judgment": ":material/psychology:",
}

st.title("Assessment")

answered = len(st.session_state.answers)
total = len(QUESTIONS)
st.caption(f"{answered} of {total} questions answered")
st.progress(answered / total)

st.space("small")

grouped = {}
for q in QUESTIONS:
    grouped.setdefault(q["section"], []).append(q)

for section in SECTION_ORDER:
    questions = grouped.get(section, [])
    icon = SECTION_ICONS.get(section, ":material/quiz:")
    st.subheader(f"{icon} {section}")

    for q in questions:
        current = st.session_state.answers.get(q["id"])
        options = q["options"]
        default_idx = options.index(current) if current in options else None

        selected = st.radio(
            q["text"],
            options=options,
            index=default_idx,
            key=f"radio_{q['id']}",
        )

        if selected:
            st.session_state.answers[q["id"]] = selected

    st.space("small")

all_answered = len(st.session_state.answers) == total

if not all_answered:
    remaining = total - len(st.session_state.answers)
    st.warning(f"Please answer all questions before submitting. {remaining} remaining.", icon=":material/pending:")

submitted = st.button(
    "Submit assessment",
    type="primary",
    disabled=not all_answered,
    icon=":material/send:",
)

if submitted:
    st.session_state.submitted = True
    st.success("Submitted! Navigate to **Results** to see your score and gap analysis.", icon=":material/check_circle:")
