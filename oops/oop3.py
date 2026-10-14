# class methods and static methods


class Employee:
    num_of_emps = 0
    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + "." + last + "@email.com"
        self.pay = pay

        Employee.num_of_emps += 1

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amt)

    @classmethod  # this is aultering the functionaly of our method to where now we receive the class as our first argument instead of the instance             just like the common convension we used for instance as --self we are going touse cls for class
    def set_raise_amt(cls, amount):
        cls.raise_amt = amount

    @classmethod  # using it as an alternative constructor------------- a constructor is a special function or method automatically invoked when a new object of a class is created         usually they start with from but that is a convension
    def from_string(cls, emp_str):
        first, last, pay = emp_str.split("-")
        return cls(first, last, pay)

    # when we call this from_string method it going to return a instance from the class
    @staticmethod  # this is just like using a normal funtion we use this when the funtion is not talking in the class or the instance as the argument we palce this inside the class beacuse it has somelogicl corelation to the class
    def is_workday(day):
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True


emp_1 = Employee("Corey", "Schafer", 50000)
emp_2 = Employee("Test", "Employee", 60000)

Employee.set_raise_amt(
    1.05
)  # this is going to set the raise_amt to 1.05 for the class meaning all he instance without this instance variable are going to be using 1.05
# this set it class beacuse we used a classmethod wiht cls as the first argument   same as in if we use apply_raise it takes in self the first argument and performs the method on it

# writing this Employee.set_raise_amt(1.05)  is the same as writng Employee.raise_amt = 1.05 but now we are using this class method to do the same thing j
# running a classmethod from an instance is still going to  change the classs variable meaing gong to change it but using it like this is not common

print(Employee.raise_amt)
print(emp_1.raise_amt)
print(emp_2.raise_amt)

emp_str_1 = "John-Doe-70000"
emp_str_2 = "Steve-Smith-30000"
emp_str_3 = "Jane-Doe-90000"

first, last, pay = emp_str_1.split("-")

# new_emp_1 = Employee(first, last, pay)
new_emp_1 = Employee.from_string(emp_str_1)

print(new_emp_1.email)
print(new_emp_1.pay)

import datetime

my_date = datetime.date(2016, 7, 11)

print(Employee.is_workday(my_date))
