#file objects
   ####f = open('text.txt')  #this is used to call for the file in python this file is in the same directory otherwise we need to list the path of the file

#more on paths in os module video

#open command gives us options--if we dont specify then bydefault it assumes it to read the file

f = open('file.txt', 'r')   #now the file is open
# this w means that we want to write to the file--Opens for writing. Overwrites existing content or creates a new file.
#if this was r then that means read
#a is to appending to a file---Opens for writing. Adds data to the end without deleting old content.
#r+ to read and write to a file

#x--'x'	Exclusive	;Creates a new file. Fails if the file already exists.

# and how the cursor (the pointer that tracks where you are in the file) behaves.

print(f.name) #this gives the name of the file

print(f.mode) #this will give mode with which the file is open like r w r+ etc

f.close() #this will close the file


#when we do this then we need to explicitly remember to close the file ----if we dont close the file then we can end up leaks that cause us to runover the maximum allowed file discriptor on the system and the application could through up an error






#we are now going to use a context manager -better then the first way

with open('file.txt', 'r') as f:
  #the benefit of these context managers is that they allow us to work on the file and write the code in this block and we dont have to close the file it will close automatically when we leave this block of code and it will also close when this is anysort of exceptions
  pass

#you have access to this f file object variable outside of this context manager but the file will just be closed

print(f.closed)

#print(f.read()) this will give a valueError and say i/o file is closed

#now we are going to learn how to look at the contents of the file from within the context manager

'''
with open('file.txt', 'r') as f:
  f_contents = f.read()
  print(f_contents)# this will read all the contents of the file this is ok for a small file
'''
#but in case we have a large file and we dont want to load all of the content of that file into memory

#some other methods of reading file contents other  than f.read


with open('file.txt', 'r') as f:
  #f_content = f.readlines() #put all lines as different elements in a list

  #f_conten = f.readline()  #gives the first line of the file

  #print(f_conten)
  #print(f_content)

  #f_conten = f.readline()  #everytime this command runs it gives the next line

  #print(f_conten, end='') #this is so that the next line doesnt start with a space as by default it starts with a new line
  #this still doesnt help with reading expremely large files
  '''
  for line in f:
    print(line, end='')   #this is efficient as we are not reading all of the contents of the file at once
    #so its not a memory issue we have to worry about
  '''
  #f_contents = f.read(100)
  #print(f_contents)

  # this will print the first 100 characters running this command again will give the next 100 characters and so on,

  #when we reach the end of the string then the read statment will just return a empty string so nothing will happen

  sizetoread = 10

  f_content = f.read(sizetoread)
  print(f.tell()) #this will tell the position where we are at

  #we can see the current position with f.tell

  f.seek(0) #this can be used to set the position and now it is set to 0    meaning the f_content is reset and will start again from the begaining
'''
  while len(f_content) > 0:
    print(f_content, end='@')
    f_content = f.read(sizetoread)
'''

  #writing to file --- trying to write in read mode will give error



with open('file2.txt', 'w') as f:
  pass #if we put just the name and the file dont exist than it will create the file


with open('file2.txt', 'w') as f:
  f.write('test')
  f.seek(0)
  #this will rest the pointer to zero and the next write will overwrite the original text after 0
  f.write('this is nota test')

#---------creating a copy of file

with open('file.txt', 'r') as rf:
  with open('test_copy.txt', 'w') as wf:
    for line in rf:
      wf.write(line)

#trying to copy a picture
#for this we are going to be reading and writing bytes use rb and wb

with open('berserk.png', 'rb') as rf:
  with open('berserkcopy.png', 'wb') as wf:

    for line in rf:
      wf.write(line)
      #sometimes you need more control so instead of doing this line by line lets go it chunk size wise


with open('berserk.png', 'rb') as rf:
  with open('berserkcopy.png', 'wb') as wf:
    chunk_size = 4096
    rf_chunck = rf.read(chunk_size)
    while len(rf_chunck) > 0:
       wf.write(rf_chunck)
       rf_chunck = rf.read(chunk_size)
