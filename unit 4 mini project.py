class Student:
    def __init__(self, roll, name, department, marks=None, attendance=0):
        self.__roll = str(roll)
        self.__name = name
        self.__department = department
        self.__marks = list(marks or [])
        self.__attendance = float(attendance)

    @property
    def roll(self): return self.__roll
    @property
    def name(self): return self.__name
    @property
    def department(self): return self.__department
    @property
    def marks(self): return list(self.__marks)
    @property
    def attendance(self): return self.__attendance

    def add_marks(self, mark):
        if not 0 <= mark <= 100: raise ValueError("Marks must be between 0 and 100.")
        self.__marks.append(float(mark))

    def average(self):
        return sum(self.__marks) / len(self.__marks) if self.__marks else 0

    def grade(self):
        a = self.average()
        if a >= 90: return "A+"
        if a >= 80: return "A"
        if a >= 70: return "B"
        if a >= 60: return "C"
        if a >= 50: return "D"
        return "F"

    def report(self):
        return f"{self.roll} | {self.name} | {self.department} | {self.average():.2f} | {self.grade()} | {self.attendance}%"

class ScholarStudent(Student):
    def eligibility_message(self):
        return "High performer" if self.average() >= 85 else "Regular academic status"

class AcademicSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, student):
        if student.roll in self.students: raise ValueError("Duplicate roll number.")
        self.students[student.roll] = student

    def search_student(self, roll):
        return self.students.get(str(roll))

    def delete_student(self, roll):
        return self.students.pop(str(roll), None)

    def display_all(self):
        for student in self.students.values():
            print(student.report())

def main():
    system = AcademicSystem()
    try:
        system.add_student(Student("101", "Aarav Sharma", "AIML", [88, 91, 84], 92))
        system.add_student(ScholarStudent("103", "Kabir Joshi", "CSE", [95, 89, 93], 97))
    except ValueError as e:
        print("Input error:", e)
    system.display_all()
    found = system.search_student("103")
    if found: print(found.report())
    special = ScholarStudent("104", "Anaya Kulkarni", "CSE", [92, 94, 90], 95)
    print(special.eligibility_message())

if __name__ == "__main__":
    main()
