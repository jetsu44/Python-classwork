from dbm import sqlite3
import math

"""pi = 3 
print("Global pi =", pi)

def myfunc():
    pi = 4
    print("Pi in myfunc =", pi )

myfunc()
print("Global pi =", pi)
print("Math pi = ", math.pi)"""

"""x = 10
def blah():
    print(x)
    x = 20
blah()"""


"""x = 10
def blah():
    global x
    print("In blah, x = ",x)
    x = 20

print("Initially, x =", x)
blah()
print("Post-blah, x =", x)"""

"""max(1, 2, 3, -34, 453, 22)

def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value > biggest:
            biggest = value
    return biggest

our_max(5, 4, 3, 2, 43, 2)
first= 5 
rest = (4, 3, 2, 43, 2)"""

"""def foo(x= 42):
    print(x)

def foo2(x, y=10, *z):
    print(x, y, z)
foo(x=10)
foo2(20, 30, 40, 50, 60)"""

import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)""")
#cursor.execute("""DELETE FROM users WHERE name = ? AND age = ?""", ("Alice", 30))
#cursor.execute("""ALTER TABLE users ADD COLUMN phone TEXT""")
conn.commit()
conn.close()




