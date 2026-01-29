import streamlit as st
import subprocess
import datetime
import database
import os
import pandas as pd

# -------------------------------------------------
# Page config
# -------------------------------------------------
st.set_page_config(
    page_title="PresenX Dashboard",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------------------------
# Get Current Date and Time
# -------------------------------------------------
now = datetime.datetime.now()
current_date = now.strftime("%Y-%m-%d")
display_date = now.strftime("%A, %B %d, %Y")

# -------------------------------------------------
# AuroraFlow CSS Styling (Darker High-Contrast Version)
# -------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Inter:wght@300;400;600&display=swap');

/* High-Contrast Dark Background */
[data-testid="stAppViewContainer"] {
    background-color: #0f1117 !important;
    background-image: radial-gradient(at 0% 0%, rgba(30, 58, 138, 0.15) 0, transparent 50%), 
                      radial-gradient(at 50% 0%, rgba(88, 28, 135, 0.15) 0, transparent 50%) !important;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0) !important;
}

/* Glassmorphism Containers - Higher Opacity for Contrast */
.glass-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 24px;
    padding: 2.5rem;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.6);
    margin-bottom: 25px;
}

/* Typography */
.main-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 4rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a5b4fc, #d8b4fe, #a5b4fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    margin-bottom: 0rem;
    letter-spacing: 5px;
}

.sub-title {
    font-family: 'Inter', sans-serif;
    font-size: 1rem;
    color: #cbd5e1;
    text-align: center;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
    opacity: 0.9;
    font-weight: 600;
}

.date-display {
    font-family: 'Inter', sans-serif;
    font-size: 1.2rem;
    color: #d8b4fe;
    text-align: center;
    margin-bottom: 1rem;
    font-weight: 500;
}

/* Force Labels to be Bold and White */
label, [data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
    font-weight: 700 !important;
    font-size: 1.1rem !important;
    letter-spacing: 1px;
}

h3 {
    color: #ffffff !important;
    font-weight: 700 !important;
    font-family: 'Orbitron', sans-serif !important;
    letter-spacing: 2px;
}

/* 3D Glass Buttons */
div.stButton > button {
    width: 100%;
    background: rgba(255, 255, 255, 0.08) !important;
    color: white !important;
    height: 90px;
    font-family: 'Inter', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    border-radius: 20px;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    text-transform: uppercase;
    letter-spacing: 2px;
}

div.stButton > button:hover {
    background: rgba(255, 255, 255, 0.15) !important;
    border: 1px solid rgba(165, 180, 252, 0.8) !important;
    box-shadow: 0 0 30px rgba(165, 180, 252, 0.4);
    transform: translateY(-8px) scale(1.02);
}

/* Metrics Styling */
[data-testid="stMetricValue"] {
    font-family: 'Orbitron', sans-serif;
    font-size: 3rem !important;
    color: #d8b4fe !important;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    font-family: 'Inter', sans-serif;
    color: #cbd5e1 !important;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 600;
}

/* Dataframe styling */
div[data-testid="stTable"] {
    background: rgba(255, 255, 255, 0.05);
    border-radius: 15px;
}

/* Hide Streamlit components for premium feel */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Header Section
# -------------------------------------------------
st.markdown('<div class="main-title">PRESENX</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">SMART AI ATTENDANCE SYSTEM • V2.0</div>', unsafe_allow_html=True)
st.markdown(f'<div class="date-display">🌐 SYSTEM ONLINE • {display_date}</div>', unsafe_allow_html=True)

# -------------------------------------------------
# Metrics Row
# -------------------------------------------------
with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    
    # Dynamic student count from DB
    student_count = database.get_student_count()
    
    c1.metric("STUDENTS", str(student_count), "SYSTEM ACTIVE")
    c2.metric("RECORDS", "SQLITE", "AUTO-SYNC")
    c3.metric("SECURITY", "AES-256", "ENCRYPTED")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# Main Interface Layout
# -------------------------------------------------
col_ctrl, col_data = st.columns([0.4, 0.6])

with col_ctrl:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("🛠️ CONTROL PANEL")
    # Add Student ID input for registration
    student_id = st.text_input("ENTER STUDENT ID", placeholder="e.g. 101")
    
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("⚡ REGISTER FACE"):
        if student_id:
            st.info(f"Starting Registration for ID: {student_id}...")
            subprocess.Popen(["python", "capture_faces.py", student_id])
        else:
            st.error("Please enter a Student ID first!")
            
    if st.button("📸 SCAN FOR ATTENDANCE"):
        st.info("Starting Face Recognition...")
        subprocess.Popen(["python", "main.py"])
    st.markdown('</div>', unsafe_allow_html=True)

with col_data:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("🗓️ ATTENDANCE LOGS")
    
    # Date selection for logs
    selected_date = st.date_input("SELECT RECORD DATE", now.date())
    
    # Fetch records from DB
    df_logs = database.get_attendance_by_date(str(selected_date))
    
    if not df_logs.empty:
        st.markdown(f"<p style='color:#a5b4fc; font-weight:bold;'>SYNCED WITH DATABASE: {selected_date}</p>", unsafe_allow_html=True)
        st.dataframe(df_logs, width='stretch')
    else:
        st.warning(f"NO RECORDS FOUND FOR {selected_date}")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------
# Footer
# -------------------------------------------------
st.markdown("""
<div style="text-align: center; color: #64748b; padding-top: 60px; font-family: 'Inter', sans-serif; letter-spacing: 2px; font-size: 0.8rem;">
    CORE SYSTEM ACCESSED • PROJECT AI ATTENDANCE • 2026
</div>
""", unsafe_allow_html=True)
