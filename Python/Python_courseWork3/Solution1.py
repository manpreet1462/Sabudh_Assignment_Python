

from abc import ABC, abstractmethod

# Abstract base class Person
class Person(ABC):
    def __init__(self, name, age, gender, address):
        super().__init__()
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Address: {self.address}"

    def greet(self, other_person):
        if isinstance(other_person, Person):
            print(f"Hello {other_person.name}! My name is {self.name}.")
        else:
            print("I can only greet another person!")

    @abstractmethod
    def work(self):
        pass

    @staticmethod
    def is_adult(age):
        return age >= 18


class Student(Person):
    def __init__(self, name, age, gender, address, student_id):
        super().__init__(name, age, gender, address)
        self.student_id = student_id

    def work(self):
        return f"{self.name} is studying with Student ID {self.student_id}."


class Employee(Person):
    def __init__(self, name, age, gender, address, employee_id):
        super().__init__(name, age, gender, address)
        self.employee_id = employee_id

    def work(self):
        return f"{self.name} is working as an employee with ID {self.employee_id}."


if __name__ == "__main__":
    s1 = Student("John", 20, "Male", "New York", "S123")
    e1 = Employee("Jane", 25, "Female", "California", "E456")

    print(s1)
    print(e1)

    print(s1.work())
    print(e1.work())

    s1.greet(e1)
    e1.greet(s1)

    print("Is 16 adult? ->", Person.is_adult(16))
    print("Is 21 adult? ->", Person.is_adult(21))
