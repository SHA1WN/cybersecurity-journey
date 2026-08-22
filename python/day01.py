print("Hello, World!")

# Python indentation
if 5 > 2:
    print("Five is greater than two!")

#Python Variables
x = 5 #This is an integer variable
y = "John" #This is a string variable
print(x)
print(y)

#Python Statements
#Python statements are usually executed line by line but can also be seperated using semi colon
x = 5; y = "John"; print(x); print(y)

#Print Without a New Line
#If you want to print multiple words on the same line, you can use the end parameter
print("Hello", end=" ")
print("World!")

#Print Numbers
#You can also print numbers but we dont ue quotes for numbers:
print(5)

#You can also do mathematical operations inside the print statement:
print(5 + 3) #This will print the result of 5 + 3 which is 8
print(2 * 5) #This will print the result of 2 * 5 which is 10

#Mix Text and Numbers
#You can also combine text and numbers in the print statement:
print("I am" , 21 , "years old") #This will print: I am 21 years old

#Multi-Line comments
#You can use multi-line comments in Python by using triple quotes:
'''
This is
a multiline
comment
'''

#Casting
#If you want to specify the data type of a variable, this can be done with casting:
x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0

print(x) , print(y) , print(z)

#Getting the Type
#You can get the data type of a variable with the type() function:
x = 5
y = "John"
print(type(x)) #This will print: <class 'int'>
print(type(y)) #This will print: <class 'str'>

#Variable names are case sensitive
# a does not mean A

#Python- Variable Names
#A variable name must start with a letter or the underscore character
#A variable name cannot start with a number
#A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
#Variable names are case-sensitive (age, Age and AGE are three different variables)

#Multi Words Variable Names
#There are several techniques you can use to make your variable names more readable:
#Camel Case: Each word, except the first, starts with a capital letter: myVariableName
#Pascal Case: Each word starts with a capital letter: MyVariableName
#Snake Case: Words are separated by an underscore: my_variable_name

#Python Variables - Assign Multiple Values
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

#One Value to Multiple Variables
x = y = z = "Orange"
print(x)
print(y)
print(z)

#Unpack a Collection
#If you have a collection of values in a list, tuple etc. Python allows you to extract the values into variables. This is called unpacking.
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)

#Python - Output Variables
#The Python print() function is often used to output variables.
x = "Python is awesome"
print(x)
#In the print() function, you output multiple variables, separated by a comma:
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)
#You can also use the + operator to output multiple variables:
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)
#For numbers, the + character works as a mathematical operator:
x = 5
y = 10
print(x + y) #This will print: 15

