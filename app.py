import streamlit as st
from datetime import date, datetime

# Page configuration
st.set_page_config(
    page_title="Streak Fire",
    page_icon="🔥",
    layout="centered"
)

# Custom CSS to replicate the dark mode and glassmorphism aesthetic
st.markdown("""
    <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

        /* Root Variables */
        :root {
            --bg-color: #0d0d12;
            --text-color: #ffffff;
            --accent-color: #7000ff;
            --accent-glow: #7000ff80;
            --glass-bg: rgba(255, 255, 255, 0.05);
            --glass-border: rgba(255, 255, 255, 0.1);
            --input-bg: rgba(255, 255, 255, 0.1);
        }

        /* Global Reset & Body override (Streamlit specifics) */
        .stApp {
            background-color: var(--bg-color);
            background: radial-gradient(circle at 50% -20%, #1a1a2e, #0d0d12);
            color: var(--text-color);
            font-family: 'Inter', sans-serif;
        }

        /* Hide main menu and footer */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* Container styling */
        .main-container {
            max-width: 450px;
            margin: 2rem auto;
            padding: 2.5rem;
            background: var(--glass-bg);
            backdrop-filter: blur(10px);
            border: 1px solid var(--glass-border);
            border-radius: 20px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            text-align: center;
        }

        /* Typography */
        h1 {
            font-weight: 800;
            font-size: 3rem !important;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, #fff, var(--accent-color));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -1px;
            text-align: center;
            padding-bottom: 0.5rem;
        }

        p.subtitle {
            color: rgba(255, 255, 255, 0.6);
            margin-bottom: 2.5rem;
            font-size: 1rem;
            text-align: center;
        }

        /* Input styling overrides */
        .stDateInput > label {
            color: rgba(255, 255, 255, 0.8) !important;
            font-weight: 600 !important;
        }
        
        .stDateInput input {
            background-color: var(--input-bg) !important;
            color: white !important;
            border: 1px solid var(--glass-border) !important;
            border-radius: 12px !important;
        }

        /* Streak Display Circle */
        .streak-circle {
            width: 220px;
            height: 220px;
            margin: 2rem auto 1.5rem;
            border-radius: 50%;
            background: radial-gradient(circle at center, rgba(112, 0, 255, 0.1), transparent 70%);
            border: 2px solid var(--accent-color);
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            box-shadow: 0 0 30px var(--accent-glow), inset 0 0 20px var(--accent-glow);
            animation: pulse 3s infinite ease-in-out;
        }

        .streak-count {
            font-size: 5.5rem;
            font-weight: 800;
            line-height: 1;
            color: #fff;
            text-shadow: 0 0 20px var(--accent-color);
        }

        .streak-label {
            font-size: 1.1rem;
            font-weight: 600;
            letter-spacing: 3px;
            color: rgba(255, 255, 255, 0.7);
            margin-top: 0.5rem;
        }

        .message {
            font-size: 1.3rem;
            color: var(--accent-color);
            font-weight: 600;
            text-align: center;
            margin-top: 1rem;
        }

        @keyframes pulse {
            0% { box-shadow: 0 0 20px var(--accent-glow); }
            50% { box-shadow: 0 0 40px var(--accent-glow); }
            100% { box-shadow: 0 0 20px var(--accent-glow); }
        }
    </style>
""", unsafe_allow_html=True)

# Main App Layout
st.markdown("<h1>Streak Fire</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">Track your consistency effortlessly</p>', unsafe_allow_html=True)

# Date Input
col1, col2, col3 = st.columns([1, 6, 1])
with col2:
    start_date = st.date_input("When did you start?", value=None, max_value=date.today())

# Streak Calculation
if start_date:
    today = date.today()
    delta = today - start_date
    diff_days = delta.days

    # Determine message
    if diff_days == 0:
        message = "Day 1! Let's go!"
    elif diff_days < 7:
        message = "Great start!"
    elif diff_days < 30:
        message = "You're on fire!"
    else:
        message = "Unstoppable!"

    # Display Streak
    st.markdown(f"""
        <div class="streak-circle">
            <span class="streak-count">{diff_days}</span>
            <span class="streak-label">DAYS</span>
        </div>
        <div class="message">{message}</div>
    """, unsafe_allow_html=True)

else:
    # Placeholder if no date is selected (optional, or just show nothing)
    st.markdown("""
        <div style="height: 50px;"></div>
    """, unsafe_allow_html=True)
