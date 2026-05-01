# task2_employee.py

from abc import ABC, abstractmethod

# Abstract base class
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


# Employee class with single inheritance + encapsulation
class Employee(Person):
    _counter = 0  # class variable

    def __init__(self, name, age, gender, address, salary):
        super().__init__(name, age, gender, address)
        Employee._counter += 1
        self.__employee_id = f"EMP{Employee._counter:02d}"  # private
        self._salary = salary  # protected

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

    def work(self):  # override abstract method
        return f"{self.name} is working with Employee ID {self.__employee_id}"

    def __del__(self):
        Employee._counter -= 1


if __name__ == "__main__":
    e1 = Employee("Alice", 30, "Female", "London", 50000)
    e2 = Employee("Bob", 28, "Male", "Paris", 45000)

    print(e1)
    print("Employee ID:", e1.employee_id)
    print("Salary:", e1.salary)
    print("Counter:", e1.counter)

    e1.increase_salary(5000)
    print("After increment:", e1.salary)

    e1.decrease_salary(2000)
    print("After decrement:", e1.salary)

    print(e1.work())
    print(e2.work())

    del e1
    print("Counter after deleting e1:", e2.counter)
