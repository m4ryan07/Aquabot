import streamlit as st
from groq import Groq
import random
import streamlit.components.v1 as components

# ─────────────────────────────────────────────
# 0. PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AquaBot — Indian Waters Guide",
    page_icon="🌊",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# 1. CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;1,400&family=Montserrat:wght@300;400;500;600;700&display=swap');

:root {
    --teal:         #0e9aa7;
    --aqua:         #3ecfcf;
    --foam:         #d4f0f7;
    --gold:         #e8b84b;
    --glass-border: rgba(62, 207, 207, 0.2);
    --radius:       14px;
}

/* Background */
.stApp {
    background: linear-gradient(160deg, #091a28 0%, #0c2336 45%, #0d2f42 100%);
    min-height: 100vh;
    font-family: 'Montserrat', sans-serif;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 740px !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #07131e !important;
    border-right: 1px solid var(--glass-border);
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] li,
[data-testid="stSidebar"] label {
    color: var(--foam) !important;
    font-size: 0.84rem;
}
.sidebar-title {
    font-family: 'Lora', serif;
    font-size: 1.2rem;
    font-weight: 600;
    color: var(--aqua) !important;
    text-align: center;
    letter-spacing: 0.02em;
}

/* Fact card */
.fact-card {
    background: rgba(14, 154, 167, 0.08);
    border: 1px solid var(--glass-border);
    border-radius: var(--radius);
    padding: 0.85rem 0.95rem;
    margin-top: 0.4rem;
    transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
    cursor: default;
}
.fact-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(62, 207, 207, 0.12);
    border-color: var(--aqua);
}
.fact-label {
    font-size: 0.6rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--aqua);
    margin-bottom: 0.45rem;
}
.fact-text {
    font-family: 'Lora', serif;
    font-style: italic;
    font-size: 0.82rem;
    line-height: 1.6;
    color: var(--foam);
    margin: 0;
}

