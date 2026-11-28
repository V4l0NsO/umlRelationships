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

#Exercise 7: Apply Abstraction
from abc import ABC, abstractmethod


# Exercise 7: Apply Abstraction
print("")
print("Exercise 7")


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


class Principal(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def manage_school(self):
        print(f"{self.name} is managing the school.")

    def role(self):
        return "is the Principal"


person1 = Student("Fleinchryunsmarlwinflopoerty", 26)
person2 = Teacher("Job", 30)
person3 = Principal("Blankinsokpeirnsikaleosn", 40)

print("Name:", person1.name)
print("Age:", person1.get_age())
person1.study()
print(person1.name, person1.role())

print("")

print("Name:", person2.name)
print("Age:", person2.get_age())
person2.teach()
print(person2.name, person2.role())

print("")

print("Name:", person3.name)
print("Age:", person3.get_age())
person3.manage_school()
print(person3.name, person3.role())


# Exercise 8: Add a Guidance Counselor
print("")
print("Exercise 8")


class GuidanceCounselor(Person):
    def __init__(self, name, age):
        super().__init__(name, age)

    def role(self):
        return "is a Guidance Counselor"

    def assist_students(self):
        print(f"{self.name} is assisting students.")

counselor1 = GuidanceCounselor("PearSON", 35)

print("Name:", person1.name)
print("Age:", person1.get_age())
person1.study()
print(person1.name, person1.role())

print("")

print("Name:", person2.name)
print("Age:", person2.get_age())
person2.teach()
print(person2.name, person2.role())

print("")

print("Name:", person3.name)
print("Age:", person3.get_age())
person3.manage_school()
print(person3.name, person3.role())

print("")
print("Name:", counselor1.name)
print("Age:", counselor1.get_age())
print(counselor1.name, counselor1.role())
counselor1.assist_students()

print("")
print("Exercise 9")

student_obj = Student("Fleinchryunsmarlwinflopoerty", 26)
teacher_obj = Teacher("Job", 30)
principal_obj = Principal("Blankinsokpeirnsikaleosn", 40)
counselor_obj = GuidanceCounselor("Maya", 35)

people = [student_obj, teacher_obj, principal_obj, counselor_obj]

for person in people:
    print(f"{person.name} (Age: {person.get_age()}) {person.role()}.")

print("")
print("Reflection")

print("How does encapsulation protect information in the Person class?")
print("- It does so by making age private through __age, which makes it " \
"unaccessible directly or accidentaly overwritten and only being able to " \
"get/edit the age using public methods like get_age")

print("")
print("How does Student inherit features from Person?")
print("- Student is defined as class student(Person), which makes Person its parent class, " \
"thus, being able to inherit its features")

print("")
print("Why can role() produce different results for different objects?")
print("- Due to Polymorphism where each subclass has the same function but defined differently")

print("")
print("Why is Person made an abstract class?")
print("- Because Person represents a general concept rather than a school role that should exist on its own")

print("")
print("How do the four pillars work together in this program?")
print("- Abstraction sets up the class where every subclass inherits from. Inheritance enables the subclass" \
"to share the Person class's features. Encapsulation keeps some information safe like age. Polymorphism allows" \
"a feature (role) to have different answers depending on the subclass")