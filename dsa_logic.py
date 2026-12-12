"""
dsa_logic.py
------------
Hospital Patient Management System - PURE DSA (no heapq, no dict).

Contains:
  1. PatientRecord      -> a small class that holds one patient's data
  2. PatientRecordHash  -> Hash Table with chaining (array of lists)
  3. EmergencyMaxHeap   -> Binary Max-Heap built on a Python list
  4. Node + NormalOPDQueue -> Singly Linked List based FIFO Queue
"""


# ======================================================================
# PATIENT RECORD  (just a data container, like a "struct" in C++)
# ======================================================================
class PatientRecord:
    # Constructor: runs once when we create a patient object.
    def __init__(self, patient_id, name, department, severity=0, arrival_no=0):
        self.patient_id = patient_id    # unique integer ID, e.g. 101
        self.name = name                # patient's name
        self.department = department    # "Emergency" or "Normal OPD"
        self.severity = severity        # 1-10 for Emergency, 0 for OPD
        self.arrival_no = arrival_no    # arrival order, used to break ties in heap
        self.status = "Waiting"         # becomes "Treated" after doctor sees patient


# ======================================================================
# 1. HASH TABLE WITH CHAINING
# ======================================================================
class PatientRecordHash:
    # Create the table: an array of `size` empty lists (each list = one bucket).
    # Time: O(size) once, at start.
    def __init__(self, size=7):
        self.size = size
        self.table = [[] for _ in range(size)]   # 7 separate empty lists
        self.count = 0                            # total patients stored

    # HASH FUNCTION: converts a patient ID into a bucket index (0 .. size-1)
    # using modulo. Example: 101 % 7 = 3 -> bucket 3.
    # Time: O(1)
    def _hash(self, patient_id):
        return patient_id % self.size

    # INSERT a patient record.
    # Step 1: find bucket via hash. Step 2: scan that bucket's chain to make
    # sure the ID is not already there. Step 3: append to the chain.
    # If two IDs land in the same bucket (collision) they simply sit in the
    # same list = CHAINING.
    # Time: O(1) average (chain is short), O(n) worst case (all in one bucket)
    # Returns True if inserted, False if the ID already exists.
    def insert(self, record):
        index = self._hash(record.patient_id)
        for existing in self.table[index]:
            if existing.patient_id == record.patient_id:
                return False                      # duplicate ID, reject
        self.table[index].append(record)          # chaining happens here
        self.count += 1
        return True

    # SEARCH a patient by ID.
    # Jump straight to the correct bucket, then walk only that small chain.
    # Time: O(1) average, O(n) worst case.
    # Returns the PatientRecord if found, otherwise None.
    def search(self, patient_id):
        index = self._hash(patient_id)
        for record in self.table[index]:
            if record.patient_id == patient_id:
                return record
        return None

    # Returns the bucket index for an ID (used by the UI to show where it lives).
    # Time: O(1)
    def get_index(self, patient_id):
        return self._hash(patient_id)

    # Returns the whole table so the UI can draw every bucket and its chain.
    # Time: O(1) (we only return the reference)
    def get_buckets(self):
        return self.table


