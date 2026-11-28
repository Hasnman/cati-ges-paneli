"""Çatı GES Uyum Paneli: index.html'deki etkileşimli paneli Streamlit içinde gösterir."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Çatı GES Uyum Paneli", layout="wide", initial_sidebar_state="collapsed")

# Streamlit'in kendi kenar boşluklarını ve üst çubuğunu gizle; panel tam genişlikte görünsün.
st.markdown(
    """
    <style>
      .block-container { padding: 0 !important; max-width: 100% !important; }
      header[data-testid="stHeader"] { display: none; }
      footer { visibility: hidden; }
      div[data-testid="stVerticalBlock"] { gap: 0 !important; }
      div[data-testid="stElementContainer"]:has(style) { display: none; }
      iframe { display: block; }
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1800, scrolling=True)
