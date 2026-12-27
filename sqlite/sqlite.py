import sqlite3
from employee import Employee

# now we need a connection oject that represents our database
# inside of the connect method we can either pass in a file where we want to store our data or we can even make a in memory database

# this is in memory db con = sqlite3.connect(':memory:')
# we will use a file in our case

emp1 = Employee("Deep", "saini", "3000000")
emp1 = Employee("yash", "saini", "4000000")
conn = sqlite3.connect("employee.db")

# now we need to create a cursor that will allow us to run sql commands

c = conn.cursor()

# now we can start running sql commands using the execute method

# we create a emplyee tables and the command is just like mariadb but the datatypes are different re running this will return us an error saying that the table already exists
#
# c.execute("""CREATE TABLE employee (
# first text,
# last text,
# pay integer
# )""")
#

# now we are going to insert data into this database we will be doing this using the employee.py script but rn lets try this using the execute
# we will use single quotes because the code can fit inside of one line
# c.execute("INSERT INTO employee VALUES ('ryuk', 'saini', 5000000)")
#
# c.execute("SELECT * FROM employee WHERE last ='saini'")
# #
# print(c.fetchone())
# this will get the next 1 row or result
# fetchmany(number) will fetch us the nuber or rows listed in a list
# fetchall() will get us all the rows this will also return the result as a empty list
#
##
# print(c.fetchall())
# conn.commit()
#
# we dont use f string for this cause they are prone to sql injection

c.execute("INSERT INTO employee VALUES")

conn.close()
