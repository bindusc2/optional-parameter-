class Human:
     def __init__(self, name,age,salary = 0):
       self.name = name 
       self.age = age 
       self.salary = salary 
     def walk(self):
         print(f"{self.name} is walking")
s = Human("Swathi", 20)
print(s.salary)
s.walk()