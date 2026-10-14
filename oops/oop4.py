#inheritance

class Employee:

    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + '.' + last + '@email.com'
        self.pay = pay

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amt)

# these are subclasses and have all the methods and attributes inherited from the main class
class Developer(Employee):
    raise_amt = 1.10       # by changing this raise_amt in the Developer subclass it doesnt have any effect on the employee class we had so we can make changes to our subclass wihtout worrrying about our parent class breaking

    def __init__(self, first, last, pay, prog_lang):  #if we want to add more arguments to our subclass which we dint have in our parent class
        super().__init__(first, last, pay)             #super().__init__ is going to pass all these arguments to our parent class and the parent class is going to handle all that this helps in preventing repetiion of code 
        #this is going to let the parent class init method handle these 
        self.prog_lang = prog_lang     # we define other arguemnts that we wanted to define but didnt  have inour parent class or that we want to be  differnet


class Manager(Employee):

    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullname())


dev_1 = Developer('Corey', 'Schafer', 50000, 'Python')
dev_2 = Developer('Test', 'Employee', 60000, 'Java')

mgr_1 = Manager('Sue', 'Smith', 90000, [dev_1])

print(mgr_1.email)

mgr_1.add_emp(dev_2)
mgr_1.remove_emp(dev_2)

mgr_1.print_emps()

#isinstance()   #this is a build in command that lets us know if give is the instance of the class listed  this retuns true or false

print(isinstance(mgr_1, Developer))

#we also have issubclass() function this is going to tell us if the given class is the subclasses of the other class given
