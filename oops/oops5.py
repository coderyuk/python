# magic methods

# these are also called dunder methods because they have double underscore on both sides


class Employee:
    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + "." + last + "@email.com"
        self.pay = pay

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amt)

        # if we use str and have not defined it then its retuns repr as a fallback
        # a good rule of thumb is to try to display something that you can copy and paste bacck in to pyhton code that will recreate that object

    def __repr__(self):
        return f"Employee('{self.first}', '{self.last}', {self.pay})"

    # this is what it will return if now we print some object with class Employee   meaning the output of this statement will be equal to the object we called it on we can call it using print(object with thsi class)       print will only return this untill we have not defined a str function as a fallback

    # to call it directly use repr and str for the other or just print for str
    #

    def __str__(self):  # this is meant to be more readable to the end user
        return f"{self.fullname()} - {self.email}"

    # this is so that using the __add__ method on 2 Employee objects we get the addition of there pays

    def __add__(self, other):
        return self.pay + other.pay

    def __len__(self):
        return len(self.fullname())


# this returns total number of leters in there fullname on uisng len(emp_2) or on calling it __len__() on the emp_2


emp_1 = Employee("Corey", "Schafer", 50000)
emp_2 = Employee("Test", "Employee", 60000)

# print(emp_1 + emp_2)

print(len(emp_1))

print(repr(emp_1))
print(str(emp_1))
print(emp_1)

# or we can directl call them using emp_2.__repr__   or emp_2.__str__

# string and integers use these dunder methods that they have to preform arthematic operations

print(int.__add__(1, 2))
print(str.__add__("a", "b"))

# len is also the __ mehtod

print(len("test"))
print("test".__len__())
# so if we want this len function /method to work on our object we have to create this __len__ method inside the class
