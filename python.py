class Person:
    def __init__(self, name, idNumber):
        self.name = name
        self.idNumber = idNumber
    

    def display(self):
        return "Name: " + self.name + "\nID Number: " + str(self.idNumber)
    


class Employee(Person):
    def __init__(self, name, idNumber, salary, post):
        super().__init__(name, idNumber)
        self.salary = salary
        self.post = post


emp1 = Employee("jatin", "ji4251", 14500, "executive")
print(emp1.name)
print(emp1.idNumber)
print(emp1.salary)
print(emp1.post)
print(emp1.display())  




class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

x = Student("brie", "King", 2027)
x.printname()
print(x.graduationyear)



# import necessary packages
from abc import ABC, abstractmethod
# create a base class
class Animal(ABC):

    # abstract method
	# should be implemented by all sub-classes
	def move(self):
		pass

# sub classes
class Human(Animal):

	def move(self):
		print("I can walk and run")

class eagle(Animal):

	def move(self):
		print("I can fly")

class cat(Animal):

	def move(self):
		print("I can meow")

class Lion(Animal):

	def move(self):
		print("I can roar")
		
# Driver code
R = Human()
R.move()

K = eagle()
K.move()

R = cat()
R.move()

K = Lion()
K.move()

