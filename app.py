"""Streamlit edition of Heart Failure: Survival Quest. Educational game for fictional cases."""
import streamlit as st
import pandas as pd
from quest_model import PLAYERS, LABS, sample, train

# 1. Page Configuration
st.set_page_config(
    page_title="Heart Failure: Survival Quest",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Pixel Art / Game CSS with Animations
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

    @media (prefers-reduced-motion: reduce) { .pulsing-heart, .shaking-skull { animation: none !important; } }
    /* Global Arcade Theme */
    .stApp {
        background-color: #12131a;
        color: #f1f5f9;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

    /* Game Header Banner */
    .game-banner {
        background: linear-gradient(90deg, #101216 0%, #1f2430 100%);
        border: 4px solid #ff0055;
        border-radius: 12px;
        padding: 15px 25px;
        text-align: center;
        box-shadow: 0 6px 0 #000;
        margin-bottom: 25px;
    }
    .game-banner h1 {
        font-family: 'Press Start 2P', cursive;
        color: #ffcc00 !important;
        font-size: 20px;
        text-shadow: 3px 3px #ff0055;
        margin: 0;
    }

    /* Pulsing Heart Animation 💓 */
    .pulsing-heart {
        display: inline-block;
        font-size: 80px;
        animation: heartBeat 0.8s infinite alternate;
    }
    @keyframes heartBeat {
        0% { transform: scale(1); }
        100% { transform: scale(1.3); }
    }

    /* Skull Shake Animation 💀 */
    .shaking-skull {
        display: inline-block;
        font-size: 80px;
        animation: skullShake 0.5s infinite alternate;
    }
    @keyframes skullShake {
        0% { transform: scale(1) rotate(-8deg); }
        100% { transform: scale(1.2) rotate(8deg); }
    }

    /* Game Over Card (Danger Pop-up) */
    .card-gameover-popup {
        background: #3b0d11;
        border: 4px solid #ff3366;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 0 30px rgba(255, 51, 102, 0.8);
        text-align: center;
    }
    .card-gameover-popup h2 {
        font-family: 'Press Start 2P', cursive;
        color: #ff3366 !important;
        font-size: 22px;
        margin-top: 15px;
        margin-bottom: 10px;
    }
    .card-gameover-popup p {
        color: #fca5a5 !important;
        font-weight: bold;
        font-size: 16px;
    }

    /* Victory Card (Safe Pop-up) */
    .card-victory-popup {
        background: #092e1b;
        border: 4px solid #00ff66;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 0 30px rgba(0, 255, 102, 0.7);
        text-align: center;
    }
    .card-victory-popup h2 {
        font-family: 'Press Start 2P', cursive;
        color: #00ff66 !important;
        font-size: 22px;
        margin-top: 15px;
        margin-bottom: 10px;
    }
    .card-victory-popup p {
        color: #a7f3d0 !important;
        font-weight: bold;
        font-size: 16px;
    }

    /* Big Arcade Play Button */
    .stButton>button {
        background: linear-gradient(180deg, #ffcc00 0%, #e6b800 100%);
        color: #000000;
        font-family: 'Press Start 2P', cursive;
        font-size: 14px;
        border: 3px solid #ffffff;
        border-radius: 10px;
        height: 55px;
        box-shadow: 0 6px 0 #806600;
        transition: all 0.1s ease;
        width: 100%;
    }
    .stButton>button:hover {
        transform: translateY(3px);
        box-shadow: 0 3px 0 #806600;
        background: #ffcc00;
        color: #000;
    }

    /* Streamlit Dialog/Modal Dark Styling */
    div[role="dialog"] {
        background-color: #1a1c23 !important;
        border: 2px solid #ffcc00 !important;
        border-radius: 16px !important;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return train()[0]


def play_tone(outcome):
    import numpy as np
    bad = outcome == "gameover"
    notes = [300, 260, 220, 150] if bad else [261, 329, 392, 523, 659, 783]
    wave = []
    for i, freq in enumerate(notes):
        t = np.arange(int(22050 * (0.3 if i == len(notes)-1 else 0.12))) / 22050
        wave.append(0.08 * np.sin(2 * np.pi * freq * t) * np.exp(-14 * t))
    st.audio(np.concatenate(wave), sample_rate=22050, autoplay=True)


@st.dialog("🎮 ASSESSMENT RESULT")
def show_result_popup(score):
    event = score >= 0.5
    if sound:
        play_tone("gameover" if event else "victory")
    style = "card-gameover-popup" if event else "card-victory-popup"
    motion = "shaking-skull" if event else "pulsing-heart"
    icon, headline = ("💀", "GAME OVER!") if event else ("💓", "LEVEL CLEAR!")
    label = "Death recorded" if event else "No death recorded"
    st.markdown(f"""
        <div class="{style}"><span class="{motion}">{icon}</span>
        <h2>{headline}</h2><p>Model class · {label} during follow-up</p></div>
        """, unsafe_allow_html=True)
    st.metric("Score for the displayed class", f"{(score if event else 1-score):.1%}")
    st.caption("Fictional case. This model score cannot establish clinical risk or a diagnosis.")


with st.sidebar:
    st.markdown("### 🎮 GAME MENU")
    sound = st.toggle("Arcade sounds", value=False)
    st.write("Model · XGBoost")
    st.caption("Pick a fictional player, choose a lab pack and adjust the vitality controls.")
    st.caption("The target is mortality during follow-up in records of existing heart failure. Follow-up duration is excluded.")

st.markdown('<div class="game-banner"><h1>🍄 HEART FAILURE: SURVIVAL QUEST 🍄</h1></div>', unsafe_allow_html=True)
st.info("Fictional profiles only. Educational demo with no medical use.")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### 👤 PLAYER STATS")
    player = st.selectbox("Player", list(PLAYERS))
    age, sex, smoking = PLAYERS[player]
    st.write(f"Age (Level) · {age}")
    st.write("Sex · " + ("Male" if sex else "Female"))
    st.write("Smoking · " + ("Yes" if smoking else "No"))
with col2:
    st.markdown("### 🧪 POTIONS & LABS")
    labs = st.selectbox("Lab pack", list(LABS))
    creat, sodium, platelets, cpk = LABS[labs]
    st.write(f"Serum creatinine · {creat}")
    st.write(f"Serum sodium · {sodium}")
    st.write(f"Platelet count · {platelets:,}")
    st.write(f"CPK · {cpk}")
with col3:
    st.markdown("### 💓 HEALTH & VITALITY")
    hp = st.slider("Ejection fraction (HP %)", 10, 80, 38)
    bp = st.checkbox("High blood pressure")
    diabetes = st.checkbox("Diabetes")
    anaemia = st.checkbox("Anaemia")
if st.button("▶ PRESS START", use_container_width=True):
    flags = 4 * bp + 2 * diabetes + anaemia
    row = sample(player, labs, flags, hp)
    model = load_model()
    score = float(model.predict_proba(pd.DataFrame([row]))[0, 1])
    show_result_popup(score)
