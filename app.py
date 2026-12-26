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
st.set_page_config(page_title="Hospital Patient Management System", page_icon="🏥", layout="wide")

# Theme colors (one color per data structure)
RED = "#E03131"      # Emergency Ward  -> Max-Heap
BLUE = "#0B7285"     # Normal OPD      -> Linked List Queue
GREEN = "#2F9E44"    # Records         -> Hash Table
PURPLE = "#6741D9"   # Search

# ----------------------------------------------------------------------
# CUSTOM CSS  (all the colors, cards and layout of the dashboard)
# ----------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap');
html, body, .stApp { font-family: 'Inter', system-ui, sans-serif; }
.stApp { background: #F4F6F9; }
.block-container { padding-top: 1.4rem; max-width: 1450px; }
#MainMenu, footer, .stDeployButton { display: none; }
:root { color-scheme: light; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stHeader"] * { color: #1F2933; }
.stApp [data-testid="stWidgetLabel"], .stApp [data-testid="stWidgetLabel"] * { color: #1F2933 !important; }
.stApp [data-testid="stRadio"] * { color: #1F2933 !important; }
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] * { color: #667085 !important; }
.stApp [data-testid="stMarkdownContainer"] p { color: #1F2933; }
.stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"], .stApp [data-baseweb="input"] > div { background: #fff !important; border-color: #CBD2DC !important; }
.stApp input { background: #fff !important; color: #1F2933 !important; -webkit-text-fill-color: #1F2933 !important; }
.stApp input::placeholder { color: #98A2B3 !important; -webkit-text-fill-color: #98A2B3 !important; }
.stApp [data-testid="stNumberInputStepDown"], .stApp [data-testid="stNumberInputStepUp"] { background: #F1F3F5 !important; color: #1F2933 !important; }
.stApp [data-testid="stBaseButton-secondary"] { background: #fff !important; border: 1px solid #CBD2DC !important; }
.stApp [data-testid="stBaseButton-secondary"], .stApp [data-testid="stBaseButton-secondary"] * { color: #1F2933 !important; }
.stApp [data-testid="stBaseButton-primary"] { background: #0B5CAD !important; border: 1px solid #0B5CAD !important; }
.stApp [data-testid="stBaseButton-primary"], .stApp [data-testid="stBaseButton-primary"] * { color: #fff !important; }
.stApp [data-testid="stBaseButton-secondary"]:hover { border-color: #0B5CAD !important; background: #F1F6FC !important; }
[data-testid="stSidebar"] { background: #fff; border-right: 1px solid #E4E9F0; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * { color: #1F2933; }
.topbar { background: #0B2545; color: #fff; padding: 20px 26px; border-radius: 10px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 16px; }
.brand { font-size: 24px; font-weight: 700; letter-spacing: .2px; }
.sub { font-size: 13px; color: #9FB3C8; margin-top: 4px; }
.pills { display: flex; gap: 8px; flex-wrap: wrap; }
.pill { font-size: 12px; font-weight: 600; padding: 5px 12px; border-radius: 999px; border: 1px solid; background: rgba(255,255,255,.06); }
.stat { background: #fff; border: 1px solid #E4E9F0; border-top: 4px solid; border-radius: 10px; padding: 14px 18px; }
.stat-label { font-size: 12px; font-weight: 600; color: #667085; text-transform: uppercase; letter-spacing: .6px; }
.stat-value { font-size: 30px; font-weight: 700; color: #1F2933; margin-top: 2px; }
.sec { display: flex; gap: 10px; align-items: center; margin: 6px 0 10px; }
.dot { width: 6px; height: 30px; border-radius: 3px; }
.sec-title { font-size: 16px; font-weight: 700; color: #1F2933; }
.sec-sub { font-size: 12px; color: #667085; }
.notice { padding: 10px 14px; border-radius: 8px; font-size: 14px; margin: 8px 0; border-left: 4px solid; }
.notice.success { background: #EBFBEE; border-color: #2F9E44; color: #1B5E2B; }
.notice.error { background: #FFF0F0; border-color: #E03131; color: #8A1C1C; }
.notice.warning { background: #FFF9DB; border-color: #F59F00; color: #7A5200; }
.empty-box { padding: 14px; border: 1px dashed #CBD2DC; border-radius: 8px; color: #98A2B3; font-size: 13px; text-align: center; background: #FBFCFE; }
.flow { display: flex; flex-wrap: wrap; gap: 8px; align-items: stretch; }
.cell { background: #fff; border: 1px solid #E4E9F0; border-top: 4px solid; border-radius: 8px; padding: 8px 10px; min-width: 100px; text-align: center; }
.cell.top { box-shadow: 0 0 0 2px #F5B700; }
.cell-tag { font-size: 9px; font-weight: 700; color: #B58100; letter-spacing: .6px; }
.cell-idx { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #98A2B3; }
.cell-main { font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 14px; color: #1F2933; }
.cell-sub { font-size: 12px; color: #475467; margin-bottom: 4px; }
.sev { display: inline-block; color: #fff; font-size: 11px; font-weight: 600; padding: 2px 8px; border-radius: 999px; }
.tree { margin-top: 12px; padding: 10px; background: #FBFCFE; border: 1px dashed #D5DCE6; border-radius: 8px; overflow-x: auto; }
.tree-title { font-size: 11px; font-weight: 600; color: #98A2B3; text-transform: uppercase; letter-spacing: .6px; margin-bottom: 4px; }
.trow { display: flex; align-items: center; margin: 6px 0; }
.tlevel { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #98A2B3; width: 26px; }
.tnodes { display: flex; flex: 1; justify-content: space-around; gap: 6px; }
.tcol { text-align: center; }
.tnode { width: 34px; height: 34px; border-radius: 50%; color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; margin: 0 auto; }
.tid { font-size: 10px; color: #667085; }
.qnode { background: #fff; border: 1px solid #C5DEE4; border-top: 4px solid #0B7285; border-radius: 8px; padding: 8px 12px; min-width: 92px; text-align: center; }
.qtag { font-size: 10px; font-weight: 700; color: #0B7285; letter-spacing: .6px; height: 13px; }
.qid { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: #1F2933; }
.qname { font-size: 12px; color: #475467; }
.qarrow { color: #0B7285; font-size: 20px; font-weight: 700; }
.qnode.null { border-top-color: #98A2B3; color: #98A2B3; font-family: 'JetBrains Mono', monospace; font-size: 12px; display: flex; align-items: center; justify-content: center; min-width: 60px; }
.brow { display: flex; align-items: center; gap: 10px; padding: 6px 8px; border: 1px solid #E4E9F0; border-radius: 8px; background: #fff; margin-bottom: 6px; }
.bidx { font-family: 'JetBrains Mono', monospace; font-weight: 700; background: #2F9E44; color: #fff; border-radius: 6px; padding: 6px 10px; min-width: 44px; text-align: center; white-space: nowrap; flex-shrink: 0; }
.bchain { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.hnode { white-space: nowrap; background: #EBFBEE; border: 1px solid #B2E2BD; color: #1B5E2B; padding: 4px 10px; border-radius: 6px; font-size: 12.5px; }
.hnode.done { background: #F1F3F5; border-color: #DEE2E6; color: #868E96; }
.harrow { color: #2F9E44; font-weight: 700; }
.hnull { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #ADB5BD; }
.empty { color: #ADB5BD; font-size: 13px; font-style: italic; }
.result { border-radius: 10px; padding: 14px 16px; margin: 10px 0; border: 1px solid; }
.result.ok { background: #F3F0FF; border-color: #D0BFFF; color: #3B2A8C; }
.result.no { background: #FFF0F0; border-color: #FFC9C9; color: #8A1C1C; }
.r-title { font-weight: 700; margin-bottom: 6px; }
.r-row { display: flex; justify-content: space-between; font-size: 14px; padding: 3px 0; border-bottom: 1px solid rgba(0,0,0,.06); }
.log-item { font-size: 12.5px; color: #475467; padding: 5px 0; border-bottom: 1px solid #EEF1F5; }
.footer { text-align: center; color: #98A2B3; font-size: 12px; margin-top: 22px; padding-top: 12px; border-top: 1px solid #E4E9F0; }
</style>
""",
    unsafe_allow_html=True,
)


# ----------------------------------------------------------------------
# SESSION STATE
# Streamlit re-runs this whole file on every click, so normal variables are
# reset each time. st.session_state survives the re-runs, so we keep our
# three data structures (and the form values) inside it.
# ----------------------------------------------------------------------
def init_state():
    st.session_state.hash_table = PatientRecordHash(size=7)
    st.session_state.emergency_heap = EmergencyMaxHeap()
    st.session_state.opd_queue = NormalOPDQueue()
    st.session_state.arrival_counter = 0
    st.session_state.treated_count = 0
    st.session_state.log = []
    st.session_state.msg_reg = None
    st.session_state.msg_doc = None
    st.session_state.search_result = None
    st.session_state.in_id = 101
    st.session_state.in_name = ""
    st.session_state.in_dept = "Emergency"
    st.session_state.in_search = 101


if "hash_table" not in st.session_state:    # only the very first time
    init_state()


# ----------------------------------------------------------------------
# ACTIONS  (button callbacks)
# A callback runs BEFORE the page is redrawn, so the numbers and visuals
# on screen are always up to date after a click.
# ----------------------------------------------------------------------
def add_log(text):
    st.session_state.log.insert(0, text)          # newest first
    st.session_state.log = st.session_state.log[:8]


def add_patient(pid, name, dept, severity):
    """Put one patient into the hash table AND the correct queue."""
    ss = st.session_state
    if ss.hash_table.search(pid) is not None:
        return False, f"Patient ID {pid} already exists."
    ss.arrival_counter += 1
    record = PatientRecord(pid, name, dept, severity if dept == "Emergency" else 0, ss.arrival_counter)
    ss.hash_table.insert(record)                  # every patient is stored here
    if dept == "Emergency":
        ss.emergency_heap.insert(record)          # emergency -> max-heap
    else:
        ss.opd_queue.enqueue(record)              # OPD -> linked list queue
    add_log(f"Registered #{pid} {name} ({dept})")
    return True, f"{name} (ID {pid}) registered in {dept}."


def on_register():
    ss = st.session_state
    name = ss.in_name.strip()
    if name == "":
        ss.msg_reg = ("warning", "Please enter the patient name.")
        return
    ok, text = add_patient(int(ss.in_id), name, ss.in_dept, ss.get("in_sev", 5))
    ss.msg_reg = ("success" if ok else "error", text)
    if ok:
        ss.in_id += 1                             # ready for the next patient
        ss.in_name = ""


def on_treat_emergency():
    ss = st.session_state
    patient = ss.emergency_heap.extract_max()     # most critical patient
    if patient is None:
        ss.msg_doc = ("warning", "No emergency patients are waiting.")
        return
    patient.status = "Treated"
    ss.treated_count += 1
    ss.msg_doc = ("success", f"Now treating {patient.name} (ID {patient.patient_id}), severity {patient.severity}.")
    add_log(f"Treated #{patient.patient_id} {patient.name} (Emergency, severity {patient.severity})")


def on_treat_opd():
    ss = st.session_state
    patient = ss.opd_queue.dequeue()              # patient at the front
    if patient is None:
        ss.msg_doc = ("warning", "No OPD patients are waiting.")
        return
    patient.status = "Treated"
    ss.treated_count += 1
    ss.msg_doc = ("success", f"Now treating {patient.name} (ID {patient.patient_id}), first come first served.")
    add_log(f"Treated #{patient.patient_id} {patient.name} (OPD)")


def on_search():
    ss = st.session_state
    pid = int(ss.in_search)
    ss.search_result = (ss.hash_table.search(pid), pid)


def on_load_sample():
    sample = [
        (201, "Ahmed Raza", "Emergency", 9), (202, "Sara Khan", "Emergency", 4),
        (203, "Bilal Hussain", "Emergency", 10), (204, "Hina Malik", "Emergency", 6),
        (205, "Usman Tariq", "Emergency", 7), (301, "Ayesha Noor", "Normal OPD", 0),
        (302, "Zain Ali", "Normal OPD", 0), (303, "Maryam Iqbal", "Normal OPD", 0),
    ]
    for pid, name, dept, sev in sample:
        add_patient(pid, name, dept, sev)         # duplicates are skipped automatically
    st.session_state.msg_reg = ("success", "Sample patients loaded.")


def on_reset():
    init_state()


# ----------------------------------------------------------------------
# HTML HELPERS  (build the visual pieces)
# html.escape() stops a patient name like "<b>" from breaking the page.
# ----------------------------------------------------------------------
def sev_color(severity):
    if severity >= 8:
        return "#C92A2A"      # critical
    if severity >= 5:
        return "#E8590C"      # serious
    return "#F08C00"          # stable


def section(title, subtitle, color):
    return (f"<div class='sec'><div class='dot' style='background:{color}'></div>"
            f"<div><div class='sec-title'>{title}</div><div class='sec-sub'>{subtitle}</div></div></div>")


def notice(msg):
    if msg is not None:
        kind, text = msg
        st.markdown(f"<div class='notice {kind}'>{html.escape(text)}</div>", unsafe_allow_html=True)


def heap_array_html(items):
    if len(items) == 0:
        return "<div class='empty-box'>Heap is empty. Register an emergency patient to begin.</div>"
    cells = ""
    for i, p in enumerate(items):
        color = sev_color(p.severity)
        top = " top" if i == 0 else ""
        tag = "ROOT / MAX" if i == 0 else "&nbsp;"
        cells += (f"<div class='cell{top}' style='border-top-color:{color}'>"
                  f"<div class='cell-tag'>{tag}</div><div class='cell-idx'>[{i}]</div>"
                  f"<div class='cell-main'>#{p.patient_id}</div><div class='cell-sub'>{html.escape(p.name)}</div>"
                  f"<span class='sev' style='background:{color}'>Severity {p.severity}</span></div>")
    return f"<div class='flow'>{cells}</div>"


def heap_tree_html(items):
    # Level 0 has 1 node, level 1 has 2, level 2 has 4 ... (2 ** level)
    rows = ""
    level = 0
    start = 0
    while start < len(items):
        count = 2 ** level
        nodes = ""
        for p in items[start:start + count]:
            nodes += (f"<div class='tcol'><div class='tnode' style='background:{sev_color(p.severity)}'>"
                      f"{p.severity}</div><div class='tid'>#{p.patient_id}</div></div>")
        rows += f"<div class='trow'><span class='tlevel'>L{level}</span><div class='tnodes'>{nodes}</div></div>"
        start += count
        level += 1
    return f"<div class='tree'><div class='tree-title'>Tree view (severity inside each node)</div>{rows}</div>"


def queue_html(items):
    if len(items) == 0:
        return "<div class='empty-box'>Queue is empty. Register an OPD patient to begin.</div>"
    parts = ""
    for i, p in enumerate(items):
        if len(items) == 1:
            tag = "FRONT / REAR"
        elif i == 0:
            tag = "FRONT"
        elif i == len(items) - 1:
            tag = "REAR"
        else:
            tag = "&nbsp;"
        parts += (f"<div class='qnode'><div class='qtag'>{tag}</div><div class='qid'>#{p.patient_id}</div>"
                  f"<div class='qname'>{html.escape(p.name)}</div></div><div class='qarrow'>&#8594;</div>")
    parts += "<div class='qnode null'>NULL</div>"
    return f"<div class='flow' style='align-items:center'>{parts}</div>"


def hash_html(buckets):
    rows = ""
    for index, chain in enumerate(buckets):
        if len(chain) == 0:
            content = "<span class='empty'>empty</span>"
        else:
            content = ""
            for p in chain:
                done = " done" if p.status == "Treated" else ""
                content += (f"<span class='hnode{done}'><b>#{p.patient_id}</b> {html.escape(p.name)}</span>"
                            f"<span class='harrow'>&#8594;</span>")
            content += "<span class='hnull'>NULL</span>"
        rows += f"<div class='brow'><div class='bidx'>[{index}]</div><div class='bchain'>{content}</div></div>"
    return rows


# ----------------------------------------------------------------------
# SHORT NAMES for the three data structures
# ----------------------------------------------------------------------
hash_table = st.session_state.hash_table
heap = st.session_state.emergency_heap
queue = st.session_state.opd_queue

# ----------------------------------------------------------------------
# SIDEBAR  (demo helpers for the presentation)
# ----------------------------------------------------------------------
with st.sidebar:
    st.markdown("### Demo tools")
    st.button("Load sample patients", on_click=on_load_sample, use_container_width=True)
    st.button("Reset system", on_click=on_reset, use_container_width=True)
    st.markdown("---")
    st.markdown("### Data structures used")
    st.markdown(
        "| Part | Structure | Speed |\n|---|---|---|\n"
        "| Emergency | Max-Heap | O(log n) |\n"
        "| Normal OPD | Linked List Queue | O(1) |\n"
        "| Records | Hash Table | O(1) avg |"
    )

# ----------------------------------------------------------------------
# HEADER + STATISTICS
# ----------------------------------------------------------------------
st.markdown(
    "<div class='topbar'><div><div class='brand'>Hospital Patient Management System</div>"
    "<div class='sub'>Data Structures and Algorithms project &middot; built from scratch in Python</div></div>"
    f"<div class='pills'><span class='pill' style='color:{GREEN};border-color:{GREEN}'>Hash Table</span>"
    f"<span class='pill' style='color:#FF8787;border-color:#FF8787'>Max-Heap</span>"
    f"<span class='pill' style='color:#66D9E8;border-color:#66D9E8'>Linked List Queue</span></div></div>",
    unsafe_allow_html=True,
)

stats = [
    ("Emergency waiting", heap.size(), RED),
    ("OPD waiting", queue.size(), BLUE),
    ("Records stored", hash_table.count, GREEN),
    ("Patients treated", st.session_state.treated_count, PURPLE),
]
for column, (label, value, color) in zip(st.columns(4), stats):
    column.markdown(
        f"<div class='stat' style='border-top-color:{color}'><div class='stat-label'>{label}</div>"
        f"<div class='stat-value'>{value}</div></div>",
        unsafe_allow_html=True,
    )
st.write("")

# ----------------------------------------------------------------------
# 3-COLUMN LAYOUT
# ----------------------------------------------------------------------
col1, col2, col3 = st.columns([1, 1.4, 1.25])

# ============================ COLUMN 1: REGISTER ============================
with col1:
    with st.container(border=True):
        st.markdown(section("Patient Registration", "Add a new patient to the system", "#0B5CAD"), unsafe_allow_html=True)
        st.number_input("Patient ID", min_value=1, step=1, key="in_id")
        st.text_input("Patient name", key="in_name", placeholder="Full name")
        st.radio("Department", ["Emergency", "Normal OPD"], key="in_dept", horizontal=True)
        if st.session_state.in_dept == "Emergency":
            st.slider("Severity level (1 = mild, 10 = critical)", 1, 10, 5, key="in_sev")
        else:
            st.caption("Normal OPD patients are served in arrival order, so no severity is needed.")
        st.button("Register patient", type="primary", on_click=on_register, use_container_width=True)
        notice(st.session_state.msg_reg)

# ============================ COLUMN 2: DOCTOR ============================
with col2:
    with st.container(border=True):
        st.markdown(section("Doctor Console", "Call the next patient", "#0B2545"), unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        b1.button("Treat next Emergency", on_click=on_treat_emergency, use_container_width=True)
        b2.button("Treat next OPD", on_click=on_treat_opd, use_container_width=True)
        notice(st.session_state.msg_doc)

        st.markdown(section("Emergency Ward", "Max-Heap array. The root is always the most critical patient", RED), unsafe_allow_html=True)
        st.markdown(heap_array_html(heap.to_list()), unsafe_allow_html=True)
        if heap.size() > 0:
            st.markdown(heap_tree_html(heap.to_list()), unsafe_allow_html=True)

        st.markdown(section("Normal OPD", "Linked list queue. Served from FRONT, new patients join at REAR", BLUE), unsafe_allow_html=True)
        st.markdown(queue_html(queue.to_list()), unsafe_allow_html=True)

        st.markdown(section("Recent activity", "Last 8 actions", "#98A2B3"), unsafe_allow_html=True)
        if len(st.session_state.log) == 0:
            st.caption("Nothing yet.")
        for entry in st.session_state.log:
            st.markdown(f"<div class='log-item'>{html.escape(entry)}</div>", unsafe_allow_html=True)

# ============================ COLUMN 3: HASH TABLE ============================
with col3:
    with st.container(border=True):
        st.markdown(section("Search Patient", "Look up a record by ID using the hash table", PURPLE), unsafe_allow_html=True)
        st.number_input("Patient ID to search", min_value=1, step=1, key="in_search")
        st.button("Search", on_click=on_search, use_container_width=True)

        result = st.session_state.search_result
        if result is not None:
            found, pid = result
            bucket = hash_table.get_index(pid)
            if found is None:
                st.markdown(
                    f"<div class='result no'><div class='r-title'>No record found</div>"
                    f"ID {pid} maps to bucket [{bucket}] ({pid} % 7 = {bucket}), but nothing is stored there.</div>",
                    unsafe_allow_html=True)
            else:
                severity = found.severity if found.department == "Emergency" else "N/A"
                st.markdown(
                    f"<div class='result ok'><div class='r-title'>Record found in bucket [{bucket}]</div>"
                    f"<div class='r-row'><span>ID</span><b>{found.patient_id}</b></div>"
                    f"<div class='r-row'><span>Name</span><b>{html.escape(found.name)}</b></div>"
                    f"<div class='r-row'><span>Department</span><b>{found.department}</b></div>"
                    f"<div class='r-row'><span>Severity</span><b>{severity}</b></div>"
                    f"<div class='r-row'><span>Status</span><b>{found.status}</b></div></div>",
                    unsafe_allow_html=True)

        st.markdown(section("Hash Table", "7 buckets, index = ID % 7. Same bucket = chaining", GREEN), unsafe_allow_html=True)
        st.markdown(hash_html(hash_table.get_buckets()), unsafe_allow_html=True)
        st.caption("Grey records are already treated. They stay in the table as history.")

st.markdown(
    "<div class='footer'>Developed by M Armaghan &middot; Roll No. F24-2178 &middot; DSA Semester Project</div>",
    unsafe_allow_html=True,
)