/* Gauge */
.gauge-label {
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--aqua);
    margin-bottom: 4px;
}
[data-testid="stProgressBar"] > div {
    background: rgba(62, 207, 207, 0.1);
    border-radius: 99px;
    height: 5px !important;
}
[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, var(--teal), var(--aqua), var(--gold));
    border-radius: 99px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: rgba(13, 35, 55, 0.6) !important;
    border: 1px solid var(--glass-border) !important;
    border-radius: var(--radius) !important;
    padding: 0.9rem 1.1rem !important;
    margin-bottom: 0.6rem !important;
    animation: fadeUp 0.3s ease forwards;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background: rgba(25, 18, 6, 0.55) !important;
    border-color: rgba(232, 184, 75, 0.18) !important;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] strong {
    color: var(--foam) !important;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Chat input: light bg + dark text (most reliable fix across browsers) ── */
[data-testid="stChatInput"] {
    border: 1px solid var(--glass-border) !important;
    border-radius: 10px !important;
    background: #dff0f7 !important;
}
[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:focus,
[data-testid="stChatInput"] textarea:active {
    background: #dff0f7 !important;
    color: #071c2b !important;
    -webkit-text-fill-color: #071c2b !important;
    caret-color: #0e9aa7 !important;
    font-family: 'Montserrat', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 500 !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #4a7a8a !important;
    -webkit-text-fill-color: #4a7a8a !important;
}

/* Welcome screen */
.welcome-wrap {
    text-align: center;
    padding: 3rem 1rem 1.5rem;
    animation: fadeUp 0.6s ease forwards;
}
.welcome-icon {
    font-size: 4rem;
    line-height: 1;
    margin-bottom: 0.7rem;
    display: block;
}
.welcome-title {
    font-family: 'Lora', serif;
    font-size: clamp(2rem, 5vw, 3rem);
    font-weight: 600;
    background: linear-gradient(125deg, #cceef5 10%, #3ecfcf 55%, #e8b84b 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.15;
    margin: 0 0 0.4rem;
}
.welcome-divider {
    width: 44px;
    height: 2px;
    background: linear-gradient(90deg, var(--teal), var(--aqua));
    margin: 0.5rem auto 1rem;
    border-radius: 2px;
}
.welcome-sub {
    font-size: 0.88rem;
    font-weight: 300;
    color: rgba(204, 238, 245, 0.55);
    letter-spacing: 0.04em;
    margin-bottom: 2.2rem;
    line-height: 1.7;
}

/* Name input */
.stTextInput > div > div > input {
    background: rgba(9, 26, 40, 0.85) !important;
    border: 1px solid var(--glass-border) !important;
    border-radius: 8px !important;
    color: #cce8f0 !important;
    -webkit-text-fill-color: #cce8f0 !important;
    font-family: 'Montserrat', sans-serif !important;
    font-size: 0.92rem !important;
    padding: 0.55rem 1rem !important;
}
.stTextInput > div > div > input::placeholder {
    color: rgba(180, 220, 235, 0.3) !important;
    -webkit-text-fill-color: rgba(180, 220, 235, 0.3) !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--aqua) !important;
    box-shadow: 0 0 0 2px rgba(62, 207, 207, 0.15) !important;
    outline: none !important;
}
.stTextInput label {
    color: rgba(204, 238, 245, 0.6) !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, var(--teal) 0%, var(--aqua) 100%) !important;
    color: #071420 !important;
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.55rem 1.5rem !important;
    transition: opacity 0.18s, transform 0.18s !important;
    width: 100% !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 5px 18px rgba(62, 207, 207, 0.25) !important;
}

/* Chat header */
.bot-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 1rem;
    padding-bottom: 0.65rem;
    border-bottom: 1px solid var(--glass-border);
}
.bot-name {
    font-family: 'Lora', serif;
    font-size: 1.3rem;
    font-weight: 600;
    background: linear-gradient(125deg, #cceef5, #3ecfcf);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.bot-tagline {
    font-size: 0.67rem;
    color: rgba(204, 238, 245, 0.4);
    letter-spacing: 0.07em;
    text-transform: uppercase;
    margin-top: 1px;
}

p, li { color: var(--foam); }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 2. WATER FACTS
# ─────────────────────────────────────────────
WATER_FACTS = [
    "The Gangetic dolphin (*Platanista gangetica*) is one of the world's only freshwater dolphin species and India's national aquatic animal.",
    "The Brahmaputra carved its gorge *before* the Himalayas rose — making it older than the mountains it flows through.",
    "Chilika Lake in Odisha is Asia's largest brackish water lagoon, sheltering over a million migratory birds each winter.",
    "The Narmada flows *west*, unusually for peninsular rivers — a full walk of its banks spans roughly 3,700 km.",
    "Wular Lake in Kashmir is one of Asia's largest freshwater lakes, fed by the Jhelum River.",
    "The Zanskar freezes in winter, forming the *Chadar Trek* — an ice highway used by villagers for centuries.",
    "The Indian Ocean is the only ocean named after a country, and India sits at its geographic heart.",
    "Dal Lake in Srinagar hosts a floating economy of markets, gardens, and houseboats built entirely on water.",
    "The Godavari is called *Vridha Ganga* (the Old Ganges) and has India's second-largest river basin.",
    "The Bay of Bengal is the world's largest bay, bounded by India, Bangladesh, Myanmar, and the Andaman Islands.",
]

# ─────────────────────────────────────────────
# 3. SESSION STATE
# ─────────────────────────────────────────────
if "user_name"     not in st.session_state: st.session_state.user_name     = None
if "messages"      not in st.session_state: st.session_state.messages      = []
if "greeting_done" not in st.session_state: st.session_state.greeting_done = False
if "fact_index"    not in st.session_state: st.session_state.fact_index    = random.randint(0, len(WATER_FACTS)-1)

# ─────────────────────────────────────────────
# 4. SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-title">🌊 AquaBot</p>', unsafe_allow_html=True)
    st.markdown("---")

    msg_count = len([m for m in st.session_state.messages if m["role"] != "system"])
    depth_pct  = min(msg_count / 20, 1.0)
    depth_label = (
        "Surface 🫧"   if depth_pct < 0.25 else
        "Wading 🌿"    if depth_pct < 0.55 else
        "Deep 🐬"      if depth_pct < 0.85 else
        "The Abyss 🌊"
    )
    st.markdown(f'<p class="gauge-label">Depth — {depth_label}</p>', unsafe_allow_html=True)
    st.progress(depth_pct)
    st.markdown("<br>", unsafe_allow_html=True)

    fact = WATER_FACTS[st.session_state.fact_index]
    st.markdown(f"""
    <div class="fact-card">
        <p class="fact-label">💧 Water Fact of the Day</p>
        <p class="fact-text">{fact}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:0.6rem;color:rgba(204,238,245,0.35);letter-spacing:0.12em;
                text-transform:uppercase;margin-bottom:0.5rem;">Topics to explore</div>
    """, unsafe_allow_html=True)
    for t in [
        "🕉️ Mythology of the Ganga",
        "🏔️ Brahmaputra Gorge",
        "🌊 Bay of Bengal",
        "🦆 Chilika Lake birds",
        "🧊 The Chadar Trek",
        "🏝️ Lakshadweep Atolls",
    ]:
        st.markdown(f"<p style='margin:0.2rem 0;'>{t}</p>", unsafe_allow_html=True)

    st.markdown("---")
    if st.session_state.user_name:
        if st.button("🔄 New Conversation"):
            st.session_state.messages      = []
            st.session_state.greeting_done = False
            st.session_state.fact_index    = random.randint(0, len(WATER_FACTS)-1)
            st.rerun()
        if st.button("👤 Change Name"):
            st.session_state.user_name     = None
            st.session_state.messages      = []
            st.session_state.greeting_done = False
            st.rerun()

# ─────────────────────────────────────────────
# 5. API CLIENT
# ─────────────────────────────────────────────
if "GROQ_API_KEY" not in st.secrets:
    st.error("⚠️ Add GROQ_API_KEY to `.streamlit/secrets.toml`")
    st.stop()

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# ─────────────────────────────────────────────
# 6. WELCOME SCREEN
# ─────────────────────────────────────────────
if st.session_state.user_name is None:

    # Animated wave canvas hero
    components.html("""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Lora:wght@600&family=Montserrat:wght@300;400&display=swap');
      * { margin:0; padding:0; box-sizing:border-box; }
      body { background: transparent; overflow: hidden; }
      #hero {
        position: relative;
        width: 100%;
        height: 260px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 6px;
      }
      canvas#waves {
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
      }
      .hero-text {
        position: relative;
        z-index: 2;
        text-align: center;
      }
      .hero-title {
        font-family: 'Lora', serif;
        font-size: 3rem;
        font-weight: 600;
        background: linear-gradient(125deg, #cceef5 10%, #3ecfcf 55%, #e8b84b 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: fadeUp 0.8s ease forwards;
        opacity: 0;
      }
      .hero-sub {
        font-family: 'Montserrat', sans-serif;
        font-weight: 300;
        font-size: 0.85rem;
        color: rgba(204,238,245,0.65);
        letter-spacing: 0.06em;
        margin-top: 6px;
        animation: fadeUp 0.8s ease 0.3s forwards;
        opacity: 0;
      }
      .hero-divider {
        width: 40px; height: 2px;
        background: linear-gradient(90deg, #0e9aa7, #3ecfcf);
        border-radius: 2px;
        margin: 6px auto 0;
        animation: fadeUp 0.8s ease 0.15s forwards;
        opacity: 0;
      }
      @keyframes fadeUp {
        from { opacity:0; transform: translateY(14px); }
        to   { opacity:1; transform: translateY(0); }
      }
    </style>

    <div id="hero">
      <canvas id="waves"></canvas>
      <div class="hero-text">
        <div class="hero-title">🌊 AquaBot</div>
        <div class="hero-divider"></div>
        <div class="hero-sub">India's Rivers · Lakes · Oceans &nbsp;·&nbsp; Mythology · Ecology · History</div>
      </div>
    </div>

    <script>
      const canvas = document.getElementById('waves');
      const ctx    = canvas.getContext('2d');

      function resize() {
        canvas.width  = canvas.offsetWidth;
        canvas.height = canvas.offsetHeight;
      }
      resize();
      window.addEventListener('resize', resize);

      const WAVES = [
        { y: 0.62, amp: 18, freq: 0.018, speed: 0.022, color: 'rgba(14,154,167,0.25)' },
        { y: 0.70, amp: 14, freq: 0.024, speed: 0.030, color: 'rgba(62,207,207,0.20)' },
        { y: 0.78, amp: 10, freq: 0.030, speed: 0.018, color: 'rgba(62,207,207,0.13)' },
        { y: 0.85, amp:  7, freq: 0.040, speed: 0.040, color: 'rgba(232,184,75,0.10)' },
      ];

      let t = 0;
      function draw() {
        const W = canvas.width, H = canvas.height;
        ctx.clearRect(0, 0, W, H);

        WAVES.forEach(w => {
          ctx.beginPath();
          ctx.moveTo(0, H);
          for (let x = 0; x <= W; x++) {
            const y = w.y * H + Math.sin(x * w.freq + t * w.speed * 60) * w.amp;
            ctx.lineTo(x, y);
          }
          ctx.lineTo(W, H);
          ctx.closePath();
          ctx.fillStyle = w.color;
          ctx.fill();
        });

        t += 0.016;
        requestAnimationFrame(draw);
      }
      draw();
    </script>
    """, height=270)

    col1, col2, col3 = st.columns([1, 1.6, 1])
    with col2:
        name_input = st.text_input(
            "What shall we call you?",
            placeholder="Enter your name…",
            key="name_field"
        )
        begin = st.button("Begin Journey 🚣", use_container_width=True)

    if begin:
        if name_input.strip():
            st.session_state.user_name = name_input.strip()
            st.session_state.messages  = [
                {
                    "role": "system",
                    "content": (
                        f"You are AquaBot, a knowledgeable AI guide to all of India's water bodies — "
                        f"rivers, lakes, wetlands, seas, bays, and oceans. "
                        f"The user's name is {st.session_state.user_name}. Address them by name occasionally. "
                        "Cover rivers (Ganga, Brahmaputra, Kaveri, Godavari, Narmada, etc.), "
                        "lakes (Dal, Chilika, Wular, Loktak, etc.), "
                        "oceans and seas (Indian Ocean, Bay of Bengal, Arabian Sea, Lakshadweep Sea), "
                        "wetlands, marine life, coastal geography, and monsoon hydrology. "
                        "Speak with warmth and storytelling — weave mythology, ecology, history, and geography. "
                        "Use markdown formatting (bold, italics, bullet points) to make responses beautiful."
                    )
                }
            ]
            st.session_state.greeting_done = False
            st.rerun()
        else:
            st.warning("Please enter your name to begin.")

# ─────────────────────────────────────────────
# 7. CHAT INTERFACE
# ─────────────────────────────────────────────
else:
    st.markdown(f"""
    <div class="bot-header">
        <span style="font-size:1.7rem;">🌊</span>
        <div>
            <div class="bot-name">AquaBot</div>
            <div class="bot-tagline">Hello, {st.session_state.user_name} · India's Waters Await</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Add greeting to history ONCE, before the render loop ──
    # This is the fix for double-rendering: we never render it live AND from history.
    # We store it first, then the loop renders everything exactly once.
    if not st.session_state.greeting_done:
        greeting = (
            f"Namaste, **{st.session_state.user_name}**! 🙏\n\n"
            "I'm **AquaBot** — your guide to India's rivers, lakes, seas, and oceans. "
            "From the sacred Ganga to the shimmering Dal Lake, from the Bay of Bengal "
            "to the coral atolls of Lakshadweep — every water body has a story to tell.\n\n"
            "*What would you like to explore today?*"
        )
        st.session_state.messages.append({"role": "assistant", "content": greeting})
        st.session_state.greeting_done = True

    # ── Render full history (single pass, no duplicates) ──
    for message in st.session_state.messages:
        if message["role"] == "system":
            continue
        avatar = "🌊" if message["role"] == "assistant" else "🧭"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    # ── Chat input & streaming ──
    if prompt := st.chat_input("Ask about any Indian water body…"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="🧭"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🌊"):
            placeholder    = st.empty()
            full_response  = ""

            completion = client.chat.completions.create(
                model    = "llama-3.3-70b-versatile",
                messages = st.session_state.messages,
                stream   = True,
                temperature = 0.72,
                max_tokens  = 1024,
            )

            for chunk in completion:
                delta = chunk.choices[0].delta.content
                if delta:
                    full_response += delta
                    placeholder.markdown(full_response + "▌")

            placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})

        st.rerun()