print("Exercise 1")

#Exercise 1: creating a class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = Person("Fleinchryunsmarlwinflopoerty", 26)

print("Name:",person1.name)
print("Age:",person1.age)

print("")
print("Exercise 2")

#Exercise 2: Apply Encapsulation
class Person:
    def __init__(self, name, __age):
        self.name = name
        self.__age = __age

    def get_age(self):
        return self.__age

person1 = Person("Fleinchryunsmarlwinflopoerty", 26)

print("Name:",person1.name)
print("Age:",person1.get_age())

#Reflection: Its better to access __age through get_age because it is a private attribute
#and cannot be accessed directly, it is also easier to do so.

print("")
print("Exercise 3")

#Exercise 3: Apply Inheritance
class Person:
    def __init__(self, name, __age):
        self.name = name
        self.__age = __age

    def get_age(self):
        return self.__age
    
class Student(Person):
    def __init__(self, name, __age):
        super().__init__(name, __age)

    def study(self):
        print(f"{self.name} is studying.")


person1 = Person("Fleinchryunsmarlwinflopoerty", 26)

print("Name:",person1.name)
print("Age:",person1.get_age())
print(person1.name, Student(person1.name, person1.get_age()).study())


print("")
print("Exercise 4")

#Exercise 4: Create the Teacher class
class Person:
    def __init__(self, name, __age):
        self.name = name
        self.__age = __age

    def get_age(self):
        return self.__age
    
class Student(Person):
    def __init__(self, name, __age):
        super().__init__(name, __age)

    def study(self):
        print(f"{self.name} is studying.")

class Teacher(Person):
    def __init__(self, name, __age):
        super().__init__(name, __age)

    def teach(self):
        print(f"{self.name} is teaching.")

person1 = Student("Fleinchryunsmarlwinflopoerty", 26)
person2 = Teacher("Job", 30)

print("Name:",person2.name)
print("Age:",person2.get_age())
person2.name, Teacher(person2.name, person2.get_age()).teach()

print("")
print("Exercise 5 is lost in transmit")

print("")
print("Exercise 6")

from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def study(self):
        print(f"{self.name} is studying.")

    def role(self):
        return "is a Student"


class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def teach(self):
        print(f"{self.name} is teaching.")

    def role(self):
        return "is a Teacher"


try:
    p = Person("Test", 40)
except TypeError:
    pass

person1 = Student("Fleinchryunsmarlwinflopoerty", 26)
person2 = Teacher("Job", 30)

print("Name:", person1.name)
print("Age:", person1.get_age())
person1.study()
print(person1.name, person1.role())

print()

print("Name:", person2.name)
print("Age:", person2.get_age())
person2.teach()
print(person2.name, person2.role())