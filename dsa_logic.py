"""Hospital project ke basic data structures."""


class Patient:
    """Patient ka record."""

    def __init__(self, patient_id, name, age, problem, department, priority, arrival_no):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.problem = problem
        self.department = department
        self.priority = priority
        self.arrival_no = arrival_no
        self.status = "Waiting"


class PatientHashTable:
    """Patient ID ko jaldi search karne ke liye hash table."""

    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _index(self, patient_id):
        return patient_id % self.size

    def add(self, patient):
        bucket = self.buckets[self._index(patient.patient_id)]

        for old_patient in bucket:
            if old_patient.patient_id == patient.patient_id:
                return False

        bucket.append(patient)
        return True

    def find(self, patient_id):
        bucket = self.buckets[self._index(patient_id)]

        for patient in bucket:
            if patient.patient_id == patient_id:
                return patient

        return None

    def all_patients(self):
        result = []

        for bucket in self.buckets:
            result.extend(bucket)

        return result


class EmergencyMaxHeap:
    """Highest severity patient ko top par rakhta hai."""

    def __init__(self):
        self.items = []

    def _is_higher(self, first, second):
        if first.priority != second.priority:
            return first.priority < second.priority

        return first.arrival_no < second.arrival_no

    def _swap(self, first, second):
        self.items[first], self.items[second] = self.items[second], self.items[first]

    def _move_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self._is_higher(self.items[index], self.items[parent]):
                self._swap(index, parent)
                index = parent
            else:
                break

    def _move_down(self, index):
        while True:
            left = index * 2 + 1
            right = index * 2 + 2
            best = index

            if left < len(self.items) and self._is_higher(self.items[left], self.items[best]):
                best = left

            if right < len(self.items) and self._is_higher(self.items[right], self.items[best]):
                best = right

            if best == index:
                break

            self._swap(index, best)
            index = best

    def add(self, patient):
        self.items.append(patient)
        self._move_up(len(self.items) - 1)

    def remove_next(self):
        if not self.items:
            return None

        first_patient = self.items[0]
        last_patient = self.items.pop()

        if self.items:
            self.items[0] = last_patient
            self._move_down(0)

        return first_patient

    def peek(self):
        return self.items[0] if self.items else None


class NormalQueue:
    """Normal OPD patients ke liye FIFO queue."""

    def __init__(self):
        self.items = []

    def add(self, patient):
        self.items.append(patient)

    def remove_next(self):
        if not self.items:
            return None

        return self.items.pop(0)

    def first(self):
        return self.items[0] if self.items else None
