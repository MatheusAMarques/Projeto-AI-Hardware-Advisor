import streamlit as st

st.set_page_config(
    page_title="AI Hardware Advisor",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- CSS GLOBAL ----------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0b0f17;
    font-family: 'JetBrains Mono', monospace;
}

/* Esconde o menu/rodapé padrão do Streamlit para visual mais limpo */
#MainMenu, footer {
    visibility: hidden;
}

/* Header customizado */
[data-testid="stHeader"] {
    background-color: transparent;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}

[data-testid="stAppViewContainer"] {
    animation: fadeIn 0.7s ease-out forwards;
}

/* Navbar */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 18px 40px;
    border-bottom: 1px solid #1e293b;
    opacity: 0;
    animation: fadeIn 0.6s ease-out forwards;
}

.navbar .brand {
    color: #ffffff;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 2px;
}

.navbar .brand span {
    color: #2dd4bf;
}

/* Botões de navegação disfarçados de link */
div[data-testid="column"] .stButton button {
    background: transparent;
    border: none;
    color: #94a3b8;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    letter-spacing: 1px;
    padding: 6px 14px;
    transition: color 0.2s ease;
}

div[data-testid="column"] .stButton button:hover {
    color: #2dd4bf;
    background: transparent;
    border: none;
}

div[data-testid="column"] .stButton button:focus {
    box-shadow: none;
}

/* Hero */
.hero {
    text-align: center;
    padding: 100px 20px 60px 20px;
    opacity: 0;
    animation: fadeIn 0.9s ease-out forwards;
    animation-delay: 0.15s;
}

.hero .tag {
    display: inline-block;
    color: #2dd4bf;
    font-size: 12px;
    letter-spacing: 3px;
    border: 1px solid #1e3a3a;
    background: rgba(45, 212, 191, 0.06);
    padding: 6px 16px;
    border-radius: 20px;
    margin-bottom: 24px;
}

.hero h1 {
    color: #ffffff;
    font-size: 46px;
    letter-spacing: 3px;
    margin: 0;
    font-weight: 700;
}

.hero h1 .bolt {
    color: #f59e0b;
}

.hero p {
    color: #64748b;
    font-size: 15px;
    margin-top: 18px;
    letter-spacing: 0.5px;
}

/* Cards de recurso abaixo do hero */
.feature-row {
    display: flex;
    justify-content: center;
    gap: 24px;
    margin-top: 50px;
    opacity: 0;
    animation: fadeIn 1s ease-out forwards;
    animation-delay: 0.3s;
    flex-wrap: wrap;
}

.feature-card {
    background: #10151f;
    border: 1px solid #1e293b;
    border-radius: 10px;
    padding: 24px 28px;
    width: 220px;
    text-align: left;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

.feature-card:hover {
    border-color: #2dd4bf;
    transform: translateY(-3px);
}

.feature-card .icon {
    font-size: 22px;
    margin-bottom: 12px;
}

.feature-card .title {
    color: #ffffff;
    font-size: 13px;
    letter-spacing: 1px;
    font-weight: 700;
    margin-bottom: 6px;
}

.feature-card .desc {
    color: #64748b;
    font-size: 12px;
    line-height: 1.5;
}

</style>
""", unsafe_allow_html=True)

# ---------- NAVBAR ----------
nav_left, nav_right = st.columns([3, 2])

with nav_left:
    st.markdown('<div class="navbar"><div class="brand">⚡ AI HARDWARE <span>ADVISOR</span></div></div>', unsafe_allow_html=True)

with nav_right:
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("HOME", key="nav_home"):
            st.session_state.pagina = "home"
    with c2:
        if st.button("MEUS ITENS", key="nav_itens"):
            st.session_state.pagina = "itens"
    with c3:
        if st.button("DASHBOARD", key="nav_dashboard"):
            st.session_state.pagina = "dashboard"
            with open("index.py", "r", encoding="utf-8") as f:
                dashboard_html = f.read()

    with c4:
        if st.button("👤", key="nav_conta"):
            st.session_state.pagina = "conta"

# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="tag">MONITORAMENTO INTELIGENTE DE HARDWARE</div>
    <h1><span class="bolt">⚡</span> AI HARDWARE ADVISOR</h1>
    <p>Diagnóstico completo do seu computador com recomendações baseadas em IA</p>
</div>
""", unsafe_allow_html=True)

# ---------- FEATURE CARDS ----------
st.markdown("""
<div class="feature-row">
    <div class="feature-card">
        <div class="icon">🖥️</div>
        <div class="title">CPU & RAM</div>
        <div class="desc">Uso em tempo real, frequência e núcleos disponíveis.</div>
    </div>
    <div class="feature-card">
        <div class="icon">💾</div>
        <div class="title">ARMAZENAMENTO</div>
        <div class="desc">Espaço livre, usado e total do disco principal.</div>
    </div>
    <div class="feature-card">
        <div class="icon">🎮</div>
        <div class="title">GPU</div>
        <div class="desc">Modelo detectado automaticamente e utilização.</div>
    </div>
    <div class="feature-card">
        <div class="icon">🤖</div>
        <div class="title">IA ADVISOR</div>
        <div class="desc">Recomendações personalizadas de upgrade.</div>
    </div>
</div>
""", unsafe_allow_html=True)

