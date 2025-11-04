'''PYTHON FUNCTIONS
--> Two types of FUNCTIONS
1.standard library FUNCTIONS
2. user-defend FUNCTIONS
this is a function 4 elements
1. def - keyword used to declare a FUNCTIONS
2. function_name - any name given to the FUNCTIONS
3. arguments - any value passed to function
4. return '''
'''
#syntax
def function_name(arguments):
    #function body
    return'''
'''
#example
def hello():
    print('Hello World!')

'''
'''
calling function follwed by parenthesis

#example
def hello():
    print('hello world')'''
'''
#call the function 
def hello():
    print('Everyone')
hello()
print('thank you')
'''
#function with no arguments
'''
def add():
    print('function with no arguments')
add()
'''
#function with two arguments
'''
def my_function(num1, num2):
    sum = num1 * num2
    print('sum is :-', sum)
my_function(5,5)



def my_function(num1, num2, num3):
    sum = num1 + num2 + num3
    print('sum is :-', sum)
my_function(5,5,100)

def factorial_recursive(n):
    # Base case: The condition that stops the recursion
    if n == 0 or n == 1:
        return 1
    # Recursive case: The function calls itself with a simpler version of the problem
    else:
        return n * factorial_recursive(n - 1)
'''
# Example usage:
'''
number = 5
result = factorial_recursive(number)'''
#print(f"The factorial of {number} is {result}")
'''
def factorial(x):
    """This is a recursive function
    to find the factorial of an integer"""

    if x == 1:
        return 1
    else:
        return (x * factorial(x-1))


num = 3
print("The factorial of", num, "is", factorial(num))
'''
#lambda add two numbers
'''
add = lambda x,y: x + y,
result = add(5, 8) 
print(result)'''

'''
#squaring a number
square = lambda x: x ** 2
result = square(4)
print(result)'''
'''
f = open("D:\it traniee classes.txt", "r")

print(f.read())

f = open("D:\it traniee classes.txt")
print(f.readline())
f.close()

with open("D:\it traniee classes.txt", "a") as f:
  f.write("Now the file has more content!")'''

#open and read the file after the appending:
'''
with open("D:\it traniee classes.txt") as f:
  print(f.read())
f = open("ravi.txt", "x")

import os
os.remove("itclasses.txt")'''

import re


txt = "The hello rn in 12 hello 45 spn"
x = re.findall("he....o", txt)
print(x)