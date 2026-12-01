class Student:
    school = "Technortal"                 # class attribute: same for every student

    def __init__(self, name, age, course):
        self.name = name                  # instance attributes: different per student
        self.age = age
        self.course = course

    def introduce(self):
        print(f"Hi, I am {self.name}. I am {self.age} years old.")
        print(f"I am learning {self.course} at {Student.school}.")


studentOne = Student("Kyle", 25, "Python")
studentTwo = Student("Thinzar", 23, "Python")

studentOne.introduce()
studentTwo.introduce()

print(f"Student one name is {studentOne.name}")
print(f"Student two age is {studentTwo.age}")
print(f"Both students study at {Student.school}")