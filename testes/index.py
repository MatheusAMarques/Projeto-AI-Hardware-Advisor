import streamlit as st
import streamlit.components.v1 as components

def carregar_dashboard():
    with open("templates/dashboard.html", "r", encoding="utf-8") as f:
        html = f.read()
    with open("static/style.css", "r", encoding="utf-8") as f:
        css = f.read()
    with open("static/script.js", "r", encoding="utf-8") as f:
        js = f.read()

    # Remove as tags Jinja de url_for e injeta CSS/JS direto no HTML
    html = html.replace(
        '<link rel="stylesheet" href="{{ url_for(\'static\', filename=\'style.css\') }}">',
        f'<style>{css}</style>'
    )
    html = html.replace(
        '<script src="{{ url_for(\'static\', filename=\'script.js\') }}"></script>',
        f'<script>{js}</script>'
    )

    components.html(html, height=900, scrolling=True)

if st.session_state.get("pagina") == "dashboard":
    carregar_dashboard()