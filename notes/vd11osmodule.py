#os module help us to interact with the underlaying operating system in several different ways
import os
from datetime import datetime

#print(dir(os)) #this will show all the attributes and methods in the module

print(os.getcwd()) #this will give us the current working directory
'''
os.chdir('/home/ryuk/Desktop/coderyuk') #this will change the working directory

print(os.getcwd())
'''

#print(os.listdir())
# #this will list the files---you can also pass a path in this but by default it will give the files of current working directory


#making folder on desktop

os.mkdir('osdir')
os.makedirs('osdir2')  # will make all the directories to get to the final

#like mkdir will not workon -- osdir/subdir because there is not osdir but makedir will create all the folders


#deleting have the same logic

os.rmdir('osdir')
os.removedirs('osdir2')

#rename a file or folder

#os.rename('file2.txt', 'notfile2.txt')

#all info about a file

print(os.stat('notfile2.txt')) #give all info

print(os.stat('notfile2.txt').st_size)    #gives us file size (bytes)

print(os.stat('notfile2.txt').st_mtime)   #gives us last modified time

#converting this time into human format

modtime = os.stat('notfile2.txt').st_mtime
print(datetime.fromtimestamp(modtime))

#to get directory tree

#os.walk('/home/ryuk/Desktop/coderyuk/python')
'''
for dirpath, dirnames, filenames in os.walk('/home/ryuk/Desktop/coderyuk'):
  print('currentpath:', dirpath)
  print('directories:', dirnames)
  print('files:', filenames)
  print()'''
#this can we used to search through all the files and find a specific file

#give environment variables
print(os.environ.get('HOME'))  #to get home environment variable info which would be location of user home directory

#to get a coustom file path ---make a file in home directory you might try

#filepath = os.environ.get('HOME') + 'filename.txt'
#the problem with this is that the slash at the end of the paths we get from the os.environ might we there or not be there at end so instead of this guess work we can use

filepath = os.path.join(os.environ.get('HOME'), 'filename.txt')  #this will combine the file path in correct way always
print(filepath)

#this will grab the filename of any path we are working on ---this doesnt have to be a real path
os.path.basename('/home/ryuk/filename.txt') #get the file name

os.path.dirname('/home/ryuk/filename.txt')  #will give the directory name

#if i want both of these

os.path.split('/home/ryuk/filename.txt')  #this give directory name first then file name


#to check if the file exist
print(os.path.exists('/home/ryuk/filename.txt'))

#some times temlperory files are stored without a extention to check if folder or not
print(os.path.isfile('/home/ryuk/filename.txt')) #true if file
#use isdir --- will give true if folder


print(os.path.splitext('/home/ryuk/filename.txt')) #this will split the path form the extension


#to see everthing in os.path dir use print(dir(os.path))
