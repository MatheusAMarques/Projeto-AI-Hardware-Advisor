import streamlit as st
import re

st.set_page_config(
    page_title="AI Hardware Advisor",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# VALIDAÇÕES
# ----------------------------------------------------------------------------
def validar_email(email):
    # r define o REGEX -> se torna uma raw string
    padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(padrao, email) is not None


def validar_senha(senha):
    # A senha deve ter pelo menos 8 caracteres, incluindo letras maiúsculas,
    # minúsculas, números e caracteres especiais
    padrao = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
    return re.match(padrao, senha) is not None


# ----------------------------------------------------------------------------
# ESTADO DE NAVEGAÇÃO
# ----------------------------------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "login"  # "login" ou "signup"

# ----------------------------------------------------------------------------
# ESTILO
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'JetBrains Mono', monospace;
        }

        .stApp {
            background-color: #080B12;
        }

        #MainMenu, header, footer {visibility: hidden;}

        .block-container {
            padding-top: 0.4rem;
            padding-bottom: 0.2rem;
            max-width: 560px;
        }

        /* ---- moldura externa ---- */
        div[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-outer_frame) {
            border: 1px solid #252D3A !important;
            border-radius: 8px !important;
            background: #111722;
            position: relative;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-outer_frame)::before,
        div[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-outer_frame)::after {
            content: "";
            position: absolute;
            top: 6px;
            bottom: 6px;
            width: 0;
            border-left: 1px dashed;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-outer_frame)::before {
            right: -8px;
            border-color: #7C5CFF;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-outer_frame)::after {
            right: -11px;
            border-color: #4F8CFF;
        }

        /* ---- card interno ---- */
        div[data-testid="stVerticalBlockBorderWrapper"]:has(div.st-key-inner_card) {
            border: 1px dashed #252D3A !important;
            border-radius: 6px !important;
            background: #0D131D;
        }

        .brand { text-align: center; margin-bottom: 0px; }
        .brand-title {
            color: #F5F7FA;
            font-size: 17px;
            font-weight: 700;
            letter-spacing: 1px;
        }
        .brand-title .bolt { color: #7C5CFF; }
        .brand-sub {
            color: #8B95A5;
            font-size: 15px;
            letter-spacing: 0.5px;
            margin-top: -2px;
        }
        .tagline {
            text-align: center;
            color: #8B95A5;
            font-size: 13px;
            margin: 4px 0 8px 0;
        }

        .welcome-title {
            text-align: center;
            color: #F5F7FA;
            font-size: 16px;
            font-weight: 700;
            margin-bottom: 2px;
        }
        .welcome-sub {
            text-align: center;
            color: #8B95A5;
            font-size: 12.5px;
            line-height: 1.4;
            margin-bottom: 4px;
        }

        .field-label {
            color: #F5F7FA;
            font-size: 12px;
            margin-bottom: 2px;
            margin-top: 3px;
        }

        div[data-testid="stTextInput"] input {
            background-color: #111722 !important;
            border: 1px solid #252D3A !important;
            border-radius: 4px !important;
            color: #F5F7FA !important;
            font-family: 'JetBrains Mono', monospace !important;
            font-size: 13px !important;
            padding: 5px 10px !important;
        }
        div[data-testid="stTextInput"] input::placeholder { color: #8B95A5 !important; }
        div[data-testid="stTextInput"] input:focus {
            border-color: #7C5CFF !important;
            box-shadow: 0 0 0 1px #7C5CFF33 !important;
        }
        div[data-testid="stTextInput"] label { display: none; }

        div[data-testid="stCheckbox"] label p {
            color: #8B95A5 !important;
            font-size: 12px !important;
        }
        div[data-testid="stCheckbox"] { margin-top: 2px; }

        div[data-testid="stFormSubmitButton"] button {
            width: 120%;
            background: linear-gradient(90deg, #4F8CFF, #7C5CFF) !important;
            border: 1px solid #7C5CFF !important;
            border-radius: 4px !important;
            color: #F5F7FA !important;
            font-family: 'JetBrains Mono', monospace !important;
            font-size: 13px !important;
            font-weight: 600;
            letter-spacing: 1px;
            padding: 6px 0 !important;
            margin-top: 4px !important;
            transition: all 0.15s ease-in-out;
        }
        div[data-testid="stFormSubmitButton"] button:hover {
            filter: brightness(1.15);
            border-color: #4F8CFF !important;
        }

        .divider-row {
            display: flex;
            align-items: center;
            text-align: center;
            color: #8B95A5;
            font-size: 11px;
            margin: 6px 0 2px 0;
        }
        .divider-row::before, .divider-row::after {
            content: "";
            flex: 1;
            border-bottom: 1px solid #252D3A;
        }
        .divider-row span { padding: 0 12px; }

        .signup-text {
            text-align: center;
            color: #8B95A5;
            font-size: 12.5px;
            margin-top: 0px;
        }

        /* ---- botão "link" (Criar conta / Entrar / Esqueci minha senha) ---- */
        div[data-testid="stButton"] button {
            background: transparent !important;
            border: none !important;
            color: #7C5CFF !important;
            font-family: 'JetBrains Mono', monospace !important;
            font-size: 12.5px !important;
            font-weight: 600 !important;
            padding: 2px 0 !important;
            width: 120%;
        }
        div[data-testid="stButton"] button:hover {
            text-decoration: underline;
            color: #4F8CFF !important;
        }
        div[data-testid="stButton"] button p { margin: 0; }

        div[data-testid="stCaptionContainer"] {
            margin-top: -6px !important;
            margin-bottom: -6px !important;
            line-height: 1.3 !important;
        }

        .footer-note {
            text-align: center;
            color: #8B95A5;
            font-size: 11px;
            margin-top: 4px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def brand_header(tagline_text: str):
    st.markdown(
        f"""
        <div class="brand">
            <div class="brand-title"><span class="bolt">⚡</span> AI HARDWARE</div>
            <div class="brand-sub">ADVISOR</div>
        </div>
        <div class="tagline">{tagline_text}</div>
        """,
        unsafe_allow_html=True,
    )


# ----------------------------------------------------------------------------
# TELA DE LOGIN
# ----------------------------------------------------------------------------
def render_login():
    with st.container(border=True, key="outer_frame"):
        brand_header("Hardware inteligente para IA")

        with st.container(border=True, key="inner_card"):
            st.markdown(
                """
                <div class="welcome-title">Bem-vindo de volta</div>
                <div class="welcome-sub">Acesse sua conta para<br>continuar suas configurações</div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("login_form", clear_on_submit=False, border=False):
                st.markdown('<div class="field-label">E-mail</div>', unsafe_allow_html=True)
                email = st.text_input("E-mail", placeholder="seu@email.com", label_visibility="collapsed")

                st.markdown('<div class="field-label">Senha</div>', unsafe_allow_html=True)
                senha = st.text_input("Senha", type="password", placeholder="••••••••••••", label_visibility="collapsed")

                submitted = st.form_submit_button("ENTRAR  →")

                # Validação do formulário
                if submitted:
                    if not (email and senha):
                        st.error("Preencha e-mail e senha.")
                    elif not validar_email(email):
                        st.error("Digite um e-mail válido.")
                    else:
                        st.success("Login enviado!")

            if st.button("Esqueci minha senha", key="forgot_password"):
                st.info("")

            st.markdown('<div class="divider-row"><span>ou</span></div>', unsafe_allow_html=True)

            st.markdown('<div class="signup-text">Ainda não possui uma conta?</div>', unsafe_allow_html=True)
            if st.button("Criar conta", key="go_to_signup"):
                st.session_state.page = "signup"
                st.rerun()

        st.markdown('<div class="footer-note">© 2026 AI Hardware Advisor</div>', unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# TELA DE CADASTRO
# ----------------------------------------------------------------------------
def render_signup():
    with st.container(border=True, key="outer_frame"):
        brand_header("Hardware inteligente para IA")

        with st.container(border=True, key="inner_card"):
            st.markdown(
                """
                <div class="welcome-title">Crie sua conta</div>
                <div class="welcome-sub">Preencha os dados abaixo para<br>começar a usar a plataforma</div>
                """,
                unsafe_allow_html=True,
            )

            with st.form("signup_form", clear_on_submit=False, border=False):
                st.markdown('<div class="field-label">Nome completo</div>', unsafe_allow_html=True)
                nome = st.text_input("Nome completo", placeholder="Seu nome completo", label_visibility="collapsed")

                st.markdown('<div class="field-label">E-mail</div>', unsafe_allow_html=True)
                email = st.text_input("E-mail", placeholder="seu@email.com", label_visibility="collapsed")

                st.markdown('<div class="field-label">Senha</div>', unsafe_allow_html=True)
                senha = st.text_input("Senha", type="password", placeholder="••••••••••••", label_visibility="collapsed")
                if senha and not validar_senha(senha):
                    st.caption("⚠️ Mínimo 8 caracteres, com maiúscula, minúscula, número e símbolo (@$!%*?&).")

                st.markdown('<div class="field-label">Confirmar senha</div>', unsafe_allow_html=True)
                confirmar_senha = st.text_input("Confirmar senha", type="password", placeholder="••••••••••••", label_visibility="collapsed")

                aceite = st.checkbox("Concordo com os Termos de Uso e a Política de Privacidade")

                submitted = st.form_submit_button("CRIAR CONTA  →")

                if submitted:
                    if not (nome and email and senha and confirmar_senha):
                        st.error("Preencha todos os campos.")
                    elif not validar_email(email):
                        st.error("Digite um e-mail válido.")
                    elif not validar_senha(senha):
                        st.error("A senha deve ter 8+ caracteres, com maiúscula, minúscula, número e caractere especial.")
                    elif senha != confirmar_senha:
                        st.error("As senhas não coincidem.")
                    elif not aceite:
                        st.error("Você precisa aceitar os termos para continuar.")
                    else:
                        st.success("Conta criada!")

            st.markdown('<div class="divider-row"><span>ou</span></div>', unsafe_allow_html=True)

            st.markdown('<div class="signup-text">Já possui uma conta?</div>', unsafe_allow_html=True)
            if st.button("Entrar", key="go_to_login"):
                st.session_state.page = "login"
                st.rerun()

        st.markdown('<div class="footer-note">© 2026 AI Hardware Advisor</div>', unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# ROTEAMENTO
# ----------------------------------------------------------------------------
if st.session_state.page == "login":
    render_login()
else:
    render_signup()