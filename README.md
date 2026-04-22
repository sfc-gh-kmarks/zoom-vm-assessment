# Zoom VM process assessment

A Streamlit app for assessing Escalation Manager team knowledge of the Zoom Voicemail management process.

## Structure

```
streamlit_app.py          # Entry point + navigation
app_pages/
    home.py               # Overview, scoring rubric, instructions
    assessment.py         # 14-question assessment (4 sections)
    results.py            # Score + per-section gap analysis
.streamlit/
    config.toml           # Snowflake-themed styling
requirements.txt
```

## Running locally

```bash
pip install -r requirements.txt
python3 -m streamlit run streamlit_app.py
```

## Assessment sections

| Section | Questions | Topics |
|---------|-----------|--------|
| Process & SLA | 4 | SLA, alert routing, workflow sequence, call routing |
| Caller identity verification | 3 | Required fields, SFDC lookup, verification criteria |
| Documentation & follow-up | 3 | Slack threading, email reply-all, shift readiness |
| Scenario-based judgment | 4 | Applied scenarios testing end-to-end process knowledge |

## Scoring

| Score | Result |
|-------|--------|
| 93–100% | Ready — cleared for independent VM handling |
| 79–93% | Proficient — ready with light coaching |
| 64–79% | Developing — shadow 2–3 live callbacks |
| < 64% | Needs coaching — review doc and retake |
