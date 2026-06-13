
from abc import ABC, abstractmethod

class DoctorNotFoundException(Exception): pass
class PatientNotFoundException(Exception): pass
class AppointmentAlreadyExistsException(Exception): pass
class InvalidAgeException(Exception): pass
class InvalidFeeException(Exception): pass
class BillingException(Exception): pass

class Person(ABC):
    def __init__(self, id, name, age, phone):
        self.id = id
        self.name = name
        if age <= 0:
            raise InvalidAgeException("Age must be greater than 0")
        self.age = age
        self.phone = phone

    @abstractmethod
    def display_details(self):
        pass

class Doctor(Person):
    def __init__(self, doctor_id, name, age, phone, specialization, consultation_fee):
        super().__init__(doctor_id, name, age, phone)
        if consultation_fee <= 0:
            raise InvalidFeeException("Fee must be greater than 0")
        self.doctor_id = doctor_id
        self.specialization = specialization
        self.__consultation_fee = consultation_fee

    def get_consultation_fee(self):
        return self.__consultation_fee

    def set_consultation_fee(self, fee):
        self.__consultation_fee = fee

    def display_details(self):
        print(f"Doctor ID: {self.doctor_id}, Name: {self.name}, Specialization: {self.specialization}, Fee: {self.__consultation_fee}")

class Patient(Person):
    def __init__(self, patient_id, name, age, phone, disease):
        super().__init__(patient_id, name, age, phone)
        self.patient_id = patient_id
        self.disease = disease
        self.admission_status = "Admitted"
        self.__medical_history = []

    def add_medical_history(self, treatment):
        self.__medical_history.append(treatment)

    def get_medical_history(self):
        return self.__medical_history

    def display_details(self):
        print(f"Patient ID: {self.patient_id}, Name: {self.name}, Disease: {self.disease}, Status: {self.admission_status}")

doctors = {}
patients = {}
appointments = []
diseases = set()
revenue = 0

def add_doctor():
    did = input("Doctor ID: ")
    if did in doctors:
        print("Doctor already exists")
        return
    doctors[did] = Doctor(
        did,
        input("Name: "),
        int(input("Age: ")),
        input("Phone: "),
        input("Specialization: "),
        float(input("Consultation Fee: "))
    )
    print("Doctor added successfully")

def add_patient():
    pid = input("Patient ID: ")
    if pid in patients:
        print("Patient already exists")
        return
    disease = input("Disease: ")
    patients[pid] = Patient(
        pid,
        input("Name: "),
        int(input("Age: ")),
        input("Phone: "),
        disease
    )
    diseases.add(disease)
    print("Patient added successfully")

def view_doctors():
    for d in doctors.values():
        d.display_details()

def view_patients():
    for p in patients.values():
        p.display_details()

def search_doctor():
    did = input("Doctor ID: ")
    if did not in doctors:
        raise DoctorNotFoundException("Doctor not found")
    doctors[did].display_details()

def search_patient():
    pid = input("Patient ID: ")
    if pid not in patients:
        raise PatientNotFoundException("Patient not found")
    patients[pid].display_details()

def book_appointment():
    aid = input("Appointment ID: ")
    did = input("Doctor ID: ")
    pid = input("Patient ID: ")
    date = input("Date: ")
    time = input("Time: ")

    if did not in doctors:
        raise DoctorNotFoundException("Doctor not found")
    if pid not in patients:
        raise PatientNotFoundException("Patient not found")

    for a in appointments:
        if a["doctor_id"] == did and a["date"] == date and a["time"] == time:
            raise AppointmentAlreadyExistsException("Slot already booked")

    appointments.append({
        "appointment_id": aid,
        "doctor_id": did,
        "patient_id": pid,
        "date": date,
        "time": time
    })
    print("Appointment booked successfully")

def view_appointments():
    for a in appointments:
        print(a)

def add_treatment():
    pid = input("Patient ID: ")
    patients[pid].add_medical_history(input("Treatment: "))

def view_history():
    pid = input("Patient ID: ")
    print(patients[pid].get_medical_history())

def generate_bill():
    global revenue
    pid = input("Patient ID: ")
    fee = next(iter(doctors.values())).get_consultation_fee()
    med = float(input("Medicine Charges: "))
    lab = float(input("Lab Charges: "))
    total = fee + med + lab
    revenue += total
    print("Total Bill =", total)

def discharge():
    pid = input("Patient ID: ")
    patients[pid].admission_status = "Discharged"
    print("Patient discharged successfully")

def reports():
    print("Doctors:", len(doctors))
    print("Patients:", len(patients))
    print("Appointments:", len(appointments))
    print("Diseases:", diseases)
    print("Revenue:", revenue)

while True:
    print("\n1.Add Doctor 2.Add Patient 3.View Doctors 4.View Patients")
    print("5.Search Doctor 6.Search Patient 7.Book Appointment")
    print("8.View Appointments 9.Add Treatment 10.View History")
    print("11.Generate Bill 12.Discharge Patient 13.Reports 14.Exit")

    ch = input("Enter choice: ")

    try:
        if ch == "1": add_doctor()
        elif ch == "2": add_patient()
        elif ch == "3": view_doctors()
        elif ch == "4": view_patients()
        elif ch == "5": search_doctor()
        elif ch == "6": search_patient()
        elif ch == "7": book_appointment()
        elif ch == "8": view_appointments()
        elif ch == "9": add_treatment()
        elif ch == "10": view_history()
        elif ch == "11": generate_bill()
        elif ch == "12": discharge()
        elif ch == "13": reports()
        elif ch == "14": break
        else: print("Invalid choice")
    except Exception as e:
        print(e)
