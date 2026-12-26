
import streamlit as st


class Patient:
    """Patient ka simple record."""

    def __init__(self, patient_id, name, age, problem, priority):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.problem = problem
        self.priority = priority
        self.status = "Waiting"


class HospitalQueue:
    """List-based queue for waiting patients."""

    def __init__(self):
        self.patients = []

    def add(self, patient):
        self.patients.append(patient)

    def next_patient(self):
        """Emergency patient first; same priority mein old patient first."""
        if not self.patients:
            return None

        best_index = 0

        for index in range(1, len(self.patients)):
            current = self.patients[index]
            best = self.patients[best_index]

            if current.priority < best.priority:
                best_index = index

        return self.patients.pop(best_index)

    def search(self, patient_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                return patient
        return None


st.set_page_config(
    page_title="Hospital Patient System",
    page_icon="🏥",
    layout="wide",
)


if "queue" not in st.session_state:
    st.session_state.queue = HospitalQueue()

if "treated" not in st.session_state:
    st.session_state.treated = []

queue = st.session_state.queue


st.sidebar.title("Hospital System")
st.sidebar.caption("Patient Queue Management")
page = st.sidebar.radio(
    "Menu",
    ["Dashboard", "Register Patient", "Treat Patient", "Search Patient"],
)

st.title("Hospital Patient Management System")
st.caption("A simple DSA project using a priority queue in Python")


if page == "Dashboard":
    total = len(queue.patients) + len(st.session_state.treated)
    waiting = len(queue.patients)
    emergency = sum(patient.priority == 1 for patient in queue.patients)
    treated = len(st.session_state.treated)

    first, second, third, fourth = st.columns(4)
    first.metric("Total Patients", total)
    second.metric("Waiting Patients", waiting)
    third.metric("Emergency Cases", emergency)
    fourth.metric("Treated Patients", treated)

    st.divider()
    st.subheader("Waiting Patients")

    if queue.patients:
        rows = []
        for patient in queue.patients:
            rows.append(
                {
                    "ID": patient.patient_id,
                    "Name": patient.name,
                    "Age": patient.age,
                    "Problem": patient.problem,
                    "Type": "Emergency" if patient.priority == 1 else "Normal",
                    "Status": patient.status,
                }
            )
        st.dataframe(rows, use_container_width=True, hide_index=True)
    else:
        st.info("No patients are waiting.")


elif page == "Register Patient":
    st.header("Register New Patient")

    with st.form("patient_form"):
        patient_id = st.number_input("Patient ID", min_value=1, step=1)
        name = st.text_input("Patient Name")
        age = st.number_input("Age", min_value=1, max_value=120, step=1)
        problem = st.text_input("Health Problem")
        patient_type = st.selectbox("Patient Type", ["Normal", "Emergency"])
        save = st.form_submit_button("Register Patient", type="primary")

    if save:
        name = name.strip()
        problem = problem.strip()
        patient_id = int(patient_id)

        duplicate = queue.search(patient_id)
        already_treated = any(
            patient.patient_id == patient_id for patient in st.session_state.treated
        )

        if not name or not problem:
            st.error("Please enter the patient name and health problem.")
        elif duplicate or already_treated:
            st.error("This Patient ID already exists.")
        else:
            priority = 1 if patient_type == "Emergency" else 2
            patient = Patient(patient_id, name, int(age), problem, priority)
            queue.add(patient)
            st.success(f"{name} has been registered successfully.")


elif page == "Treat Patient":
    st.header("Treat Next Patient")
    st.write("Emergency patients are treated first. Normal patients follow queue order.")

    if st.button("Call Next Patient", type="primary"):
        patient = queue.next_patient()

        if patient is None:
            st.warning("No patient is waiting.")
        else:
            patient.status = "Treated"
            st.session_state.treated.append(patient)
            st.success(
                f"Now treating {patient.name} (ID: {patient.patient_id})."
            )

    if queue.patients:
        st.subheader("Current Queue")
        st.dataframe(
            [
                {
                    "ID": patient.patient_id,
                    "Name": patient.name,
                    "Type": "Emergency" if patient.priority == 1 else "Normal",
                    "Status": patient.status,
                }
                for patient in queue.patients
            ],
            use_container_width=True,
            hide_index=True,
        )


else:
    st.header("Search Patient")
    patient_id = st.number_input("Enter Patient ID", min_value=1, step=1)

    if st.button("Search", type="primary"):
        patient = queue.search(int(patient_id))

        if patient is None:
            for treated_patient in st.session_state.treated:
                if treated_patient.patient_id == int(patient_id):
                    patient = treated_patient
                    break

        if patient is None:
            st.error("Patient not found.")
        else:
            st.success("Patient found.")
            st.write(f"**Patient ID:** {patient.patient_id}")
            st.write(f"**Name:** {patient.name}")
            st.write(f"**Age:** {patient.age}")
            st.write(f"**Problem:** {patient.problem}")
            st.write(f"**Status:** {patient.status}")