# ======================================================================
# 2. MAX-HEAP  (Emergency patients, highest severity served first)
# ======================================================================
class EmergencyMaxHeap:
    # Create an empty heap. The heap is stored in a list using this rule:
    #   parent of i      = (i - 1) // 2
    #   left child of i  = 2*i + 1
    #   right child of i = 2*i + 2
    # Time: O(1)
    def __init__(self):
        self.heap = []

    # Helper: decides if patient `a` has HIGHER priority than patient `b`.
    # Higher severity wins. If severity is equal, the one who arrived earlier
    # (smaller arrival_no) wins, so equal-severity patients stay fair (FIFO).
    # Time: O(1)
    def _is_higher(self, a, b):
        if a.severity != b.severity:
            return a.severity > b.severity
        return a.arrival_no < b.arrival_no

    # Helper: swap two elements of the list by index.
    # Time: O(1)
    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    # HEAPIFY UP (a.k.a. bubble up / sift up).
    # Used after INSERT. The new patient sits at the end; while it has higher
    # priority than its parent, swap them and move up. Stop at root or when
    # the parent is already bigger.
    # Time: O(log n) because the tree height is log n.
    def _heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._is_higher(self.heap[index], self.heap[parent]):
                self._swap(index, parent)
                index = parent                  # continue checking from the parent
            else:
                break                           # heap property satisfied

    # HEAPIFY DOWN (a.k.a. bubble down / sift down).
    # Used after EXTRACT. The last patient was moved to the root, so it may be
    # too small. Compare it with both children, swap with the BIGGER child,
    # and keep going down until it is bigger than both children (or is a leaf).
    # Time: O(log n)
    def _heapify_down(self, index):
        n = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index                     # assume current node is the largest

            if left < n and self._is_higher(self.heap[left], self.heap[largest]):
                largest = left
            if right < n and self._is_higher(self.heap[right], self.heap[largest]):
                largest = right

            if largest != index:                # a child is bigger -> swap and go down
                self._swap(index, largest)
                index = largest
            else:
                break                           # node is in the right place

    # INSERT a patient: add at the END of the list, then bubble UP.
    # Time: O(log n)
    def insert(self, record):
        self.heap.append(record)
        self._heapify_up(len(self.heap) - 1)

    # EXTRACT MAX: remove and return the most critical patient (the root).
    # Trick: take root, move the LAST element to the root, shrink the list,
    # then bubble that element DOWN to restore the heap property.
    # Time: O(log n). Returns None if the heap is empty.
    def extract_max(self):
        if len(self.heap) == 0:
            return None
        top = self.heap[0]                      # most critical patient
        last = self.heap.pop()                  # remove last element
        if len(self.heap) > 0:                  # if anything is left
            self.heap[0] = last                 # put last element at root
            self._heapify_down(0)               # fix the heap
        return top

    # PEEK: look at the most critical patient without removing.
    # Time: O(1)
    def peek(self):
        if len(self.heap) == 0:
            return None
        return self.heap[0]

    # Number of patients in the heap.
    # Time: O(1)
    def size(self):
        return len(self.heap)

    # Return the raw array (used by the UI to draw the heap).
    # Time: O(1)
    def to_list(self):
        return self.heap


# ======================================================================
# 3. LINKED LIST QUEUE (Normal OPD, First-In-First-Out)
# ======================================================================
class Node:
    # One box in the linked list: holds data + a pointer to the next box.
    def __init__(self, data):
        self.data = data     # the PatientRecord
        self.next = None     # pointer to next node (None = end of list)


class NormalOPDQueue:
    # Create an empty queue. `front` = where we remove, `rear` = where we add.
    # Time: O(1)
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    # Check if the queue has no patients.
    # Time: O(1)
    def is_empty(self):
        return self.front is None

    # ENQUEUE: add a patient at the REAR (back of the line).
    # Case 1: queue empty -> new node is both front and rear.
    # Case 2: otherwise -> old rear points to new node, then rear moves to it.
    # Time: O(1) because we never traverse; rear pointer gives direct access.
    def enqueue(self, record):
        new_node = Node(record)
        if self.rear is None:                   # queue was empty
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node           # link old last node -> new node
            self.rear = new_node                # move rear to the new node
        self.count += 1

    # DEQUEUE: remove and return the patient at the FRONT (who came first).
    # Move front to the next node. If the queue becomes empty, rear must also
    # be set to None (otherwise rear would point to a deleted node).
    # Time: O(1). Returns None if the queue is empty.
    def dequeue(self):
        if self.front is None:
            return None
        removed = self.front                    # node we are removing
        self.front = self.front.next            # front moves forward
        if self.front is None:                  # queue became empty
            self.rear = None
        self.count -= 1
        return removed.data

    # Walk through the list and collect all patients in order (front -> rear).
    # Used by the UI to draw the queue. Time: O(n)
    def to_list(self):
        result = []
        current = self.front
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    # Number of patients waiting. Time: O(1)
    def size(self):
        return self.count
