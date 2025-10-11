import streamlit as st

def page_load_system():
    st.title("🔌 Load & System")

    # Retrieve project info from session_state
    project_data = st.session_state.get("project_data", {})
    if not project_data:
        st.warning("No project loaded. Please select one from the Project Info tab.")
        return

    # Display project summary (read-only)
    with st.expander("📘 Project Summary", expanded=True):
        for label, key in [
            ("Title", "project_title"),
            ("Number", "project_number"),
            ("Location", "location"),
            ("Document No", "document_number"),
            ("Rev No", "rev_no")
        ]:
            st.markdown(f"**{label}:** {project_data.get(key, '')}")

    # Calculation form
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
        with f4:
            prev_btn = st.form_submit_button("Prev")
        with f5:
            next_btn = st.form_submit_button("Next")

    # Button logic
    if new_calc:
        st.info("New calculation started (logic to be added).")
    if save_calc:
        st.success("Calculation saved (logic to be added).")
    if search_calc:
        st.info("Search logic not implemented yet.")
    if prev_btn:
        st.session_state.nav = "Project Info"
        st.experimental_rerun()
    if next_btn:
        st.session_state.nav = "Installation & Environment"
        st.experimental_rerun()
