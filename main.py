class Patient:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh
        self.__medical_history = []

    def add_medical_record(self, record):
        self.__medical_history.append(record)

    def get_basic_info(self):
        return f"{self.ism}, {self.yosh} yosh"

    def _get_medical_history(self): 
        return self.__medical_history


class Doctor:
    def __init__(self, ism):
        self.ism = ism

    def view_patient_data(self, patient):
        print(f"👨‍⚕️ Shifokor: {self.ism}")
        print(f"Bemorga oid barcha ma'lumotlar: {patient._get_medical_history()}")

    def add_diagnosis(self, patient, diagnosis):
        patient.add_medical_record(diagnosis)
        print(f"Tashxis '{diagnosis}' bemorning tarixiga qo‘shildi.")


class Receptionist:
    def __init__(self, ism):
        self.ism = ism

    def schedule_appointment(self, patient, time):
        print(f"📅 {patient.get_basic_info()} uchun uchrashuv vaqti: {time}")


p1 = Patient("Madina", 27)
doc = Doctor("Dr. Bek")
recept = Receptionist("Nodira")

recept.schedule_appointment(p1, "2025-11-14 10:00")
doc.add_diagnosis(p1, "Gripp tashxisi qo‘yildi")
doc.view_patient_data(p1)
