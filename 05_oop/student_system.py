class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)

    def get_average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

if __name__ == "__main__":
    s = Student(101, "Alex")
    s.add_grade(88)
    s.add_grade(94)
    print(f"Average grade for {s.name}: {s.get_average():.1f}")
