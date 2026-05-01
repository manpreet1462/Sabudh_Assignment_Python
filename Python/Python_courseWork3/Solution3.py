# task3_teacher.py

from abc import ABC, abstractmethod

# ---------------- Base Abstract Class ----------------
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

    @abstractmethod
    def work(self):
        pass

    @staticmethod
    def is_adult(age):
        return age >= 18


# ---------------- Employee Class ----------------
class Employee(Person):
    _counter = 0

    def __init__(self, name, age, gender, address, salary):
        super().__init__(name, age, gender, address)
        Employee._counter += 1
        self.__employee_id = f"EMP{Employee._counter:02d}"
        self._salary = salary

    @property
    def employee_id(self):
        return self.__employee_id

    @property
    def counter(self):
        return Employee._counter

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        self._salary = value

    def increase_salary(self, amount):
        self._salary += amount

    def decrease_salary(self, amount):
        self._salary -= amount

    def work(self):
        return f"{self.name} is working with Employee ID {self.__employee_id}"

    def __del__(self):
        Employee._counter -= 1


# ---------------- Teacher Class (Multiple Inheritance) ----------------
class Teacher(Employee, Person):
    _counter = 0

    def __init__(self, name, age, gender, address, salary, subjects=None):
        super().__init__(name, age, gender, address, salary)
        Teacher._counter += 1
        self.__teacher_id = f"TEC{Teacher._counter:02d}"
        self.subjects = subjects if subjects else []

    @property
    def teacher_id(self):
        return self.__teacher_id

    @property
    def counter(self):
        return Teacher._counter

    # override employee_id to raise error
    @property
    def employee_id(self):
        raise AttributeError(f"{self.__class__.__name__} object has no attribute 'employee_id'")

    def add_subject(self, subject):
        self.subjects.append(subject)

    def remove_subject(self, subject):
        if subject in self.subjects:
            self.subjects.remove(subject)

    # override abstract method (polymorphism)
    def work(self):
        return f"{self.__class__.__name__} ID {self.__teacher_id}, Subjects: {', '.join(self.subjects) if self.subjects else 'None'}"

    def __del__(self):
        Teacher._counter -= 1


if __name__ == "__main__":
    t1 = Teacher("Alice", 35, "Female", "London", 60000, ["Math", "Science"])
    t2 = Teacher("Bob", 40, "Male", "Paris", 55000)

    print(t1)
    print("Teacher ID:", t1.teacher_id)
    print("Subjects:", t1.subjects)
    print(t1.work())

    t2.add_subject("History")
    t2.add_subject("English")
    print("After adding subjects:", t2.work())

    t2.remove_subject("History")
    print("After removing subject:", t2.work())

    print("Teacher Counter:", t1.counter)

    try:
        print(t1.employee_id)
    except AttributeError as e:
        print("Error:", e)

    del t1
    print("Teacher Counter after deleting t1:", t2.counter)
