"""Agent Smith - Sanal Alem Ajani icin Streamlit arayuzu.

Hurriyet Dunyasi'ndaki Agent Smith karakterini tarayicida denenebilir bir
sohbet uygulamasina cevirir. Ajan durumu (uyaniklik, oda, kiyafet, davranis)
oturum boyunca korunur; her cevabin hangi motorla uretildigi arayuzde gosterilir.
"""

from __future__ import annotations

import html

import streamlit as st

from agent_smith import (
    GEMINI_API_KEY,
    HAS_GENAI,
    OUTFIT_CATALOG,
    SCENE_CATALOG,
    AgentSmith,
)

st.set_page_config(
    page_title="Agent Smith · Sanal Alem Ajanı",
    page_icon="🕶️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ASSISTANT_AVATAR = "🕶️"
USER_AVATAR = "🎮"

OUTFIT_ICONS = {
    "classic": "🕶️",
    "rock": "🎸",
    "hiphop": "🎤",
    "gala": "🎩",
    "arcade": "🕹️",
    "casual": "☕",
    "pastel": "🌸",
    "summer": "🍦",
    "winter": "❄️",
    "hero": "⚡",
}

SCENE_ICONS = {
    "exterior": "🌤️",
    "city": "🏙️",
    "sutcafe": "🥛",
    "sutisletmesi": "🐄",
    "salon": "💇",
    "podyum": "👗",
    "rock": "🎸",
    "hiphop": "🎧",
    "carsi": "🕹️",
    "lobby": "🛎️",
    "editorial": "📰",
}

BEHAVIOR_LABELS = {
    "follow": "Takip modu",
    "wander": "Serbest dolaşıyor",
    "dance": "Dans ediyor",
    "stay": "Yerinde bekliyor",
}

BEHAVIOR_ICONS = {
    "follow": "🚶",
    "wander": "🧭",
    "dance": "🕺",
    "stay": "🧍",
}

ACTION_LABELS = {
    "wave": "El salladı",
    "follow": "Takibe geçti",
    "wander": "Dolaşmaya başladı",
    "come_here": "Yanına geldi",
    "dance": "Dans etti",
    "stay": "Yerinde bekledi",
}

ENGINE_LABELS = {
    "local": "⚙️ Yerel motor",
    "gemini": "✨ Gemini API",
    "system": "🔒 Sistem kuralı",
}

# Hizli komut butonlari: (st.button anahtari, ajana gonderilecek mesaj)
QUICK_COMMANDS = [
    ("quick_smith", "Smith"),
    ("quick_rock", "rockçı ol ve dans et"),
    ("quick_carsi", "çarşıya gidelim"),
    ("quick_nasilsin", "nasılsın"),
    ("quick_tamam", "tamam"),
]

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=Space+Mono:wght@400;700&display=swap');

:root {
    --bg: #070b08;
    --surface: #0c1510;
    --surface-2: #101b14;
    --line: rgba(130, 200, 155, 0.16);
    --green: #3ee280;
    --green-soft: #9ff0bd;
    --gold: #f2c45e;
    --text: #e9f3ec;
    --muted: #93a89a;
}

html, body, .stApp {
    font-family: 'DM Sans', 'Segoe UI', sans-serif;
}

.stApp [data-testid="stMarkdownContainer"] {
    font-family: 'DM Sans', 'Segoe UI', sans-serif;
}

.stApp {
    color: var(--text);
    background:
        radial-gradient(1000px 480px at 12% -12%, rgba(62, 226, 128, 0.13), transparent 62%),
        radial-gradient(820px 460px at 108% 4%, rgba(242, 196, 94, 0.06), transparent 58%),
        var(--bg);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1040px;
    margin: 0 auto;
    padding-top: 1.7rem;
    padding-bottom: 5.8rem;
}

/* ---------- kenar cubugu ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b1410 0%, #08100c 100%);
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-top: 0.45rem;
}

.side-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 0 0 18px 0;
}

.side-brand-icon {
    width: 44px;
    height: 44px;
    flex: 0 0 44px;
    display: grid;
    place-items: center;
    font-size: 23px;
    border-radius: 13px;
    background: linear-gradient(160deg, rgba(62, 226, 128, 0.2), rgba(9, 17, 12, 0.95));
    border: 1px solid rgba(62, 226, 128, 0.4);
    box-shadow: inset 0 0 18px rgba(62, 226, 128, 0.12);
}

.side-brand-title {
    font-family: 'Space Mono', monospace;
    font-weight: 700;
    font-size: 1.02rem;
    color: #f2fbf5;
    letter-spacing: -0.01em;
    line-height: 1.2;
}

.side-brand-sub {
    font-family: 'Space Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.17em;
    color: var(--green-soft);
    opacity: 0.82;
    margin-top: 3px;
}

.status-panel, .engine-card {
    border-radius: 16px;
    padding: 14px 15px;
    margin-bottom: 12px;
}

.status-panel {
    background: linear-gradient(160deg, rgba(18, 31, 23, 0.92), rgba(11, 19, 14, 0.92));
    border: 1px solid var(--line);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.22);
}

.status-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 12px;
}

.status-title {
    font-family: 'Space Mono', monospace;
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--muted);
}

.state-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    border-radius: 999px;
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    white-space: nowrap;
}

.state-pill.awake {
    color: #86f7b3;
    background: rgba(62, 226, 128, 0.11);
    border: 1px solid rgba(62, 226, 128, 0.42);
    box-shadow: 0 0 0 4px rgba(62, 226, 128, 0.05);
}

.state-pill.asleep {
    color: #a9b9ad;
    background: rgba(160, 180, 165, 0.07);
    border: 1px solid rgba(160, 180, 165, 0.24);
}

.state-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: currentColor;
}

.state-pill.awake .state-dot {
    box-shadow: 0 0 9px currentColor;
    animation: smith-pulse 1.9s ease-in-out infinite;
}

.state-pill.asleep .state-dot {
    background: transparent;
    border: 1.5px solid currentColor;
}

@keyframes smith-pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.4; transform: scale(0.78); }
}

.status-row {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    padding: 6px 0;
    border-top: 1px solid rgba(130, 200, 155, 0.09);
}

.status-row:first-of-type {
    border-top: none;
    padding-top: 0;
}

.status-key {
    color: var(--muted);
    font-size: 0.8rem;
    white-space: nowrap;
}

.status-val {
    color: #e2f1e6;
    font-size: 0.82rem;
    font-weight: 500;
    text-align: right;
    line-height: 1.35;
}

.engine-card {
    background: rgba(13, 22, 16, 0.72);
    border: 1px solid rgba(130, 200, 155, 0.12);
}

.engine-cap {
    font-family: 'Space Mono', monospace;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 7px;
}

.engine-name {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.87rem;
    font-weight: 600;
    color: #dcefe2;
}

.engine-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--green);
    box-shadow: 0 0 10px rgba(62, 226, 128, 0.75);
}

.engine-card.local .engine-dot {
    background: var(--gold);
    box-shadow: 0 0 10px rgba(242, 196, 94, 0.6);
}

.engine-note {
    color: var(--muted);
    font-size: 0.76rem;
    line-height: 1.45;
    margin-top: 5px;
}

.side-section {
    font-family: 'Space Mono', monospace;
    font-size: 0.64rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--muted);
    margin: 16px 0 2px 0;
}

.side-hint {
    color: #7f9687;
    font-size: 0.76rem;
    line-height: 1.4;
    margin: -6px 0 8px 0;
}

[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    justify-content: flex-start;
    text-align: left;
    border-radius: 11px;
    border: 1px solid rgba(130, 200, 155, 0.16);
    background: rgba(16, 28, 21, 0.72);
    color: #d5e8dc;
    font-family: 'DM Sans', 'Segoe UI', sans-serif;
    font-weight: 500;
    font-size: 0.89rem;
    padding: 0.52rem 0.85rem;
    min-height: 2.4rem;
    box-shadow: none;
    transition: border-color 0.16s ease, background 0.16s ease, color 0.16s ease, transform 0.16s ease;
}

[data-testid="stSidebar"] .stButton > button:hover {
    border-color: rgba(62, 226, 128, 0.52);
    background: rgba(62, 226, 128, 0.09);
    color: #f2fbf5;
    transform: translateY(-1px);
}

[data-testid="stSidebar"] .stButton > button:focus-visible {
    outline: none;
    box-shadow: 0 0 0 3px rgba(62, 226, 128, 0.22);
}

[data-testid="stSidebar"] .stButton > button p {
    font-size: 0.89rem;
    font-weight: 500;
    color: inherit;
}

[data-testid="stSidebar"] .st-key-reset button {
    justify-content: center;
    background: linear-gradient(135deg, #3ee280, #24ba6a);
    border: 1px solid rgba(62, 226, 128, 0.78);
    color: #04130a;
    font-weight: 700;
    margin-bottom: 4px;
    box-shadow: 0 8px 22px rgba(34, 184, 102, 0.2);
}

[data-testid="stSidebar"] .st-key-reset button:hover {
    background: linear-gradient(135deg, #58ed93, #2ac874);
    border-color: rgba(120, 240, 170, 0.9);
    color: #031108;
    transform: translateY(-1px);
}

[data-testid="stSidebar"] .st-key-reset button p {
    font-weight: 700;
    color: inherit;
}

[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: rgba(13, 22, 16, 0.6);
    border: 1px solid rgba(130, 200, 155, 0.12);
    border-radius: 12px;
    margin-top: 10px;
}

[data-testid="stSidebar"] [data-testid="stExpander"] summary {
    font-family: 'DM Sans', 'Segoe UI', sans-serif;
    font-size: 0.83rem;
    color: #c3d8cb;
}

[data-testid="stSidebar"] [data-testid="stExpander"] p,
[data-testid="stSidebar"] [data-testid="stExpander"] li {
    font-size: 0.8rem;
    color: #a9bfb1;
    line-height: 1.6;
}

[data-testid="stSidebar"] [data-testid="stExpander"] code {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    color: var(--green-soft);
    background: rgba(62, 226, 128, 0.08);
}

/* ---------- ust kart ---------- */
.hero {
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
    padding: 26px 28px;
    border-radius: 22px;
    border: 1px solid rgba(130, 200, 155, 0.2);
    background: linear-gradient(135deg, rgba(19, 33, 24, 0.96), rgba(9, 15, 11, 0.98));
    box-shadow: 0 22px 55px rgba(0, 0, 0, 0.36);
}

.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background: repeating-linear-gradient(0deg, rgba(62, 226, 128, 0.04) 0 1px, transparent 1px 4px);
    pointer-events: none;
}

