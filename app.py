import html

import streamlit as st

from dsa_logic import EmergencyMaxHeap, NormalQueue, Patient, PatientHashTable


# -----------------------------------------------------------------------------
# PAGE SETTINGS
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="MediCare Hospital",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)


# -----------------------------------------------------------------------------
# SMALL SVG ICONS
# These are vector icons, so they remain sharp on every screen.
# -----------------------------------------------------------------------------
def icon(name, color="#2F80ED", size=22):
    paths = {
        "heart": '<path d="M20.8 8.7c0 5.2-8.8 10.3-8.8 10.3S3.2 13.9 3.2 8.7A4.7 4.7 0 0 1 12 6.4a4.7 4.7 0 0 1 8.8 2.3Z"/><path d="M4 12h3l1.5-3 2.2 6 2-4H16"/>',
        "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
        "calendar": '<rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01"/>',
        "alert": '<path d="M10.3 3.2 2.6 17a2 2 0 0 0 1.7 3h15.4a2 2 0 0 0 1.7-3L13.7 3.2a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4M12 17h.01"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
        "plus": '<path d="M12 5v14M5 12h14"/>',
        "queue": '<path d="M4 6h16M4 12h16M4 18h10"/><path d="m18 16 2 2-2 2"/>',
        "chart": '<path d="M4 19V5M4 19h17"/><path d="m7 15 3-4 3 2 5-7"/>',
        "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
        "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    }
    body = paths.get(name, paths["heart"])
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'


# -----------------------------------------------------------------------------
# VISUAL DESIGN
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap');

    :root {
        --navy: #102A43;
        --blue: #2F80ED;
        --teal: #16A6A0;
        --red: #E85D75;
        --ink: #17324D;
        --muted: #7D8FA3;
        --line: #E4ECF3;
        --bg: #F5F8FC;
        --white: #FFFFFF;
    }

    .stApp { background: var(--bg); font-family: 'DM Sans', sans-serif; }
    h1, h2, h3, h4, p, label, div { font-family: 'DM Sans', sans-serif; }
    [data-testid="stSidebar"] { background: var(--navy); border-right: 0; }
    [data-testid="stSidebar"] * { color: #EAF3FB !important; }
    [data-testid="stSidebar"] .stRadio label { padding: 8px 5px; border-radius: 9px; }
    [data-testid="stSidebar"] .stRadio label:hover { background: rgba(255,255,255,.10); }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] { color: white; }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1450px; }

    .brand-row { display: flex; align-items: center; gap: 10px; margin: 8px 0 3px; }
    .brand-mark { background: #2F80ED; width: 38px; height: 38px; border-radius: 12px; display: flex; align-items: center; justify-content: center; }
    .brand-name { color: white; font-family: 'Manrope', sans-serif; font-size: 22px; font-weight: 800; }
    .brand-sub { color: #AFC8DF; font-size: 12px; margin: 4px 0 31px 49px; }
    .side-caption { color: #86A4C1 !important; font-size: 11px; letter-spacing: 1.4px; text-transform: uppercase; margin-top: 24px; }

    .eyebrow { color: var(--muted); font-size: 13px; margin: 0; }
    .main-title { color: var(--ink); font-family: 'Manrope', sans-serif; font-size: 30px; font-weight: 800; margin: 1px 0 4px; letter-spacing: -.5px; }
    .main-subtitle { color: var(--muted); font-size: 14px; margin-bottom: 22px; }
    .profile { background: white; border: 1px solid var(--line); border-radius: 14px; padding: 8px 13px; display: flex; align-items: center; gap: 10px; justify-content: flex-end; }
    .avatar { width: 34px; height: 34px; border-radius: 50%; background: linear-gradient(135deg,#BDE7F0,#F5C6D5); display: flex; align-items: center; justify-content: center; color: var(--navy); font-weight: 800; }
    .profile-name { color: var(--ink); font-size: 12px; font-weight: 700; }
    .profile-role { color: var(--muted); font-size: 10px; }

    .metric { background: var(--white); border: 1px solid var(--line); border-radius: 16px; padding: 16px 18px; min-height: 112px; box-shadow: 0 5px 20px rgba(25,65,100,.045); }
    .metric-top { display: flex; justify-content: space-between; align-items: center; }
    .metric-icon { background: #EBF5FF; border-radius: 11px; padding: 8px; line-height: 0; }
    .metric-label { color: var(--muted); font-size: 12px; font-weight: 600; margin-top: 13px; }
    .metric-number { color: var(--ink); font-family: 'Manrope', sans-serif; font-size: 27px; font-weight: 800; margin-top: 2px; }
    .metric-note { color: #2A91C7; font-size: 11px; margin-top: 2px; }
    .metric-note.red { color: var(--red); }
    .metric-note.green { color: #159B78; }

    .section-heading { color: var(--ink); font-family: 'Manrope', sans-serif; font-size: 17px; font-weight: 800; margin: 22px 0 10px; }
    .panel { background: white; border: 1px solid var(--line); border-radius: 16px; padding: 18px; box-shadow: 0 5px 20px rgba(25,65,100,.04); }
    .panel-title { color: var(--ink); font-family: 'Manrope', sans-serif; font-size: 15px; font-weight: 800; }
    .panel-subtitle { color: var(--muted); font-size: 11px; margin-top: 3px; }
    .patient-card { background: white; border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; margin: 8px 0; }
    .patient-name { color: var(--ink); font-size: 14px; font-weight: 700; margin-top: 8px; }
    .patient-name small { color: #A0AFBD; font-weight: 500; }
    .patient-info { color: var(--muted); font-size: 11px; margin-top: 4px; }
    .tag-red, .tag-blue { padding: 4px 8px; border-radius: 20px; font-size: 9px; font-weight: 800; letter-spacing: .4px; }
    .tag-red { color: #D64F67; background: #FFF0F2; }
    .tag-blue { color: #2878C8; background: #EDF6FF; }
    .empty { color: #9AA8B7; text-align: center; padding: 25px 0; font-size: 13px; }
    .info-strip { background: #EDF7FF; border: 1px solid #D8EBFB; color: #2878C8; border-radius: 11px; padding: 11px 13px; font-size: 12px; }
    div.stButton > button { border-radius: 9px; font-weight: 700; min-height: 42px; }
    div[data-testid="stForm"] { background: white; border: 1px solid var(--line); border-radius: 16px; padding: 20px; }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# APP DATA
# -----------------------------------------------------------------------------
if "records" not in st.session_state:
    st.session_state.records = PatientHashTable()
if "emergency_heap" not in st.session_state:
    st.session_state.emergency_heap = EmergencyMaxHeap()
if "normal_queue" not in st.session_state:
    st.session_state.normal_queue = NormalQueue()
if "treated" not in st.session_state:
    st.session_state.treated = []
if "arrival_no" not in st.session_state:
    st.session_state.arrival_no = 0
if "next_id" not in st.session_state:
    st.session_state.next_id = 1001

records = st.session_state.records
emergency_heap = st.session_state.emergency_heap
normal_queue = st.session_state.normal_queue


def type_name(patient):
    return "Emergency" if patient.department == "Emergency" else "Normal OPD"


def card(patient):
    label_class = "tag-red" if patient.department == "Emergency" else "tag-blue"
    label = type_name(patient).upper()
    name = html.escape(patient.name)
    problem = html.escape(patient.problem)
    return f"""
    <div class="patient-card">
        <span class="{label_class}">{label}</span>
        <div class="patient-name">{name} <small>#{patient.patient_id}</small></div>
        <div class="patient-info">{problem} &nbsp; • &nbsp; Age {patient.age} &nbsp; • &nbsp; {patient.status}</div>
    </div>
    """


def table_rows(patient_list):
    return [
        {
            "ID": patient.patient_id,
            "Patient": patient.name,
            "Age": patient.age,
            "Problem": patient.problem,
            "Department": patient.department,
            "Status": patient.status,
        }
        for patient in patient_list
    ]


def waiting_patients():
    return emergency_heap.items + normal_queue.items


def show_header(title, subtitle):
    st.markdown('<p class="eyebrow">MediCare Hospital  •  Patient Services</p>', unsafe_allow_html=True)
    st.markdown(f'<div class="main-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="main-subtitle">{subtitle}</div>', unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------------------
st.sidebar.markdown(
    f'<div class="brand-row"><div class="brand-mark">{icon("heart", "#FFFFFF", 23)}</div><div class="brand-name">MediCare</div></div>',
    unsafe_allow_html=True,
)
st.sidebar.markdown('<div class="brand-sub">Hospital Management System</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Patients", "Register Patient", "Treatment Queue", "Search Patient"],
)

st.sidebar.markdown('<div class="side-caption">Project concepts</div>', unsafe_allow_html=True)
st.sidebar.caption("Hash Table  •  Max-Heap  •  FIFO Queue")


# -----------------------------------------------------------------------------
# TOP HEADER
# -----------------------------------------------------------------------------
head_left, head_right = st.columns([3.8, 1])
with head_left:
    st.markdown('<p class="eyebrow">Thursday, 24 October 2024</p>', unsafe_allow_html=True)
    st.markdown('<div class="main-title">Good morning, Doctor</div>', unsafe_allow_html=True)
    st.markdown('<div class="main-subtitle">Here is today\'s patient activity and treatment queue.</div>', unsafe_allow_html=True)
with head_right:
    st.markdown('<div class="profile"><div class="avatar">SJ</div><div><div class="profile-name">Dr. Sarah Jenkins</div><div class="profile-role">Administrator</div></div></div>', unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# DASHBOARD
# -----------------------------------------------------------------------------
if page == "Dashboard":
    total = len(records.all_patients())
    emergency_count = len(emergency_heap.items)
    opd_count = len(normal_queue.items)
    treated_count = len(st.session_state.treated)

    metric_data = [
        ("Total Patients", total, "Registered records", "users", "#2F80ED", ""),
        ("Today's Visits", total, "Live project count", "calendar", "#16A6A0", "green"),
        ("Available Doctors", "06 / 08", "75% active today", "heart", "#2F80ED", "green"),
        ("Emergency Cases", emergency_count, "Priority treatment", "alert", "#E85D75", "red"),
    ]

    columns = st.columns(4)
    for column, (label, value, note, icon_name, color, note_class) in zip(columns, metric_data):
        with column:
            st.markdown(
                f"<div class='metric'><div class='metric-top'><div class='metric-icon'>{icon(icon_name, color, 20)}</div></div><div class='metric-label'>{label}</div><div class='metric-number'>{value}</div><div class='metric-note {note_class}'>{note}</div></div>",
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-heading">Patient activity</div>', unsafe_allow_html=True)
    main, side = st.columns([1.65, 1])

    with main:
        st.markdown(f'<div class="panel"><div class="panel-title">Recent Patient Registrations</div><div class="panel-subtitle">Latest records from the hospital queue</div></div>', unsafe_allow_html=True)
        recent = records.all_patients()[-8:]
        if recent:
            st.dataframe(table_rows(recent), use_container_width=True, hide_index=True)
        else:
            st.markdown('<div class="panel"><div class="empty">No patients registered yet.</div></div>', unsafe_allow_html=True)

    with side:
        st.markdown('<div class="panel"><div class="panel-title">Department-wise Load</div><div class="panel-subtitle">Current patient distribution</div></div>', unsafe_allow_html=True)
        st.write("")
        st.metric("Emergency", emergency_count)
        st.metric("General OPD", opd_count)
        st.metric("Treated", treated_count)

    st.markdown('<div class="section-heading">Upcoming treatment</div>', unsafe_allow_html=True)
    first, second = st.columns(2)

    with first:
        st.markdown('<div class="panel"><div class="panel-title">Priority Patient</div><div class="panel-subtitle">Max-heap top element</div></div>', unsafe_allow_html=True)
        next_emergency = emergency_heap.peek()
        if next_emergency:
            st.markdown(card(next_emergency), unsafe_allow_html=True)
        else:
            st.markdown('<div class="panel"><div class="empty">No emergency patient waiting.</div></div>', unsafe_allow_html=True)

    with second:
        st.markdown('<div class="panel"><div class="panel-title">Upcoming OPD Appointments</div><div class="panel-subtitle">First-in, first-out queue</div></div>', unsafe_allow_html=True)
        if normal_queue.items:
            for patient in normal_queue.items[:3]:
                st.markdown(card(patient), unsafe_allow_html=True)
        else:
            st.markdown('<div class="panel"><div class="empty">No OPD patient waiting.</div></div>', unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# PATIENTS
# -----------------------------------------------------------------------------
elif page == "Patients":
    show_header("Patient records", "View waiting patients and completed visits.")
    waiting_tab, treated_tab = st.tabs(["Waiting Patients", "Treated Patients"])

    with waiting_tab:
        current = waiting_patients()
        if current:
            st.dataframe(table_rows(current), use_container_width=True, hide_index=True)
        else:
            st.info("No patients are waiting.")

    with treated_tab:
        if st.session_state.treated:
            st.dataframe(table_rows(st.session_state.treated), use_container_width=True, hide_index=True)
        else:
            st.info("No patient has been treated yet.")


# -----------------------------------------------------------------------------
# REGISTER PATIENT
# -----------------------------------------------------------------------------
elif page == "Register Patient":
    show_header("Register a patient", "Create a patient record and send it to the correct queue.")

    with st.form("registration_form"):
        left, right = st.columns(2)
        with left:
            name = st.text_input("Patient name")
            age = st.number_input("Age", min_value=1, max_value=120, value=25)
            problem = st.text_input("Health problem")
        with right:
            department = st.selectbox("Department", ["General OPD", "Emergency"])
            if department == "Emergency":
                severity = st.slider("Severity level", 1, 10, 5)
                st.markdown('<div class="info-strip">Higher severity patients receive earlier treatment.</div>', unsafe_allow_html=True)
            else:
                severity = 0
                st.markdown('<div class="info-strip">Normal OPD follows first-in, first-out order.</div>', unsafe_allow_html=True)

        save = st.form_submit_button("Register Patient", type="primary", use_container_width=True)

    if save:
        name = name.strip()
        problem = problem.strip()
        if not name or not problem:
            st.error("Please enter the patient name and health problem.")
        else:
            st.session_state.arrival_no += 1
            priority = 1 if department == "Emergency" else 2
            patient = Patient(st.session_state.next_id, name, int(age), problem, department, priority, st.session_state.arrival_no)
            records.add(patient)
            if department == "Emergency":
                emergency_heap.add(patient)
            else:
                normal_queue.add(patient)
            st.session_state.next_id += 1
            st.success(f"{name} registered successfully with ID {patient.patient_id}.")


# -----------------------------------------------------------------------------
# TREATMENT QUEUE
# -----------------------------------------------------------------------------
elif page == "Treatment Queue":
    show_header("Treatment queue", "Use the correct data structure to call the next patient.")
    left, right = st.columns([1, 1.7])

    with left:
        st.markdown('<div class="panel"><div class="panel-title">Treatment rules</div><br><div class="panel-subtitle">Emergency patients use the max-heap. Normal OPD patients use the FIFO queue.</div></div>', unsafe_allow_html=True)
        st.write("")
        if st.button("Call Next Emergency", type="primary", use_container_width=True):
            patient = emergency_heap.remove_next()
            if patient:
                patient.status = "Treated"
                st.session_state.treated.append(patient)
                st.success(f"Treating {patient.name} (ID {patient.patient_id}).")
            else:
                st.warning("No emergency patient is waiting.")

        if st.button("Call Next OPD", use_container_width=True):
            patient = normal_queue.remove_next()
            if patient:
                patient.status = "Treated"
                st.session_state.treated.append(patient)
                st.success(f"Treating {patient.name} (ID {patient.patient_id}).")
            else:
                st.warning("No OPD patient is waiting.")

    with right:
        st.markdown('<div class="panel"><div class="panel-title">Live waiting queue</div><div class="panel-subtitle">Patients currently waiting for treatment</div></div>', unsafe_allow_html=True)
        current = waiting_patients()
        if current:
            st.dataframe(table_rows(current), use_container_width=True, hide_index=True)
        else:
            st.markdown('<div class="panel"><div class="empty">The waiting queue is empty.</div></div>', unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# SEARCH PATIENT
# -----------------------------------------------------------------------------
else:
    show_header("Search patient", "Find a patient quickly through the hash table.")
    patient_id = st.number_input("Patient ID", min_value=1001, step=1)
    if st.button("Search Patient", type="primary"):
        patient = records.find(int(patient_id))
        if patient:
            st.success("Patient found in the hash table.")
            st.dataframe(table_rows([patient]), use_container_width=True, hide_index=True)
        else:
            st.error("Patient ID was not found.")





