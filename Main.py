from __future__ import annotations
from pathlib import Path
from datetime import datetime
import pandas as pd
import streamlit as st

APP_TITLE = "CableCalc v1"
DATA_DIR = Path("data")
INDEX_XLSX = DATA_DIR / "project_index.xlsx"
INDEX_SHEET = "Projects"

# ------------------------------------------------------------
# Data utils
# ------------------------------------------------------------

def _ensure_data_dir():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

essential_cols = [
    "project_title", "project_number", "location", "document_number", "rev_no",
    "project_description", "project_notes", "created_on"
]

def _ensure_index_file():
    if not INDEX_XLSX.exists():
        _ensure_data_dir()
        df = pd.DataFrame(columns=essential_cols)
        with pd.ExcelWriter(INDEX_XLSX, engine="openpyxl") as xw:
            df.to_excel(xw, sheet_name=INDEX_SHEET, index=False)

def _load_index() -> pd.DataFrame:
    _ensure_index_file()
    return pd.read_excel(INDEX_XLSX, sheet_name=INDEX_SHEET)

def _save_index(df: pd.DataFrame) -> None:
    with pd.ExcelWriter(INDEX_XLSX, engine="openpyxl", mode="w") as xw:
        df.to_excel(xw, sheet_name=INDEX_SHEET, index=False)

def _get_project(df: pd.DataFrame, project_number: str) -> pd.Series | None:
    if not project_number:
        return None
    match = df[df["project_number"].astype(str) == str(project_number)]
    return None if match.empty else match.iloc[-1]

# ------------------------------------------------------------
# Layout & Nav
# ------------------------------------------------------------

st.set_page_config(page_title=APP_TITLE, layout="wide")
if "nav" not in st.session_state:
    st.session_state.nav = "Project Info"

PAGES = [
    "Project Info", "Load & System", "Installation & Environment",
    "Cable Selection", "Voltage Drop", "Earth Loop Impedance", "Results / Report"
]

st.sidebar.title("⚡ CableCalc")
st.session_state.nav = st.sidebar.radio("Navigation", PAGES, index=PAGES.index(st.session_state.nav))

# ------------------------------------------------------------
# Project Info Tab
# ------------------------------------------------------------

def page_project_info():
    st.title("📘 Project Information")
    st.caption("General project setup with only the common fields.")

    df = _load_index()

    with st.form("project_info_form", clear_on_submit=False):
        c1, c2, c3 = st.columns([1.2, 1.2, 1])
        with c1:
            project_title = st.text_input("Project Title", value="")
            document_number = st.text_input("Document Number", value="")
        with c2:
            project_number = st.text_input("Project Number (required)", value="")
            rev_no = st.text_input("Rev No", value="")
        with c3:
            location = st.text_input("Location", value="")

        st.markdown("---")
        project_description = st.text_area("Project Description", height=260)
        st.markdown("---")
        project_notes = st.text_area("Project Notes", height=220)

        f1, f2, f3, fspace, f4, f5, f6 = st.columns([1, 1, 1.2, 1, 1.1, 0.7, 0.7])
        with f1:
            create_new = st.form_submit_button("Create New Project")
        with f2:
            open_recent = st.form_submit_button("Open Recent…")
        with f3:
            save_update = st.form_submit_button("Update Save Project")
        with f4:
            search_text = st.text_input("", placeholder="Enter Project Number to Search")
        with f5:
            do_search = st.form_submit_button("Search Project")
        with f6:
            go_next = st.form_submit_button("Next")

    if create_new:
        st.experimental_rerun()

    if open_recent and not df.empty:
        row = df.sort_values("created_on").iloc[-1]
        _prefill_from_row(row)
        st.session_state["project_data"] = row.to_dict()
        st.success(f"Opened most recent project: {row['project_number']}")

    if do_search and search_text:
        row = _get_project(df, search_text)
        if row is not None:
            _prefill_from_row(row)
            st.session_state["project_data"] = row.to_dict()
            st.success(f"Loaded project {search_text}")
        else:
            st.warning(f"Project {search_text} not found.")

    if save_update:
        if not project_number.strip():
            st.error("Project Number is required.")
        else:
            new_row = {
                "project_title": project_title,
                "project_number": project_number,
                "location": location,
                "document_number": document_number,
                "rev_no": rev_no,
                "project_description": project_description,
                "project_notes": project_notes,
                "created_on": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
            mask = df["project_number"].astype(str) == str(project_number)
            df = df.loc[~mask]
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            _save_index(df)
            st.session_state["project_data"] = new_row
            st.success("Project saved.")

    if go_next:
        st.session_state.nav = "Load & System"
        st.experimental_rerun()

    if not df.empty:
        with st.expander("Show Project Index"):
            st.dataframe(df.sort_values("created_on"), use_container_width=True)

def _prefill_from_row(row: pd.Series):
    for key in essential_cols:
        st.session_state[key] = row.get(key, "")
    st.session_state["project_data"] = row.to_dict()

# ------------------------------------------------------------
# Load & System Tab
# ------------------------------------------------------------

def page_load_system():
    st.title("🔌 Load & System")

    project_data = st.session_state.get("project_data", {})
    if not project_data:
        st.warning("No project loaded. Please select one from the Project Info tab.")
        return

    with st.expander("📘 Project Summary", expanded=True):
        for label, key in [
            ("Title", "project_title"), ("Number", "project_number"),
            ("Location", "location"), ("Document No", "document_number"),
            ("Rev No", "rev_no")
        ]:
            st.markdown(f"**{label}:** {project_data.get(key, '')}")

    with st.form("calc_input_form"):
        st.subheader("🔢 Calculation Input Data")
        c1, c2, c3 = st.columns(3)
        with c1:
            from_desc = st.text_input("From Description")
            from_tag = st.text_input("From Tag No")
        with c2:
            circuit_id = st.text_input("Circuit ID No")
            to_desc = st.text_input("To Description")
        with c3:
            to_tag = st.text_input("To Tag No")
            cable_tag = st.text_input("Cable Tag No")

        st.subheader("⚙️ System Data")
        s1, s2, s3 = st.columns(3)
        with s1:
            phase = st.selectbox("Phase", ["1ph", "3ph"])
            power_kw = st.number_input("Power (kW)", min_value=0.0)
            equip_rating = st.number_input("Equipment Rating (%)", min_value=0.0, max_value=100.0, value=100.0)
        with s2:
            pf = st.number_input("Power Factor", min_value=0.0, max_value=1.0, value=0.9)
            efficiency = st.number_input("Efficiency (%)", min_value=0.0, max_value=100.0, value=90.0)
            start_pf = st.number_input("Starting PF", min_value=0.0, max_value=1.0, value=0.35)
        with s3:
            start_current_factor = st.number_input("Starting Current Factor", min_value=0.0, value=1.5)
            phase_voltage = st.number_input("Phase Voltage (V)", min_value=0.0)

        st.subheader("🛡️ Protection Data")
        p1, p2 = st.columns(2)
        with p1:
            protective_device = st.number_input("Protective Device (A)", min_value=0.0)
        with p2:
            overload_setting = st.number_input("Overload Setting (%)", min_value=0.0, max_value=100.0, value=100.0)

        st.markdown("---")
        f1, f2, f3, fspace, f4, f5 = st.columns([1, 1.2, 1.2, 0.5, 1, 1])
        with f1:
            new_calc = st.form_submit_button("New Calculation")
        with f2:
            save_calc = st.form_submit_button("Save/Update Calculation")
        with f3:
            search_calc = st.form_submit_button("Search Calculation")
        with
