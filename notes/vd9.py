#importing modules
'''
import my_module as mm #this is used so that we can write mm instead of my_module everytime calling any function from it

courses = ['math', 'physics','history', 'compsci']

index = my_module.find_index(courses, 'math') #to call a function from module we need to first state the module and then .callfunction

#we can also write it as index = mm.find_index(courses, 'math')

print(index)

from my_module import find_index     #when this is used we can directly call the function without stating the module name before using it

#but this approach will only give us access to that specific function form the module this will not include the test string for that we have to write
from my_module import find_index, test   #now the test string is also imported

'''#we can also say'''
'''from my_module import find_index as fi #now we can call this funtion just by writing fi


courses = ['math', 'physics','history', 'compsci']
index = fi(courses, 'math')

print(index)'''


'''from my_module import *''' #this is used to import everything form the module but this is not prefered because then we dont know when an error occur that the error is caused by something in the module or in the program that we are writing

#when we import some module it checks multiple locations and the locations that it checks is in a list called sys.path
'''
import sys

print(sys.path)     #these are all the directories on my computer where python looks for modules when we run an import'''

#to use a module that is not in any of these locations we can append the location of directory in which the module is present into sys.path (its important that its imported before)

'''sys.path.append('this is the locaiton of th folder')
'''
#but this is not the best way to do this because we are pinning this directory before our other imports in sys.path and in case of error we need to manually change all the files with this path

#so we can make this change in the next place sys.path looks that is python path environment variables-----------------learn how to change environment variables

#for windows this can be done by going to changing environment variables and add a new path named  PYTHONPATH and then the location of folder

#after chaning the environment variables or sys.path file we can axcess these modules even in terminal

#after 1 checking the current directory 2the added directory from path variables 3it checks the standard library and this is extremely useful '''


import random # we are importing modules from standard library of python

courses = ['math', 'physics','history', 'compsci']

random_courses = random.choice(courses)
print(random_courses)

#some important and basic standard lib modules

import math   #used to some common math application like conversion of degree and rad

import datetime
import calendar

today = datetime.date.today()
print(today)

year = 2003

print(calendar.isleap(year))

import os #gives axcess to underlying operating system

print(os.getcwd()) #this will give current working directory

#this gives us ability to scan file system, create and delete files

print(os.__file__) #this gives the location of the file (here os) on the file system

