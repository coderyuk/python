def hello_func():
  pass

#we cant leave it empty

hello_func()

def printfunc():
  print('hello')

printfunc()

#DRY dont repeat your code

def newfun():
  return 'helo'

print(newfun().upper())

def great(greeting, name = 'ryuk'):
  #this ryuk is deafult value now if no input is provided when the function is called name will be taken as ryuk
  return '{} helo, {}'.format(greeting, name)



print(great('yoo', name = 'notryuk'))

#the greeting variable doesnt effect any variable outside of the function and its scope is only local to the functionl

#your required positional arguments have to come before your keyword arguments

def student_info(*args, **kwargs):#this variable are convensions but the stars are not
  print(args)
  print(kwargs)

#this allows us to accept an arbitrary number of position or keyword argument

student_info('math', 'physics', name = 'ryuk', age = 22)
#the args is a tuple and kwargs is a dictionary

#this can also be used to unpack our lists and dictionary

subjects = ['math', 'physics']
student = {'name': 'ryuk', 'age': 22}

student_info(subjects, student) #both will be used as positional arguments and will not be openned


student_info(*subjects, **student)  #this will unpack