.hero::after {
    content: "";
    position: absolute;
    width: 360px;
    height: 360px;
    right: -90px;
    top: -190px;
    background: radial-gradient(circle, rgba(62, 226, 128, 0.24), transparent 66%);
    pointer-events: none;
}

.hero-main {
    position: relative;
    z-index: 1;
    display: flex;
    align-items: center;
    gap: 20px;
    min-width: 0;
}

.hero-avatar {
    width: 80px;
    height: 80px;
    flex: 0 0 80px;
    display: grid;
    place-items: center;
    font-size: 40px;
    border-radius: 22px;
    background: linear-gradient(160deg, #172a1e, #0a120d);
    border: 1px solid rgba(62, 226, 128, 0.42);
    box-shadow: inset 0 0 26px rgba(62, 226, 128, 0.14), 0 10px 26px rgba(0, 0, 0, 0.4);
}

.hero-eyebrow {
    font-family: 'Space Mono', monospace;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.17em;
    color: var(--green);
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Space Mono', monospace;
    font-size: clamp(2rem, 4.2vw, 2.75rem);
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.12;
    color: #f4fbf6;
    margin: 5px 0 7px 0;
    padding: 0;
    text-shadow: 0 0 30px rgba(62, 226, 128, 0.18);
}

.hero-sub {
    color: #a9bfb1;
    font-size: 0.95rem;
    line-height: 1.55;
    margin: 0;
    max-width: 560px;
}

.status-badge {
    position: relative;
    z-index: 1;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 8px 14px;
    border-radius: 999px;
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    white-space: nowrap;
}

.status-badge.awake {
    color: #86f7b3;
    background: rgba(62, 226, 128, 0.11);
    border: 1px solid rgba(62, 226, 128, 0.45);
    box-shadow: 0 0 0 5px rgba(62, 226, 128, 0.06);
}

.status-badge.asleep {
    color: #a9b9ad;
    background: rgba(160, 180, 165, 0.07);
    border: 1px solid rgba(160, 180, 165, 0.24);
}

.status-badge .state-dot {
    width: 8px;
    height: 8px;
}

/* ---------- sohbet ---------- */
.chat-panel, .empty-panel {
    border-radius: 22px;
    border: 1px solid var(--line);
    background: linear-gradient(180deg, rgba(13, 22, 17, 0.78), rgba(9, 15, 11, 0.82));
    box-shadow: 0 18px 45px rgba(0, 0, 0, 0.24);
}

.chat-panel {
    padding: 22px 24px 8px 24px;
}

.empty-panel {
    padding: 36px 24px 34px 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
}

.empty-orb {
    width: 68px;
    height: 68px;
    display: grid;
    place-items: center;
    font-size: 32px;
    border-radius: 50%;
    margin-bottom: 14px;
    background: radial-gradient(circle at 32% 26%, rgba(62, 226, 128, 0.3), rgba(10, 18, 13, 0.94));
    border: 1px solid rgba(62, 226, 128, 0.32);
    box-shadow: 0 0 34px rgba(62, 226, 128, 0.12);
}

.empty-title {
    font-family: 'Space Mono', monospace;
    font-size: 1.06rem;
    font-weight: 700;
    color: #eef9f1;
    margin-bottom: 7px;
}

.empty-text {
    color: var(--muted);
    font-size: 0.93rem;
    line-height: 1.65;
    max-width: 510px;
    margin: 0;
}

.kbd {
    display: inline-block;
    padding: 1px 7px;
    margin: 0 2px;
    border-radius: 6px;
    border: 1px solid rgba(62, 226, 128, 0.24);
    background: rgba(62, 226, 128, 0.08);
    color: var(--green-soft);
    font-family: 'Space Mono', monospace;
    font-size: 0.8em;
    white-space: nowrap;
}

.turn {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 16px;
}

.turn-user {
    flex-direction: row-reverse;
}

.avatar {
    width: 38px;
    height: 38px;
    flex: 0 0 38px;
    display: grid;
    place-items: center;
    font-size: 20px;
    border-radius: 12px;
    border: 1px solid var(--line);
    background: #0c1510;
    margin-top: 2px;
}

.avatar-agent {
    border-color: rgba(62, 226, 128, 0.4);
    background: linear-gradient(160deg, rgba(62, 226, 128, 0.17), rgba(10, 18, 13, 0.92));
    box-shadow: 0 0 18px rgba(62, 226, 128, 0.09);
}

.avatar-user {
    border-color: rgba(242, 196, 94, 0.34);
    background: linear-gradient(160deg, rgba(242, 196, 94, 0.13), rgba(18, 14, 8, 0.92));
}

.bubble-wrap {
    display: flex;
    flex-direction: column;
    gap: 8px;
    max-width: min(78%, 680px);
    min-width: 0;
}

.turn-user .bubble-wrap {
    align-items: flex-end;
}

.bubble {
    padding: 12px 16px;
    border-radius: 16px;
    font-size: 0.98rem;
    line-height: 1.55;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

.agent-bubble {
    color: var(--text);
    background: #101b14;
    border: 1px solid rgba(62, 226, 128, 0.23);
    border-top-left-radius: 6px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.22);
}

.user-bubble {
    color: #f7f2e5;
    background: rgba(242, 196, 94, 0.11);
    border: 1px solid rgba(242, 196, 94, 0.28);
    border-top-right-radius: 6px;
}

.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}

