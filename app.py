import streamlit as st

from dsa_logic import EmergencyMaxHeap, NormalQueue, Patient, PatientHashTable


st.set_page_config(
    page_title="MediCare Hospital",
    page_icon="🏥",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background: #f3f7fb; }
    [data-testid="stSidebar"] { background: #122c4b; }
    [data-testid="stSidebar"] * { color: white !important; }
    .logo { font-size: 27px; font-weight: 800; margin: 10px 0 3px; }
    .logo-sub { color: #b7d6f2; font-size: 13px; margin-bottom: 28px; }
    .small-label { color: #718096; font-size: 13px; }
    .title { color: #163453; font-size: 32px; font-weight: 800; margin: 0; }
    .subtitle { color: #718096; font-size: 14px; margin: 3px 0 24px; }
    .card { background: white; border: 1px solid #e1eaf2; border-radius: 15px; padding: 18px; box-shadow: 0 4px 14px rgba(30, 68, 100, .06); }
    .card-title { color: #203b59; font-size: 15px; font-weight: 750; }
    .number { color: #163453; font-size: 30px; font-weight: 800; margin-top: 8px; }
    .note { color: #2b86c5; font-size: 12px; margin-top: 4px; }
    .danger { color: #d94f62; font-size: 12px; margin-top: 4px; }
    .success { color: #15936d; font-size: 12px; margin-top: 4px; }
    .patient { background: white; border: 1px solid #e1eaf2; border-radius: 12px; padding: 13px 15px; margin: 8px 0; }
    .patient-name { color: #163453; font-weight: 750; font-size: 15px; }
    .patient-info { color: #718096; font-size: 12px; margin-top: 4px; }
    .emergency { background: #fff0f1; color: #d94f62; border-radius: 20px; padding: 4px 9px; font-size: 10px; font-weight: 800; }
    .normal { background: #eaf4ff; color: #2878c8; border-radius: 20px; padding: 4px 9px; font-size: 10px; font-weight: 800; }
    .empty { color: #8a98a8; text-align: center; padding: 22px 0; font-size: 13px; }
    div.stButton > button { border-radius: 8px; font-weight: 650; }
    </style>
    """,
    unsafe_allow_html=True,
)


# Streamlit rerun ke baad ye objects session_state mein safe rehte hain.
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
    label_class = "emergency" if patient.department == "Emergency" else "normal"
    return f"""
    <div class="patient">
        <span class="{label_class}">{type_name(patient).upper()}</span>
        <div class="patient-name">{patient.name} <small>#{patient.patient_id}</small></div>
        <div class="patient-info">{patient.problem} &nbsp; • &nbsp; Age {patient.age} &nbsp; • &nbsp; {patient.status}</div>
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


def all_waiting():
    return emergency_heap.items + normal_queue.items


# Sidebar
st.sidebar.markdown('<div class="logo">✚ MediCare</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="logo-sub">Hospital Management System</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Patients", "Register Patient", "Treatment Queue", "Search Patient"],
)

st.sidebar.divider()
st.sidebar.caption("DSA Concepts")
st.sidebar.caption("Hash Table • Max-Heap • FIFO Queue")


# Header
st.markdown('<div class="small-label">MediCare Hospital • Patient Services</div>', unsafe_allow_html=True)
st.markdown('<div class="title">Good morning, Doctor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Manage patients, priority cases and today\'s treatment queue.</div>', unsafe_allow_html=True)


# Dashboard
if page == "Dashboard":
    waiting = all_waiting()
    total = len(records.all_patients())
    emergency_count = len(emergency_heap.items)
    opd_count = len(normal_queue.items)
    treated_count = len(st.session_state.treated)

    a, b, c, d = st.columns(4)
    metrics = [
        ("Total Patients", total, "All registered records", "note"),
        ("Emergency Cases", emergency_count, "Priority treatment", "danger"),
        ("Normal OPD", opd_count, "FIFO waiting queue", "note"),
        ("Treated Patients", treated_count, "Completed visits", "success"),
    ]
    for column, (label, value, note, colour) in zip([a, b, c, d], metrics):
        with column:
            st.markdown(
                f"<div class='card'><div class='card-title'>{label}</div><div class='number'>{value}</div><div class='{colour}'>{note}</div></div>",
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1.55, 1])

    with left:
        st.markdown('<div class="card"><div class="card-title">Recent Patient Records</div></div>', unsafe_allow_html=True)
        recent = records.all_patients()[-8:]
        if recent:
            st.dataframe(table_rows(recent), use_container_width=True, hide_index=True)
        else:
            st.markdown('<div class="card"><div class="empty">No patients registered yet.</div></div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card"><div class="card-title">Department Overview</div></div>', unsafe_allow_html=True)
        st.write("")
        st.metric("Emergency Department", emergency_count)
        st.metric("General OPD", opd_count)
        st.metric("Treated Today", treated_count)

    st.markdown("<br>", unsafe_allow_html=True)
    q_left, q_right = st.columns(2)

    with q_left:
        st.markdown('<div class="card"><div class="card-title">Next Emergency Patient</div></div>', unsafe_allow_html=True)
        next_emergency = emergency_heap.peek()
        if next_emergency:
            st.markdown(card(next_emergency), unsafe_allow_html=True)
        else:
            st.markdown('<div class="card"><div class="empty">No emergency patient waiting.</div></div>', unsafe_allow_html=True)

    with q_right:
        st.markdown('<div class="card"><div class="card-title">Upcoming OPD Patients</div></div>', unsafe_allow_html=True)
        upcoming = normal_queue.items[:3]
        if upcoming:
            for patient in upcoming:
                st.markdown(card(patient), unsafe_allow_html=True)
        else:
            st.markdown('<div class="card"><div class="empty">No OPD patient waiting.</div></div>', unsafe_allow_html=True)


# Patient records
elif page == "Patients":
    st.markdown('<div class="title">Patient Records</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">View current waiting patients and completed visits.</div>', unsafe_allow_html=True)

    waiting_tab, treated_tab = st.tabs(["Waiting Patients", "Treated Patients"])
    with waiting_tab:
        waiting = all_waiting()
        if waiting:
            st.dataframe(table_rows(waiting), use_container_width=True, hide_index=True)
        else:
            st.info("No patients are waiting.")

    with treated_tab:
        if st.session_state.treated:
            st.dataframe(table_rows(st.session_state.treated), use_container_width=True, hide_index=True)
        else:
            st.info("No patient has been treated yet.")


# Registration
elif page == "Register Patient":
    st.markdown('<div class="title">Register Patient</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Create a record and send the patient to the correct queue.</div>', unsafe_allow_html=True)

    with st.form("registration_form"):
        left, right = st.columns(2)
        with left:
            name = st.text_input("Patient name")
            age = st.number_input("Age", min_value=1, max_value=120, value=25)
            problem = st.text_input("Health problem")
        with right:
            department = st.selectbox("Department", ["General OPD", "Emergency"])
            severity = 0
            if department == "Emergency":
                severity = st.slider("Severity level", 1, 10, 5)
                st.caption("Higher severity receives higher priority.")
            else:
                st.caption("Normal OPD follows first-in, first-out order.")

        save = st.form_submit_button("Register Patient", type="primary", use_container_width=True)

    if save:
        name = name.strip()
        problem = problem.strip()
        if not name or not problem:
            st.error("Please enter the patient name and health problem.")
        else:
            st.session_state.arrival_no += 1
            priority = 1 if department == "Emergency" else 2
            patient = Patient(
                st.session_state.next_id,
                name,
                int(age),
                problem,
                department,
                priority,
                st.session_state.arrival_no,
            )
            records.add(patient)
            if department == "Emergency":
                emergency_heap.add(patient)
            else:
                normal_queue.add(patient)
            st.session_state.next_id += 1
            st.success(f"{name} registered successfully with ID {patient.patient_id}.")


# Treatment
elif page == "Treatment Queue":
    st.markdown('<div class="title">Treatment Queue</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Emergency uses max-heap priority. Normal OPD uses FIFO queue.</div>', unsafe_allow_html=True)

    left, right = st.columns([1, 1.6])
    with left:
        st.markdown('<div class="card"><div class="card-title">Treatment Rules</div><br>Emergency patients are selected by severity.<br><br>Normal OPD patients are selected by arrival order.</div>', unsafe_allow_html=True)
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
        st.markdown('<div class="card"><div class="card-title">Live Waiting Queue</div></div>', unsafe_allow_html=True)
        waiting = all_waiting()
        if waiting:
            st.dataframe(table_rows(waiting), use_container_width=True, hide_index=True)
        else:
            st.markdown('<div class="card"><div class="empty">The waiting queue is empty.</div></div>', unsafe_allow_html=True)


# Search
else:
    st.markdown('<div class="title">Search Patient</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Find a patient quickly by using the hash table.</div>', unsafe_allow_html=True)

    patient_id = st.number_input("Patient ID", min_value=1001, step=1)
    if st.button("Search Patient", type="primary"):
        patient = records.find(int(patient_id))
        if patient:
            st.success("Patient found in the hash table.")
            st.dataframe(table_rows([patient]), use_container_width=True, hide_index=True)
        else:
            st.error("Patient ID was not found.")
