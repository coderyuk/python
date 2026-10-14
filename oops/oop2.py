# class variable are the same for all the instances


class Employee:
    raise_amount = 1.04
    no_of_emp = 0

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + "." + last + "@email.com"
        self.pay = pay

        Employee.no_of_emp += 1  # this is going to raise the number of Employee number by 1 for each empl or instance added also we are not using self here beacuse ----- we used self in the raise code so that we could set the raise raise_amount different for each empl if we wanted to but here using self give us no such advantage as in  that case beacuse we would not like to have a different  empl count inside any of the instance or empl

    def fullname(self):
        return f"{self.first} {self.last}"

    def apply_raise(self):
        # self.pay = int(self.pay * raise_amount)
        # this above code is not doing to  work beacuse when excessing these ccall variable we need to access them througn the clsss it self or an instance of the class
        # self.pay = int(self.pay * Employee.raise_amount)
        self.pay = int(self.pay * self.raise_amount)


emp_1 = Employee("Corey", "Schafer", 50000)
emp_2 = Employee("Test", "Employee", 60000)

print(emp_1.pay)
emp_1.apply_raise()
print(emp_1.pay)

# we can access the class variable through both the class itself and the instance

Employee.raise_amount = 1.05  # this is going to update the raise_amount class variable itself meainng raise_amount will be changed for both the instances
emp_1.raise_amount = 1.06  # this going to create a new instance variable with the name raise_amount for the emp_1 instance and this willnot change the value of raise_amount for the other other instance or the class

# so now when we use self.raise_amount in the apply_raise it will use the instance variable raise_amount and not the class variable
# if we used the Employee.raise_amount in apply_raise it would have not changed
# also using self will allow any subclass to overwrite that constant if they wanted to
#
