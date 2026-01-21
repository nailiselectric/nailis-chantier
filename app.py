import streamlit as st
import streamlit.components.v1 as components

# On colle votre code HTML ici
html_code = """
<!DOCTYPE html>
... (Copiez tout votre code HTML ici) ...
</html>
"""

# On l'affiche dans l'application
components.html(html_code, height=900, scrolling=True)