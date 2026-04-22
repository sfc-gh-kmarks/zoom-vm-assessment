import streamlit as st
from app_pages.assessment import QUESTIONS, SECTION_ORDER, SECTION_ICONS

st.title("Results")

if not st.session_state.submitted:
    st.warning("Complete and submit the assessment first.", icon=":material/pending:")
    st.stop()

answers = st.session_state.answers

correct = [q for q in QUESTIONS if answers.get(q["id"]) == q["answer"]]
incorrect = [q for q in QUESTIONS if answers.get(q["id"]) != q["answer"]]
score = len(correct)
total = len(QUESTIONS)
pct = round((score / total) * 100)

if pct >= 93:
    badge = ":green-badge[Ready]"
    summary = "Cleared for independent VM handling."
    level = "ready"
elif pct >= 79:
    badge = ":orange-badge[Proficient]"
    summary = "Ready with light coaching on the gaps below."
    level = "proficient"
elif pct >= 64:
    badge = ":orange-badge[Developing]"
    summary = "Shadow 2–3 live callbacks before handling VMs solo."
    level = "developing"
else:
    badge = ":red-badge[Needs coaching]"
    summary = "Review the Voicemail process doc and retake this assessment."
    level = "needs_coaching"

col1, col2, col3 = st.columns(3)
col1.metric("Score", f"{score} / {total}")
col2.metric("Percentage", f"{pct}%")
col3.metric("Missed", len(incorrect))

st.space("small")
st.markdown(f"**Result:** {badge} — {summary}")

st.space("small")

if score == total:
    st.success("Perfect score — you have a strong command of the VM process.", icon=":material/star:")
else:
    st.subheader(":material/search: Gap analysis")
    st.caption("Review the questions you missed and the correct answers below.")

    section_misses = {}
    for q in incorrect:
        section_misses.setdefault(q["section"], []).append(q)

    for section in SECTION_ORDER:
        missed = section_misses.get(section, [])
        if not missed:
            continue
        icon = SECTION_ICONS.get(section, ":material/quiz:")
        st.markdown(f"**{icon} {section}** — {len(missed)} missed")

        for q in missed:
            with st.expander(q["text"], icon=":material/close:"):
                st.markdown(f":red-badge[Your answer] {answers.get(q['id'], '—')}")
                st.markdown(f":green-badge[Correct answer] {q['answer']}")
                st.info(q["explanation"], icon=":material/lightbulb:")
                st.caption(f"Topic: {q['topic']}")

    st.space("small")

    topic_misses = {}
    for q in incorrect:
        topic_misses.setdefault(q["topic"], 0)
        topic_misses[q["topic"]] += 1

    st.subheader(":material/bar_chart: Missed by topic")
    for topic, count in sorted(topic_misses.items(), key=lambda x: -x[1]):
        bar = "█" * count + "░" * (4 - count)
        st.markdown(f"`{bar}` **{topic}** — {count} missed")

st.space("small")

if level in ("needs_coaching", "developing"):
    st.warning(
        "**Recommended:** Re-read the Zoom VM process doc, then retake this assessment.",
        icon=":material/menu_book:",
    )

if st.button("Reset and retake", icon=":material/refresh:"):
    st.session_state.answers = {}
    st.session_state.submitted = False
    st.rerun()
