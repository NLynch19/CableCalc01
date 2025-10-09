
"""
CableCalc v1 — Streamlit application scaffold with a Project Information front page
Author: ChatGPT for Neil

How to run locally:
  1) Create a virtual environment (optional)
  2) pip install -r requirements.txt   # requirements listed at bottom of this file
  3) streamlit run cablecalc_app.py

This single file is self‑contained. It will create a ./data folder and an Excel index file
for projects on first run.
"""

from __future__ import annotations
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Any

import pandas as pd
import streamlit as st

APP_TITLE = "CableCalc v1"
DATA_DIR = Path("data")
INDEX_XLSX = DATA_DIR / "project_index.xlsx"
INDEX_SHEET = "Projects"

# ------------------------------------------------------------
# Utilities
# ------------------------------------------------------------

def _ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def _ensure_index_file() -> None:
    """Create the project index Excel file if it doesn't exist."""
    if not INDEX_XLSX.exists():
        _ensure_data_dir()
        df = pd.DataFrame(
            columns=[
                "project_no",
                "project_name",
                "client",
                "location",
                "engineer",
                "calculation_no",
                "date",
                "voltage_level",
                "frequency_hz",
                "standards",
                "ambient_temp_degC",
                "soil_resistivity_ohm_m",
                "notes",
            ]
        )
        with pd.ExcelWriter(INDEX_XLSX, engine="openpyxl") as xw:
            df.to_excel(xw, sheet_name=INDEX_SHEET, index=False)


def _load_index() -> pd.DataFrame:
    _ensure_index_file()
    return pd.read_excel(INDEX_XLSX, sheet_name=INDEX_SHEET)


def _save_index(df: pd.DataFrame) -> None:
    with pd.ExcelWriter(INDEX_XLSX, engine="openpyxl", mode="w") as xw:
        df.to_excel(xw, sheet_name=INDEX_SHEET, index=False)


def _next_calc_no(df: pd.DataFrame, project_no: str) -> int:
    """Return next sequential calculation number for a project."""
    subset = df[df["project_no"].astype(str) == str(project_no)]
    if subset.empty:
        return 1
    return int(subset["calculation_no"].max()) + 1


# ------------------------------------------------------------
# Session state & Navigation
# ------------------------------------------------------------

if "nav" not in st.session_state:
    st.session_state.nav = "Project Info"

PAGES = [
    "Project Info",
    "Load & System",
    "Installation & Environment",
    "Cable Selection",
    "Voltage Drop",
    "Earth Loop Impedance",
    "Results / Report",
]

st.set_page_config(page_title=APP_TITLE, layout="wide")

# Sidebar brand + nav
st.sidebar.title("⚡ CableCalc")
st.session_state.nav = st.sidebar.radio("Navigation", PAGES, index=PAGES.index(st.session_state.nav))

# ------------------------------------------------------------
# Page: Project Info (Front Page)
# ------------------------------------------------------------

def page_project_info() -> None:
    st.title("📘 Project Information")
    st.caption("Front page for setting up project metadata and creating the first calculation entry.")

    df = _load_index()

    # Left/Right layout for a clean aesthetic
    col1, col2, col3 = st.columns([1.2, 1.2, 1])

    with st.form("project_info_form", clear_on_submit=False):
        with col1:
            project_no = st.text_input("Project No", value="PRJ-0001")
            project_name = st.text_input("Project Name", value="New Cable Study")
            client = st.text_input("Client", value="BOC")
            location = st.text_input("Location", value="Basra")

        with col2:
            engineer = st.text_input("Engineer", value="Neil Lynch")
            date_str = st.date_input("Date", value=datetime.today()).strftime("%Y-%m-%d")
            voltage_level = st.selectbox("Voltage Level", ["400V", "3.3kV", "6.6kV", "11kV", "33kV"], index=3)
            frequency_hz = st.number_input("Frequency (Hz)", value=50, step=1)

        with col3:
            standards = st.multiselect(
                "Standards",
                [
                    "IEC 60364",
                    "IEC 60502-1",
                    "IEC 60502-2",
                    "BS 7671",
                    "IEC 62271-200",
                ],
                default=["IEC 60502-1", "BS 7671"],
            )
            ambient_temp_degC = st.number_input("Ambient Temp (°C)", value=40, step=1)
            soil_resistivity_ohm_m = st.number_input("Soil Resistivity (Ω·m)", value=1.2, step=0.1, format="%0.1f")

        notes = st.text_area("Notes", height=100, value="Initial setup for cable sizing calculations.")

        # Show next calculation number (auto)
        suggested_calc_no = _next_calc_no(df, project_no)
        st.info(f"Next calculation number will be: {suggested_calc_no}")

        left, right = st.columns([1, 1])
        with left:
            submitted = st.form_submit_button("💾 Save / Update Project Entry")
        with right:
            show_table = st.form_submit_button("📄 Show Project Index")

    if submitted:
        new_row = {
            "project_no": project_no,
            "project_name": project_name,
            "client": client,
            "location": location,
            "engineer": engineer,
            "calculation_no": suggested_calc_no,
            "date": date_str,
            "voltage_level": voltage_level,
            "frequency_hz": frequency_hz,
            "standards": ", ".join(standards),
            "ambient_temp_degC": ambient_temp_degC,
            "soil_resistivity_ohm_m": soil_resistivity_ohm_m,
            "notes": notes,
        }

        # Upsert logic (unique by project_no + calculation_no)
        mask = (df["project_no"].astype(str) == str(project_no)) & (df["calculation_no"] == suggested_calc_no)
        if mask.any():
            df.loc[mask, :] = new_row
        else:
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

        _save_index(df)
        st.success("Project information saved.")

    if show_table:
        st.subheader("Project Index")
        st.dataframe(df, use_container_width=True)

    st.divider()
    st.caption("Tip: use the sidebar to move to the next pages when you're ready to start calculations.")


# ------------------------------------------------------------
# Placeholder pages
# ------------------------------------------------------------

def page_load_system():
    st.title("🔌 Load & System")
    st.info("Placeholder — define system parameters, short‑circuit levels, and load profile here.")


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
# Router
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

page_map[st.session_state.nav]()

# ------------------------------------------------------------
# Inline requirements (copy to requirements.txt if you split files)
# ------------------------------------------------------------
# streamlit>=1.36
# pandas>=2.0
# openpyxl>=3.1
