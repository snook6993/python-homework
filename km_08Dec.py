class Person:
    school = "Technortal"

    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Encapsulation: private attribute

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be greater than 0")

    def introduce(self):
        print(f"I am {self.name}, {self.__age} years old, from {self.school}.")


class Student(Person):  # Inheritance
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):  # Polymorphism: overrides introduce()
        super().introduce()
        print(f"I am a student learning {self.course}.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):  # Polymorphism: overrides introduce()
        super().introduce()
        print(f"I am a teacher. I teach {self.subject}.")


student = Student("Kyle", 25, "Python")
teacher = Teacher("Sir Phone", 30, "Python OOP")

for person in [student, teacher]:
    person.introduce()
    print("-----")

student.set_age(-5)   # Rejected
student.set_age(26)   # Accepted
print(f"{student.name} is now {student.get_age()} years old")