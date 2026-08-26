#Python - Global Variables

#Variables that are created outside a function are called global variables and can be used by used both inside and outside of functions.
x = "awesome" #This is a global variable 
def myfunc():
    print("Python is " + x)
myfunc()

"""
If you create a variable with the same name inside a function,
this variable will be local, and can only be used inside the function.
The global variable with the same name will remain as it was, global and with the original value eg;
"""
x = "awesome"
def myfunc():
    x = "fantastic" #This is a local variable
    print("Python is " + x)
myfunc()
print("Python is " + x)

#The global Keyword
'''
Normally, when you create a variable inside a function, that variable is local,
and can only be used inside that function.
To create a global variable inside a function, you can use the global keyword eg;
'''
def myfunc():
    global x
    x = "fantastic"
myfunc()

print("Python is " + x)

#We also use the global keyword if we want to change the value of a global variable inside a function.
x = "awesome"

def myfunc():
    global x
    x = "fantastic"
myfunc()

print("Python is " + x)

#Python Data Types
'''
In Python, there are several data types that can be used to store different kinds of information eg;
Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType
'''
#Type Conversion
#You can convert from one type to another with the int(), float(), and complex() methods:
x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

#Random Number
#Python does not have a random() function to make a random number,
# but Python has a built-in module called random that can be used to make random numbers:
import random
print(random.randrange(1, 10)) #This will return a random number between 1 and 10

#Python Casting

