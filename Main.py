from __future__ import annotations
from pathlib import Path
import streamlit as st

# Modular imports
from project_info import page_project_info
from Load_System import page_load_system

# ------------------------------------------------------------
# App Config
# ------------------------------------------------------------

APP_TITLE = "CableCalc v1"
st.set_page_config(page_title=APP_TITLE, layout="wide")

# ------------------------------------------------------------
# Navigation Setup
# ------------------------------------------------------------

if "nav" not in st.session_state:
    st.session_state.nav = "Project Info"

PAGES = [
    "Project Info", "Load & System", "Installation & Environment",
    "Cable Selection", "Voltage Drop", "Earth Loop Impedance", "Results / Report"
]

st.sidebar.title("⚡ CableCalc")
st.session_state.nav = st.sidebar.radio("Navigation", PAGES, index=PAGES.index(st.session_state.nav))

# ------------------------------------------------------------
# Placeholder Tabs (to be modularized later)
# ------------------------------------------------------------

def page_install_env():
    st.title("🌡️ Installation & Environment")
    st.info("Placeholder — installation method, grouping, ambient, soil, and derating factors.")

def page_cable_selection():
    st.title("🧮 Cable Selection")
    st.info("Placeholder — choose cable type, cross‑section, insulation, and check Iz ≥ Ib.")

def page_voltage_drop():
    st.title("📉 Voltage Drop")
    st.info("Placeholder — compute ΔV for run length, cosφ, conductor resistances/reactances.")

def page_eli():
    st.title("🛡️ Earth Loop Impedance")
    st.info("Placeholder — calculate Zs and verify disconnection times vs protective devices.")

def page_results():
    st.title("📑 Results / Report")
    st.info("Placeholder — compile a one‑click report and export to Excel/Word.")

# ------------------------------------------------------------
# Page Router
# ------------------------------------------------------------

page_map = {
    "Project Info": page_project_info,
    "Load & System": page_load_system,
    "Installation & Environment": page_install_env,
    "Cable Selection": page_cable_selection,
    "Voltage Drop": page_voltage_drop,
    "Earth Loop Impedance": page_eli,
    "Results / Report": page_results,
}

# Render selected page
page_map[st.session_state.nav]()
