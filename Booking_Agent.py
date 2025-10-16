import streamlit as st
from groq import Groq
import datetime

# DIRECT API KEY (Unsafe for production, ok for demonstration!)
GROQ_API_KEY = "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"

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

# UI Setup
st.set_page_config(
    page_title="AI Appointment Scheduler",
    page_icon="🗓️",
    layout="centered"
)

# Custom Styles
st.markdown("""
    <style>
    .stApp {
        background: #111111 !important;
        color: #f5f5f5 !important;
        font-family: 'Segoe UI', sans-serif;
    }
    .appointment-card {
        background-color: #222222 !important;
        color: #f5f5f5 !important;
        padding: 1.5em;
        border-radius: 12px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.25);
        margin-top: 20px;
    }
    .stButton button {
        background-color: #0078D7 !important;
        color: white !important;
        border-radius: 8px !important;
        font-size: 16px !important;
        padding: 0.5em 1.2em !important;
    }
    h1, h2, h3, h4, h5, h6, label, .stTextInput, .stDateInput, .stTimeInput, .stSelectbox, .stTextArea {
        color: #f5f5f5 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🗓️ AI Appointment Scheduler")
st.write("Book your appointments easily. Powered by **Groq API**.")

with st.container():
    st.markdown("<div class='appointment-card'>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name", placeholder="John Doe")
        email = st.text_input("Email Address", placeholder="john@example.com")
    with col2:
        date = st.date_input("Preferred Date", datetime.date.today())
        time = st.time_input("Preferred Time", datetime.datetime.now().time())
    appointment_type = st.selectbox(
        "Type of Appointment",
        ["Consultation", "Follow-up", "Demo Session", "Other"],
        index=0
    )
    notes = st.text_area("Additional Notes", placeholder="Mention purpose, details, etc.")
    st.markdown("</div>", unsafe_allow_html=True)

if st.button("Confirm Booking"):
    with st.spinner('Scheduling your appointment...'):
        messages = [
            {"role": "system", "content": "You are an AI assistant that schedules appointments and confirms details professionally."},
            {"role": "user", "content": f"Book an appointment for {name} ({email}) on {date} at {time}. Type: {appointment_type}. Notes: {notes}"}
        ]
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
        )
        # fastmcp/Groq returns choice objects where .message is an object, not a dict.
        # Use attribute access; provide a conservative fallback to support older styles.
        choice = response.choices[0]
        msg = getattr(choice, "message", None)
        if msg is None:
            # fallback: maybe the choice itself is a dict-like
            ai_reply = choice.get("message", {}).get("content") if isinstance(choice, dict) else None
        else:
            # message may expose .content as either a string or an object; handle both
            ai_reply = getattr(msg, "content", None)
            if ai_reply is None and isinstance(msg, dict):
                ai_reply = msg.get("content")

    st.success("✅ Appointment Scheduled Successfully!")
    # Ensure ai_reply is a string before writing
    st.write(ai_reply if ai_reply is not None else "(No assistant response)")
    with st.expander("Appointment Summary"):
        st.markdown(f"""
        **Name:** {name}  
        **Email:** {email}  
        **Date:** {date}  
        **Time:** {time.strftime('%I:%M %p')}  
        **Type:** {appointment_type}  
        **Notes:** {notes}
        """)

