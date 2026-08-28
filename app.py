import streamlit as st
import urllib.parse
import os
from google import genai

# Page Configuration
st.set_page_config(
    page_title="HSE Incident Key Learning Generator",
    page_icon="🦺",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for polished industrial look
st.markdown("""
<style>
    .main-title {
        font-size: 26px;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: 4px;
    }
    .sub-title {
        font-size: 14px;
        color: #4B5563;
        margin-bottom: 20px;
    }
    .stButton>button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🦺 HSE Incident Key Learning Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Instantly convert raw incident notes into structured safety alerts & broadcast via WhatsApp.</div>', unsafe_allow_html=True)

# API Key handling (Check Streamlit secrets, environment variables, or sidebar)
api_key = ""
if hasattr(st, "secrets") and "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]
elif os.getenv("GEMINI_API_KEY"):
    api_key = os.getenv("GEMINI_API_KEY")

with st.sidebar:
    st.header("⚙️ Configuration")
    user_api_key = st.text_input(
        "Gemini API Key:",
        value=api_key,
        type="password",
        help="Paste your Google AI Studio API key here if not configured in secrets."
    )
    st.markdown("---")
    st.markdown("""
    **How to use:**
    1. Enter incident description & metadata.
    2. Click **Generate Key Learnings**.
    3. Review / edit the structured message.
    4. Click **Share on WhatsApp** to send to team/groups.
    """)

active_key = user_api_key.strip() if user_api_key.strip() else api_key

# Input Form
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        location = st.text_input("📍 Plant Area / Location:", placeholder="e.g. SMS / Zone 3 / BOP / Blast Furnace")
    with col2:
        incident_type = st.selectbox(
            "⚠️ Incident Category:",
            ["Near Miss", "Unsafe Act / Unsafe Condition", "First Aid Case (FAC)", "Medical Treatment Case (MTC)", "Property Damage / Equipment Incident", "High Potential (HIPO) Event"]
        )

    incident_text = st.text_area(
        "📝 Incident Details / Summary:",
        placeholder="Describe what happened: e.g. During mobile crane lifting at Zone 2, the webbing sling slipped due to improper rigging angle. Load dropped 1.5m. No personnel injury, but structural beam slightly dented.",
        height=130
    )

if st.button("⚡ Generate Safety Key Learnings", type="primary", use_container_width=True):
    if not active_key:
        st.error("⚠️ Gemini API Key missing! Kripya sidebar me API key enter karein ya Streamlit secrets me configure karein.")
    elif not incident_text.strip():
        st.warning("⚠️ Kripya incident details box me incident ka vivaran likhein.")
    else:
        with st.spinner("Analyzing incident, root causes, and drafting HSE Key Learnings..."):
            try:
                client = genai.Client(api_key=active_key)
                
                prompt = f"""
You are a Lead Health, Safety, and Environment (HSE) Specialist.
Analyze the following industrial site incident and create a crisp, highly actionable, and professional HSE Safety Alert / Key Learning communication formatted specifically for WhatsApp (*bold*, emojis, clean line breaks).

Input Data:
- Incident Category: {incident_type}
- Location / Area: {location if location else 'Industrial Plant Area'}
- Incident Description: {incident_text}

Strict Output Template for WhatsApp:
🚨 *HSE SAFETY ALERT | KEY LEARNINGS*
━━━━━━━━━━━━━━━━━━━━━
📍 *Area/Unit:* {location if location else 'Site Area'}
⚠️ *Category:* {incident_type}

📋 *1. What Happened (घटना का संक्षिप्त विवरण):*
(Clear, factual 2-sentence summary)

🔍 *2. Immediate & Root Causes (मूल कारण):*
• *Unsafe Act / Condition:* (Identify specific failure)
• *Systemic / Planning Gap:* (Identify supervision, PTW, or SOP lapse)

🛡️ *3. Corrective Actions & Key Learnings (मुख्य सीख एवं निवारक उपाय):*
• (Point 1 - Immediate preventive step)
• (Point 2 - SOP / Engineering control)
• (Point 3 - Toolbox Talk / Briefing note for supervisors & workmen)

━━━━━━━━━━━━━━━━━━━━━
*Safety Rule:* "Zero Compromise on Safety Protocols. Speak Up for Safety!"
"""
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt
                )
                
                st.session_state['generated_output'] = response.text
                st.success("✅ Key Learnings successfully generated!")
            except Exception as e:
                st.error(f"Error generating learning alert: {e}")

# Display & Action Section
if 'generated_output' in st.session_state:
    st.markdown("---")
    st.subheader("📱 WhatsApp Broadcast Preview")
    
    # Allow user to edit before sending
    final_message = st.text_area(
        "Edit message before sending (optional):",
        value=st.session_state['generated_output'],
        height=280
    )
    
    # URL encode for WhatsApp Web / Mobile deep link
    encoded_message = urllib.parse.quote(final_message)
    whatsapp_url = f"https://wa.me/?text={encoded_message}"
    
    col_wa, col_reset = st.columns([3, 1])
    with col_wa:
        st.markdown(
            f"""
            <a href="{whatsapp_url}" target="_blank" style="text-decoration: none;">
                <button style="
                    background-color: #25D366;
                    color: white;
                    border: none;
                    padding: 12px 20px;
                    font-size: 16px;
                    font-weight: 700;
                    border-radius: 8px;
                    cursor: pointer;
                    width: 100%;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                    transition: 0.2s ease-in-out;
                ">
                    📲 One-Click Share to WhatsApp
                </button>
            </a>
            """,
            unsafe_allow_html=True
        )
    with col_reset:
        if st.button("🔄 Clear", use_container_width=True):
            del st.session_state['generated_output']
            st.rerun()
