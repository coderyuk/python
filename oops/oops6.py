# property decorators
#
# in the original code that we had
#         self.email = first + "." + last + "@email.com"
#         on changing the the first or last name after the first initialization would not result in the email being changed tho the names would change
#         one solution to fix this is make a email method instead but that would need us to go and change every fullname with fullname() or that method name
#         this is the reason we use the property decorators-------------the property decorator lets us define a method but lets us use it as an attribute so there will be no need to change the code where the fullname was being used as an attribute


class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def email(self):
        return f"{self.first}.{self.last}@email.com"

    @property
    def fullname(self):
        return f"{self.first} {self.last}"

    @fullname.setter  # this allows us to set/give value to fullname now we can use emp_1.fullname = 'name name'   to give / change the firstt and last name earlier this would have given us an error
    def fullname(self, name):
        first, last = name.split(" ")
        self.first = first
        self.last = last

    @fullname.deleter
    def fullname(self):
        print("Delete Name!")
        self.first = None
        self.last = None


emp_1 = Employee("John", "Smith")
emp_1.fullname = "Corey Schafer"

print(emp_1.first)
print(emp_1.email)
print(emp_1.fullname)

del emp_1.fullname