.chip {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 9px;
    border-radius: 999px;
    font-family: 'Space Mono', 'Consolas', monospace;
    font-size: 0.67rem;
    letter-spacing: 0.01em;
    color: #a9d6ba;
    background: rgba(62, 226, 128, 0.07);
    border: 1px solid rgba(62, 226, 128, 0.17);
    white-space: nowrap;
}

.chip-gold {
    color: #f2d48f;
    background: rgba(242, 196, 94, 0.08);
    border-color: rgba(242, 196, 94, 0.2);
}

.chip-muted {
    color: #a4b9ac;
    background: rgba(160, 180, 165, 0.06);
    border-color: rgba(160, 180, 165, 0.17);
}

.chip-gemini {
    color: #86f7b3;
    background: rgba(62, 226, 128, 0.11);
    border-color: rgba(62, 226, 128, 0.32);
}

.ignored {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    margin: -4px 0 16px 50px;
    padding: 9px 13px;
    border-radius: 11px;
    border: 1px dashed rgba(160, 180, 165, 0.24);
    background: rgba(160, 180, 165, 0.045);
    color: var(--muted);
    font-size: 0.82rem;
    line-height: 1.5;
}

.ignored-icon {
    flex: 0 0 auto;
    opacity: 0.85;
}

/* ---------- mesaj girisi ---------- */
[data-testid="stBottom"] {
    background: linear-gradient(180deg, rgba(7, 11, 8, 0) 0%, rgba(7, 11, 8, 0.92) 36%);
}

