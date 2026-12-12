"""
app.py
------
Streamlit frontend for the Hospital Patient Management System.
Run with:  streamlit run app.py
"""

import html
import streamlit as st
from dsa_logic import PatientRecord, PatientRecordHash, EmergencyMaxHeap, NormalOPDQueue

# ----------------------------------------------------------------------
# PAGE SETUP
# ----------------------------------------------------------------------
st.set_page_config(page_title="Hospital Patient Management", page_icon="🏥", layout="wide")

# ----------------------------------------------------------------------
# CUSTOM CSS  (colors for each section)
# ----------------------------------------------------------------------
st.markdown(
    """
<style>
.main-title {
    background: linear-gradient(90deg, #ff6b6b, #7b2ff7, #00b4d8);
    color: white; padding: 18px; border-radius: 16px;
    text-align: center; font-size: 30px; font-weight: 800; margin-bottom: 18px;
}
.card-header {
    color: white; padding: 10px 16px; border-radius: 12px;
    font-weight: 700; font-size: 18px; margin: 10px 0;
}
.reg-header   { background: linear-gradient(90deg, #6a11cb, #2575fc); }
.emg-header   { background: linear-gradient(90deg, #ff4b4b, #ff8e72); }
.opd-header   { background: linear-gradient(90deg, #0077b6, #00c9a7); }
.hash-header  { background: linear-gradient(90deg, #11998e, #38ef7d); color: #04362f; }
.search-header{ background: linear-gradient(90deg, #7b2ff7, #c471f5); }

.box-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.heap-box {
    background: linear-gradient(135deg, #ff4b4b, #ff8e72); color: white;
    padding: 8px 10px; border-radius: 10px; text-align: center;
    min-width: 78px; font-size: 13px; box-shadow: 0 2px 6px rgba(255,75,75,.35);
}
.heap-box.top { border: 3px solid #ffd60a; }
.idx { font-size: 11px; opacity: .85; }

.q-node {
    background: linear-gradient(135deg, #0077b6, #00c9a7); color: white;
    padding: 8px 12px; border-radius: 10px; text-align: center;
    min-width: 80px; font-size: 13px; box-shadow: 0 2px 6px rgba(0,119,182,.35);
}
.q-arrow { font-size: 20px; color: #0077b6; font-weight: 700; }
.q-tag { font-size: 10px; font-weight: 700; color: #ffd60a; }

.bucket-row {
    display: flex; align-items: center; gap: 8px; margin: 6px 0;
    padding: 6px; border-radius: 10px; background: rgba(123,47,247,.08);
}
.bucket-idx {
    background: #7b2ff7; color: white; font-weight: 800;
    padding: 8px 12px; border-radius: 8px; min-width: 42px; text-align: center;
}
.chain-item {
    background: linear-gradient(135deg, #11998e, #38ef7d); color: #04362f;
    padding: 6px 10px; border-radius: 8px; font-size: 13px; font-weight: 600;
}
.chain-item.treated { background: linear-gradient(135deg, #9d9d9d, #cfcfcf); color: #333; }
.empty-slot { color: #999; font-style: italic; font-size: 13px; }

.found-card {
    background: linear-gradient(135deg, #11998e, #7b2ff7); color: white;
    padding: 16px; border-radius: 14px; line-height: 1.7;
}
.notfound-card {
    background: linear-gradient(135deg, #ff4b4b, #7b2ff7); color: white;
    padding: 16px; border-radius: 14px;
}
.empty-msg { color: #888; font-style: italic; padding: 6px; }
</style>
""",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# SESSION STATE
# Streamlit re-runs this whole file on every click, so normal variables are
# reset each time. st.session_state is a dictionary that survives re-runs.
# We create each structure ONLY if it does not exist yet.
# ----------------------------------------------------------------------
if "hash_table" not in st.session_state:
    st.session_state.hash_table = PatientRecordHash(size=7)
if "emergency_heap" not in st.session_state:
    st.session_state.emergency_heap = EmergencyMaxHeap()
if "opd_queue" not in st.session_state:
    st.session_state.opd_queue = NormalOPDQueue()
if "arrival_counter" not in st.session_state:
    st.session_state.arrival_counter = 0

# Short names so the code below is easier to read
hash_table = st.session_state.hash_table
heap = st.session_state.emergency_heap
queue = st.session_state.opd_queue


# ----------------------------------------------------------------------
# HELPER FUNCTIONS THAT BUILD HTML FOR THE LIVE VISUALS
# html.escape() stops a patient name like "<b>" from breaking the page.
# ----------------------------------------------------------------------
def render_heap(heap_obj):
    items = heap_obj.to_list()
    if len(items) == 0:
        return "<div class='empty-msg'>Heap is empty</div>"
    boxes = ""
    for i, p in enumerate(items):
        top_class = " top" if i == 0 else ""
        boxes += (
            f"<div class='heap-box{top_class}'>"
            f"<div class='idx'>index {i}</div>"
            f"<b>#{p.patient_id}</b><br>{html.escape(p.name)}<br>Severity: {p.severity}"
            f"</div>"
        )
    return f"<div class='box-row'>{boxes}</div>"


def render_queue(queue_obj):
    items = queue_obj.to_list()
    if len(items) == 0:
        return "<div class='empty-msg'>Queue is empty</div>"
    html_parts = ""
    for i, p in enumerate(items):
        tag = ""
        if i == 0 and i == len(items) - 1:
            tag = "FRONT / REAR"
        elif i == 0:
            tag = "FRONT"
        elif i == len(items) - 1:
            tag = "REAR"
        html_parts += (
            f"<div class='q-node'><div class='q-tag'>{tag}</div>"
            f"<b>#{p.patient_id}</b><br>{html.escape(p.name)}</div>"
            f"<div class='q-arrow'>→</div>"
        )
    html_parts += "<div class='q-node' style='background:#555'>None</div>"
    return f"<div class='box-row'>{html_parts}</div>"


def render_hash(hash_obj):
    rows = ""
    for index, chain in enumerate(hash_obj.get_buckets()):
        if len(chain) == 0:
            content = "<span class='empty-slot'>empty</span>"
        else:
            content = ""
            for n, p in enumerate(chain):
                cls = "chain-item treated" if p.status == "Treated" else "chain-item"
                content += f"<span class='{cls}'>#{p.patient_id} {html.escape(p.name)}</span>"
                if n < len(chain) - 1:
                    content += "<span class='q-arrow' style='color:#7b2ff7'>→</span>"
        rows += f"<div class='bucket-row'><div class='bucket-idx'>[{index}]</div>{content}</div>"
    return rows


# ----------------------------------------------------------------------
# TITLE + QUICK STATS
# ----------------------------------------------------------------------
st.markdown("<div class='main-title'>🏥 Hospital Patient Management System</div>", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
m1.metric("🚨 Emergency waiting", heap.size())
m2.metric("🩺 OPD waiting", queue.size())
m3.metric("🗂️ Total records (Hash Table)", hash_table.count)

# ----------------------------------------------------------------------
# 3-COLUMN LAYOUT
# ----------------------------------------------------------------------
col1, col2, col3 = st.columns([1, 1.4, 1.3])

# ============================ COLUMN 1: REGISTER ============================
with col1:
    st.markdown("<div class='card-header reg-header'>📝 Register Patient</div>", unsafe_allow_html=True)

    patient_id = st.number_input("Patient ID", min_value=1, step=1, value=101)
    patient_name = st.text_input("Patient Name")
    department = st.radio("Department", ["🚨 Emergency", "🩺 Normal OPD"])

    severity = 0
    if department == "🚨 Emergency":
        severity = st.slider("Severity Level (1 = mild, 10 = critical)", 1, 10, 5)

    if st.button("➕ Register Patient", type="primary", use_container_width=True):
        patient_id = int(patient_id)
        patient_name = patient_name.strip()

        if patient_name == "":
            st.warning("Please enter the patient's name.")
        elif hash_table.search(patient_id) is not None:
            st.error(f"Patient ID {patient_id} already exists!")
        else:
            st.session_state.arrival_counter += 1
            dept_name = "Emergency" if department == "🚨 Emergency" else "Normal OPD"
            record = PatientRecord(patient_id, patient_name, dept_name, severity,
                                   st.session_state.arrival_counter)

            hash_table.insert(record)          # every patient goes in the hash table
            if dept_name == "Emergency":
                heap.insert(record)            # emergency -> max-heap
            else:
                queue.enqueue(record)          # OPD -> linked list queue
            st.success(f"✅ {patient_name} (ID {patient_id}) registered in {dept_name}.")

# ============================ COLUMN 2: DOCTOR ============================
with col2:
    st.markdown("<div class='card-header emg-header'>🚨 Emergency Ward (Max-Heap)</div>", unsafe_allow_html=True)

    b1, b2 = st.columns(2)
    treat_emg = b1.button("👨‍⚕️ Treat Next Emergency", use_container_width=True)
    treat_opd = b2.button("👩‍⚕️ Treat Next OPD", use_container_width=True)

    if treat_emg:
        patient = heap.extract_max()
        if patient is None:
            st.warning("No emergency patients waiting.")
        else:
            patient.status = "Treated"
            st.success(f"Treating {patient.name} (ID {patient.patient_id}), "
                       f"severity {patient.severity}")

    if treat_opd:
        patient = queue.dequeue()
        if patient is None:
            st.warning("No OPD patients waiting.")
        else:
            patient.status = "Treated"
            st.success(f"Treating {patient.name} (ID {patient.patient_id}) - first come, first served")

    st.markdown(render_heap(heap), unsafe_allow_html=True)
    st.caption("Array form of the heap. Index 0 (gold border) is the most critical patient.")

    st.markdown("<div class='card-header opd-header'>🩺 Normal OPD (Linked List Queue)</div>", unsafe_allow_html=True)
    st.markdown(render_queue(queue), unsafe_allow_html=True)
    st.caption("FRONT is served first. New patients join at REAR.")

# ============================ COLUMN 3: HASH TABLE ============================
with col3:
    st.markdown("<div class='card-header search-header'>🔍 Search Patient (Hash Table)</div>", unsafe_allow_html=True)

    search_id = st.number_input("Enter Patient ID to search", min_value=1, step=1, value=101, key="search_id")
    if st.button("Search", use_container_width=True):
        found = hash_table.search(int(search_id))
        bucket = hash_table.get_index(int(search_id))
        if found is None:
            st.markdown(
                f"<div class='notfound-card'>❌ No patient with ID {int(search_id)} "
                f"(checked bucket [{bucket}])</div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"<div class='found-card'>✅ <b>Found in bucket [{bucket}]</b><br>"
                f"ID: {found.patient_id}<br>Name: {html.escape(found.name)}<br>"
                f"Department: {found.department}<br>"
                f"Severity: {found.severity if found.department == 'Emergency' else 'N/A'}<br>"
                f"Status: {found.status}</div>",
                unsafe_allow_html=True,
            )

    st.markdown("<div class='card-header hash-header'>🗂️ Hash Table Buckets (id % 7)</div>", unsafe_allow_html=True)
    st.markdown(render_hash(hash_table), unsafe_allow_html=True)
    st.caption("Several patients in one bucket = collision handled by chaining. Grey = already treated.")
