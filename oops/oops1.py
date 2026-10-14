# data and funtions that are associated with a perticular class we call them attributes and methods


# instance variables and class variables
# instance variables contain data that is unique to each instance


class student:
    pass


s = student()

# we can manuallly create instance variables for each student
#
# s.first = "ryuk"
# s.last = "coder"
# s.email = "coder@mail.com"
# s.pay = 20000
#
# if we are using class htis way there is not much use to it now we are going to use the init method


class teacher:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = last + "@mail.com"
        # we can use self.firstname = first we just put that value to something
        # note---self is the instance and all the other things as arguments  when we create the s or the acual object the instance is going to pass automatically so we only need to tell the arguments

    def fullname(self):
        return f"{self.first} {self.last}"


t = teacher("ravi", "verma", 1000)

print(t.fullname())
print(teacher.fullname(t))

# when we call the method using t (instance) we dont need to pass in  self it does it automatically
# when we call the method on a class it doesnt know what instance we want to run that method with so we do have to pass in that instance
# the second case is what is acually happening when we wriite out the first code