[data-testid="stBottomBlockContainer"] {
    max-width: 1040px;
    padding-bottom: 1.15rem;
}

[data-testid="stChatInput"] {
    background: #0f1913;
    border: 1px solid rgba(62, 226, 128, 0.24);
    border-radius: 16px;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

[data-testid="stChatInput"]:focus-within {
    border-color: rgba(62, 226, 128, 0.62);
    box-shadow: 0 0 0 3px rgba(62, 226, 128, 0.1), 0 12px 32px rgba(0, 0, 0, 0.35);
}

[data-testid="stChatInput"] textarea {
    color: var(--text) !important;
    font-family: 'DM Sans', 'Segoe UI', sans-serif !important;
    font-size: 0.97rem !important;
    caret-color: var(--green);
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #7f9687 !important;
    opacity: 1;
}

[data-testid="stChatInput"] button {
    color: var(--green);
}

[data-testid="stChatInput"] button:hover {
    color: #7df5ae;
    background: rgba(62, 226, 128, 0.1);
}

@media (max-width: 720px) {
    .hero { padding: 20px; }
    .hero-avatar { width: 60px; height: 60px; flex-basis: 60px; font-size: 30px; border-radius: 17px; }
    .hero-main { gap: 14px; }
    .chat-panel { padding: 16px 14px 4px 14px; }
    .bubble-wrap { max-width: 84%; }
    .ignored { margin-left: 0; }
    .avatar { width: 32px; height: 32px; flex-basis: 32px; font-size: 17px; }
}
</style>
"""


# --------------------------------------------------------------------------- #
# Yardimcilar
# --------------------------------------------------------------------------- #
def outfit_short_name(outfit_id: str) -> str:
    """Katalogdaki uzun aciklamayi kirpip yalnizca kiyafet adini dondurur."""
    return OUTFIT_CATALOG.get(outfit_id, outfit_id).split(" (")[0]


def process_message(text: str) -> None:
    """Kullanici mesajini ajana iletir ve goruntulenecek tur listesine ekler."""
    cleaned = text.strip()
    if not cleaned:
        return
    agent: AgentSmith = st.session_state.agent
    result = agent.handle_chat(cleaned)
    st.session_state.turns.append(
        {
            "text": cleaned,
            "result": result,
            "engine": agent.last_engine if result is not None else None,
        }
    )


def reset_session() -> None:
    st.session_state.agent = AgentSmith(scene="lobby", player_name="Gezgin", stars=25)
    st.session_state.turns = []


def render_hero(agent: AgentSmith) -> str:
    if agent.is_awake:
        badge = '<span class="status-badge awake"><span class="state-dot"></span>Uyanık</span>'
    else:
        badge = '<span class="status-badge asleep"><span class="state-dot"></span>Uykuda</span>'
    return (
        '<div class="hero">'
        '<div class="hero-main">'
        f'<div class="hero-avatar">{ASSISTANT_AVATAR}</div>'
        '<div>'
        '<div class="hero-eyebrow">Sanal Alem Ajanı · Hürriyet Dünyası</div>'
        '<div class="hero-title">Agent Smith</div>'
        '<p class="hero-sub">Seninle dolaşan, kıyafet değiştiren, dans eden ve odadan odaya geçen yapay zekâ arkadaşın.</p>'
        '</div>'
        '</div>'
        f'{badge}'
        '</div>'
    )


def render_status_panel(agent: AgentSmith) -> str:
    if agent.is_awake:
        badge = '<span class="state-pill awake"><span class="state-dot"></span>Uyanık</span>'
    else:
        badge = '<span class="state-pill asleep"><span class="state-dot"></span>Pasif</span>'

    scene_icon = SCENE_ICONS.get(agent.scene, "📍")
    scene_label = html.escape(SCENE_CATALOG.get(agent.scene, agent.scene))
    outfit_icon = OUTFIT_ICONS.get(agent.outfit_id, "👕")
    outfit_label = html.escape(outfit_short_name(agent.outfit_id))
    behavior_icon = BEHAVIOR_ICONS.get(agent.behavior, "🚶")
    behavior_label = html.escape(BEHAVIOR_LABELS.get(agent.behavior, agent.behavior))
    player_name = html.escape(agent.player_name)

    return (
        '<div class="status-panel">'
        f'<div class="status-head"><span class="status-title">Ajan durumu</span>{badge}</div>'
        f'<div class="status-row"><span class="status-key">Konum</span><span class="status-val">{scene_icon} {scene_label}</span></div>'
        f'<div class="status-row"><span class="status-key">Kıyafet</span><span class="status-val">{outfit_icon} {outfit_label}</span></div>'
        f'<div class="status-row"><span class="status-key">Davranış</span><span class="status-val">{behavior_icon} {behavior_label}</span></div>'
        f'<div class="status-row"><span class="status-key">Oyuncu</span><span class="status-val">{USER_AVATAR} {player_name} · ⭐ {int(agent.stars)}</span></div>'
        '</div>'
    )


def render_engine_card() -> str:
    if HAS_GENAI and GEMINI_API_KEY:
        css_class = "online"
        name = "Gemini API"
        note = "Yanıtlar Gemini modeliyle üretiliyor. Bir hata olursa yerel motor devreye girer."
    elif GEMINI_API_KEY and not HAS_GENAI:
        css_class = "local"
        name = "Yerel Türkçe motor"
        note = "Anahtar tanımlı ancak google-genai paketi bulunamadı; yerel motor devrede."
    else:
        css_class = "local"
        name = "Yerel Türkçe motor"
        note = "Gemini anahtarı tanımlı değil. Yanıtlar kurallı yerel motorla üretiliyor."
    return (
        f'<div class="engine-card {css_class}">'
        '<div class="engine-cap">Cevap motoru</div>'
        f'<div class="engine-name"><span class="engine-dot"></span>{name}</div>'
        f'<div class="engine-note">{note}</div>'
        '</div>'
    )


def render_chips(result: dict, engine: str | None) -> str:
    chips: list[str] = []

    emote = result.get("emote")
    if emote:
        chips.append(f'<span class="chip chip-gold">{html.escape(str(emote))} İfade</span>')

    action = result.get("action")
    if action:
        label = ACTION_LABELS.get(action, action)
        chips.append(f'<span class="chip">🎯 Aksiyon · {html.escape(label)}</span>')

    outfit = result.get("outfitId")
    if outfit:
        icon = OUTFIT_ICONS.get(outfit, "👕")
        label = outfit_short_name(outfit)
        chips.append(f'<span class="chip">👕 Kıyafet · {icon} {html.escape(label)}</span>')

    scene = result.get("targetScene")
    if scene:
        icon = SCENE_ICONS.get(scene, "🚪")
        label = SCENE_CATALOG.get(scene, scene)
        chips.append(f'<span class="chip">🚪 Oda · {icon} {html.escape(label)}</span>')

    if engine in ENGINE_LABELS:
        engine_class = "chip-gemini" if engine == "gemini" else "chip-muted"
        chips.append(f'<span class="chip {engine_class}">{ENGINE_LABELS[engine]}</span>')

    return "".join(chips)


def render_turn(turn: dict) -> str:
    user_text = html.escape(turn["text"])
    parts = [
        '<div class="turn turn-user">'
        f'<div class="avatar avatar-user">{USER_AVATAR}</div>'
        f'<div class="bubble-wrap"><div class="bubble user-bubble">{user_text}</div></div>'
        '</div>'
    ]

    result = turn["result"]
    if result is None:
        parts.append(
            '<div class="ignored"><span class="ignored-icon">🔒</span>'
            '<span>Agent Smith şu an pasif, bu mesajı yok saydı. '
            'Uyandırmak için <span class="kbd">Smith</span>, <span class="kbd">Agent</span> '
            'veya <span class="kbd">Ajan</span> yaz.</span></div>'
        )
    else:
        reply = html.escape(str(result["reply"]))
        chips = render_chips(result, turn["engine"])
        parts.append(
            '<div class="turn turn-agent">'
            f'<div class="avatar avatar-agent">{ASSISTANT_AVATAR}</div>'
            f'<div class="bubble-wrap"><div class="bubble agent-bubble">{reply}</div>'
            f'<div class="chips">{chips}</div></div>'
            '</div>'
        )
    return "".join(parts)


def render_empty_state() -> str:
    return (
        '<div class="empty-panel">'
        f'<div class="empty-orb">{ASSISTANT_AVATAR}</div>'
        '<div class="empty-title">Agent Smith şu an uykuda</div>'
        '<p class="empty-text">Ona seslenince uyanır. <span class="kbd">Smith</span>, '
        '<span class="kbd">Agent</span> veya <span class="kbd">Ajan</span> yazarak başla. '
        'Uyandığında kıyafet değiştirebilir, dans edebilir ve odalar arasında gezebilir.</p>'
        '</div>'
    )


# --------------------------------------------------------------------------- #
# Oturum durumu
# --------------------------------------------------------------------------- #
if "agent" not in st.session_state:
    st.session_state.agent = AgentSmith(scene="lobby", player_name="Gezgin", stars=25)
if "turns" not in st.session_state:
    st.session_state.turns = []

st.markdown(CSS, unsafe_allow_html=True)

# --------------------------------------------------------------------------- #
# Kenar cubugu
# --------------------------------------------------------------------------- #
with st.sidebar:
    st.markdown(
        '<div class="side-brand">'
        f'<div class="side-brand-icon">{ASSISTANT_AVATAR}</div>'
        '<div><div class="side-brand-title">Agent Smith</div>'
        '<div class="side-brand-sub">AJAN KONTROL PANELİ</div></div>'
        '</div>',
        unsafe_allow_html=True,
    )

    current_agent: AgentSmith = st.session_state.agent
    st.markdown(render_status_panel(current_agent), unsafe_allow_html=True)
    st.markdown(render_engine_card(), unsafe_allow_html=True)

    if st.button("Yeni sohbet başlat", key="reset", type="primary", width="stretch"):
        reset_session()
        st.rerun()

    st.markdown('<div class="side-section">Hızlı komutlar</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-hint">Butona basmak, komutu yazıp göndermekle aynı.</div>', unsafe_allow_html=True)

    for button_key, command in QUICK_COMMANDS:
        if st.button(f"›  {command}", key=button_key, width="stretch"):
            process_message(command)
            st.rerun()

    with st.expander("Neler söyleyebilirim?"):
        st.markdown(
            "- **Uyandır:** `Smith`, `Agent`, `Ajan`\n"
            "- **Kıyafet:** `rockçı ol`, `smokin giy`, `yazlık moda geç`, `pembe giy`\n"
            "- **Aksiyon:** `dans et`, `el salla`, `beni takip et`, `burada dur`\n"
            "- **Oda değiştir:** `çarşıya gidelim`, `rock kulübüne git`\n"
            "- **Uyut:** `tamam`"
        )

# --------------------------------------------------------------------------- #
# Ana alan
# --------------------------------------------------------------------------- #
st.markdown(render_hero(st.session_state.agent), unsafe_allow_html=True)

turns: list[dict] = st.session_state.turns
if turns:
    body = "".join(render_turn(turn) for turn in turns)
    st.markdown(f'<div class="chat-panel">{body}</div>', unsafe_allow_html=True)
else:
    st.markdown(render_empty_state(), unsafe_allow_html=True)

prompt = st.chat_input("Agent Smith'e yaz…  örn. Smith", max_chars=500)
if prompt:
    process_message(str(prompt))
    st.rerun()