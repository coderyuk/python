#if statement --------

#comparisons------ i know all except --- object identity 'is'

#if|elif|else        thereis nothing like switch statement like c

#boolean operations ----and| or| not

user = 'admin'
logged_in = True

if user == 'admin' and logged_in:
  print('admin page')
else:
  print('try again!')

#not is used to reverse a boolean it changes true to a false and false to a true

if not logged_in:
  print('loggedin')
else:
  print('try again!')

#is comparison checks if the objects are same object in memory

a = [1, 2, 3]

b = [1, 2, 3]

print(a == b)
print(a is b)#false because 2 different objects in memory

#we can print there locations which built in id function

print(id(a))
print(id(b))
c = a

print(a is c) # is means id(a) == id(c)

# false values in python

#false
#none
#zero of any numeric type
#any empty sequence ---'',(),[]
#any empty mapping ---{}

condition = False # we can use anything above

if condition:
  print('its true')
else:
  print('its false')

#everything else is going to be evaluated to true

