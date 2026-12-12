<div align="center">

# 🏥 Hospital Patient Management System

### Emergency triage, OPD queueing and instant patient lookup, powered by **Data Structures built from scratch**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![DSA](https://img.shields.io/badge/DSA-From%20Scratch-7b2ff7?style=for-the-badge)
![No Libraries](https://img.shields.io/badge/No%20heapq%20%7C%20No%20dict-11998e?style=for-the-badge)

**[🚀 Live Demo](https://hospital-management-project-v1o1.streamlit.app/)** · **[🐛 Report Bug](../../issues)**

</div>

---

## ✨ About the Project

A colorful, interactive hospital dashboard built as a **Data Structures & Algorithms semester project**. Every core structure is implemented **by hand in pure Python**, with no `heapq`, no `dict` and no other built-in shortcuts, so each line can be explained.

| Department | Structure used | Why |
|---|---|---|
| 🚨 **Emergency Ward** | Max-Heap | The most critical patient (severity 10) is always treated first |
| 🩺 **Normal OPD** | Linked List Queue | Fair first-come, first-served order |
| 🔍 **Patient Records** | Hash Table with Chaining | Find any patient by ID almost instantly |

---

## 📸 Screenshots

<div align="center">

### 📝 Register Patient
<img src="screenshots/1-register-patient.png" alt="Register Patient" width="420">

### 🚨 Emergency Ward (Max-Heap) and 🩺 Normal OPD (Linked List Queue)
<img src="screenshots/2-emergency-and-opd.png" alt="Emergency Ward and Normal OPD" width="560">

### 🔍 Search Patient (Hash Table)
<img src="screenshots/3-search-patient.png" alt="Search Patient" width="420">

### 🗂️ Hash Table Buckets
<img src="screenshots/4-hash-table-buckets.png" alt="Hash Table Buckets" width="420">

</div>

---

## 🧠 Data Structures and Complexity

### 🔴 Max-Heap (`EmergencyMaxHeap`)
Binary heap stored in a list. Uses `_heapify_up` after insertion and `_heapify_down` after extraction. Patients with equal severity are served in arrival order.

| Operation | Time |
|---|---|
| Insert patient | `O(log n)` |
| Treat most critical patient | `O(log n)` |
| Peek at top patient | `O(1)` |

### 🔵 Linked List Queue (`NormalOPDQueue`)
Custom `Node` class with `front` and `rear` pointers, so no traversal is needed.

| Operation | Time |
|---|---|
| Enqueue (join the line) | `O(1)` |
| Dequeue (next patient) | `O(1)` |

### 🟢 Hash Table (`PatientRecordHash`)
Array of 7 buckets using `patient_id % 7`. Collisions are handled by **chaining** (each bucket is a list).

| Operation | Average | Worst case |
|---|---|---|
| Insert | `O(1)` | `O(n)` |
| Search by ID | `O(1)` | `O(n)` |

> 💡 Try registering IDs **101, 108 and 115**. All three land in bucket `[3]` and form a chain.

---

## 🎨 Features

- 📝 Register patients (ID, name, department, severity slider 1 to 10)
- 👨‍⚕️ One-click **Treat Next Emergency** and **Treat Next OPD** buttons
- 📊 Live visual of the **Max-Heap array** (top patient highlighted)
- 🔗 Live visual of the **Linked List queue** with FRONT and REAR tags
- 🗂️ Live view of every **Hash Table bucket** and its chain
- 🔍 Instant patient search by ID
- 🚫 Duplicate ID protection
- 💾 State kept across clicks with `st.session_state`

---

## 📁 Project Structure

```
hospital-dsa/
├── dsa_logic.py        # Pure DSA: Hash Table, Max-Heap, Linked List Queue
├── app.py              # Streamlit frontend (UI + session state)
├── requirements.txt    # Dependencies
├── screenshots/        # Images used in this README
└── README.md
```

---

## ▶️ Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/armaghan-cybersec/hospital-dsa.git
cd hospital-dsa

# 2. Install Streamlit
pip install streamlit

# 3. Start the app
streamlit run app.py
```

On Windows, if `pip` or `streamlit` is not recognized, use:

```bash
py -m pip install streamlit
py -m streamlit run app.py
```

The app opens at **http://localhost:8501**

---

## 🧪 Quick Test Scenario

1. Register **three Emergency patients** with severities **3, 9 and 10**, then click **Treat Next Emergency**. The order will be 10, then 9, then 3.
2. Register **three OPD patients** and click **Treat Next OPD**. They are served in the order they arrived.
3. Register IDs **101, 108 and 115** and watch the **chaining** in bucket `[3]`.
4. Search any ID in the **Hash Table** panel.

---

## 🛠️ Built With

- **Python**, with all DSA logic written from scratch
- **Streamlit**, for the interactive web interface
- **HTML and CSS**, for the custom colorful dashboard

---

## 👤 Author

**M Armaghan**

[![GitHub](https://img.shields.io/badge/GitHub-armaghan--cybersec-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/armaghan-cybersec)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-M%20Armaghan%20Arshad-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/m-armaghan-arshad-b3345828b)

---

<div align="center">

⭐ If you liked this project, give it a star! ⭐

</div>
