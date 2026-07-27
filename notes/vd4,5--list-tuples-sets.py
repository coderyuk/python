#lists

courses = ['math', 'physics', 'compsci']

print(courses)

print(len(courses))

print(courses[0]) #using indix to get item in list

#getting a index not in list wil get a indexerror
print(courses[-1])#give the last item in list


print(courses[0:2])    #gets all the values from 0 to 1 and does not included index 2

#[:2]         will start from 0
#[1:]         will start form  1 and go to end

#--------detailed video on sclicing check it out ---------



#list methods

#add item to end of list

courses.append('art')

print(courses)

#insert to specify whereto add the item

courses.insert(0, 'me')#0 is the location and next is the value we want to insert there this pushes the values to the right
print(courses)

#how to add items form 2 lists we cant use insert because it will just import the list as a element

#extend method
new_list = ['1', '2', '3']

courses.extend(new_list) #adds the values from our new list to our orginal list


print(courses)

#removing items

courses.remove('1')

item_removed = courses.pop() #by default removes the last item form the list  and it returns the value that it removes
print(item_removed)
print(courses)


#different ways of sorting our list

courses.reverse()
#this will reverse the list

courses.sort()
#this will sort the list alphabatically and numbers in ascending order


print(courses)

#we can get the decending order or reverse of sortedlist by add a reverse attribute


courses.sort(reverse=True)

#all these methods work on the list itself and change the list but if we want to keep the list same and work with it we can use sorted function this returns the sorted list but doesnt change the list itself

sorted_list = sorted(courses)

num = [1, 2, 6, 3, 55]
print(min(num))
print(max(num))

print(sum(num))


#finding index of  specific item inlist

print(num.index(55))#we get a value error if the itemis not in the list
#use 'item' if not a number


#to just check if the item is in the list use
print(55 in num) #returns true or false


names = ['y', 'a', 'aa', 'abs', 'last']

for name in names:
  print(name) #this name can be anything it means the item in list
#by default print uses a new line

#to aslo find the index of the item in python we use enumerate

for index, name in enumerate(names):
  print(index, name)
#this will print the index and there items

for index, name in enumerate(names, start=1):
  print(index, name)
#this willstart the indexing from 1 just change the 0 to 1

#converting our list into string separated by a certain value

#for this we will use our string method and pass in the list as the argument

names_string = ', '.join(names)
print(names_string)

#reversing this and converting a  string back into a list

new_names = names_string.split(', ')

print(new_names)

#-------tuples

#tuples are immutable meaning they can not be changes like lists

tuples = ('1', '234234jkajdkf', 'lastone')
#tuples[1] = 'not1' will resultin a error because the items can not be changed in tuples and so they have less methods in comparison to lists

print(tuples)


#sets ----------they are unordered (typelists) and will throw away any dublicates
#its used to check if a value is part of the set this is called a membership test

listss = {1, 12, 22, 321, 23}
print(1 in listss)
# this can also be done for lists and tuples but sets are optamized for this

#they are really useful in determining what values they share or dont share with other sets

listsss = {234, 1, 123, 23, 111, 22}

print(listss.intersection(listsss)) #this gives the elements that are present in both the sets
print(listss.difference(listsss)) #this gives the elements in sets that are not in sets
print(listss.union(listsss)) #this will give us all the elements together

#empty list and tuples can be created list() tuple() or by using there brackes but empty sets can only be created by emptyset = set() and not emptyset = {} because that means dict and not a set

#----------dictionaries---------

dictionary = {'key': 'value', 'name': 'ryuk', 'courses': courses}
print(dictionary)
print(dictionary['key']) #this will give the value of that specific key form that dictionary
#if we try to get a value for  key that doesnt exist we will get a keyerror
#print(dictionary['namessss']) this will give keyerror so we can use get to get the value and if it doesnt exist it returns none and not a error

print(dictionary.get('something'))
print(dictionary.get('somename' 'notfound')) #this will return not found if the there is no value

dictionary['phone'] = '32412345234' #this is used to add and update entries inside a dictionary

#use update to change and add entries all at once
dictionary.update({'namesss': 'ryuk', 'agg': '67'})

print(dictionary)

#deleting a key

del dictionary['namesss']

#we can also remove using pop and but it will return that value

name = dictionary.pop('name')
print(dictionary)
print(name)

print(len(dictionary)) #this gives us the number of keys in dictinary
print(dictionary.keys()) #this will give us all the keys in dictionary

print(dictionary.items()) #this will give us keys and the values

for key in dictionary:
  print(key) #this will give only the keys

for key, value in dictionary.items():

  print(key, value)

  #this will give both key and values


