
message = 'ryuk\'s message'
#use backslash to use ' and or use ""

# use 3 "" to create multi line string

new_msg = """ now i can
write in multiple lines"""

print(new_msg)
print(message)

#use len(string) to find the length of the string

print(len(new_msg))

#use the index to sting to print specific messages' use : to get the range in index and print any numbers form a string


print(message[2])
print(message[2:5]) #the first index is inclusive but the last index is not included
#if we [:3] we will get 0 to 3 and this doesnot include 3 and similarly if we use [5:] it will go from 5 to last index

#---===========this is called sclicing and we you want you can learn more -------------


# method and funtion---- are basically the same thing a method is a funtion that belong to a object


#all the data types in python have methods attached to them and how we are going to study them ; starting with string

#sting methods

print(message.lower()) #sets all the characters to lower case

# and same for uppercase just use upper

#use count to count the number of string character or words

print(message.count('s'))


#use find to find the index of a string character or word
print(message.find('s')) #returns -1 if it is unable to fing the string


name = 'ryuk 5kills man'

name.replace('man', 'baby')        #it doesnot work we need to place/assign it to a new varibale for it work

new_name = name.replace('man', 'lets goo')

print(name)
print(new_name)
 #we can even set the new variable to a older version of itself like name = name.replace('man', 'lets gooo')


#different    ways to add stings in python

message1 = name + 'always wins' + new_name


print(message1)


name = 'ryuk'

added_string = name

 #print(added_string)

#when we have a lot of characters then we can use a formated string
#we can use palce holder here

other_things = 'yooo'

message = '{}, is my name. {}'.format(name, other_things)
print(message)

#detailed video on string formating

#using f string is also possible now after python 3.2 versions

fmessage = f'{name}, is my name. {other_things.upper()}'
#you can write code inside the place holder which is good

print(fmessage)

print(dir(fmessage))
#this will print all the attributes and methods that we can use and then print them.

print(help(str))#this will tell us about all the string commands
print(help(str.lower))#this will show the detail of this specific comment in string



