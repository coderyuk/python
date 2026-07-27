#break and continue

nums = [1, 2, 3, 4, 5]

for num in nums:
  if num == 3:
    print('found')
    continue  #this will skip all the other commands after this meaning this number will not be printed here and will just continue with the other numbers
  print(num)

for num in nums:
  if num == 3:
    print('found')
    break        #this will break out of the for loop and next numbers will not be checked
  print(num)

#nested lists

for num in nums:
  for letter in 'abs':
    print(num, letter)


#go through a loop a certain number of times use---range (built in function)

for i in range(10):
  print(i)
#this will start form 0 and go to 9


for i in range(1, 11):
  print(i)
#this will start form 1 and go to 10


#while loops ----for loops go until a certain condition is met but while loops will go for a specific number of reiterations

x = 0

while x < 12:
  print(x)
  x += 1

x = 0

while x < 12:         #while True ---infinte loop need a break statement to stop the loop
  if x == 5:
    break             # to stop a infinte loop in most operating systems u can use ctrl c
  print(x)
  x += 1





