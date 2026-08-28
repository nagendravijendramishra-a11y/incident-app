# HSE Incident Key Learning Generator

A Streamlit web application that uses Google Gemini AI to analyze industrial safety incidents and instantly generate structured Key Learnings formatted for WhatsApp one-click sharing.

## Features
- **Categorization & Location:** Select Incident Type (Near Miss, HIPO, MTC, etc.) and plant area.
- **Root Cause & Learning:** Generates *What Happened*, *Root Causes*, and *Actionable Preventive Learnings*.
- **One-Click WhatsApp Broadcast:** Pre-fills WhatsApp with formatted bold text, emojis, and bullet points.
- **Mobile Friendly:** Can be added to Mobile Home Screen as a Web App.

## Quick Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run locally:
```bash
streamlit run app.py
```

3. Deploy to Streamlit Cloud:
- Push these files to GitHub.
- Link repo on [share.streamlit.io](https://share.streamlit.io).
- Add `GEMINI_API_KEY = "your_key"` to Streamlit App Secrets.
