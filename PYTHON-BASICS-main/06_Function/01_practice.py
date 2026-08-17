def greet():
    print("Hello world!")
greet()

# Welcome to python 
def welcome():
    print("Welcome to python! ")
welcome()


# my name function 
def my_name():
    print("Hello Mayank")
my_name()

# collage function 
def collage_name():
    print("Vgu jaipur!")
collage_name()

# squre of 5
def squre():
    squre = 5*5
    print(squre)
squre()

#greet anyone
def greet(name):
    print("Hello", name)
greet("Mayank")
greet("Rahul")
greet("Aman")

# addition of two number
def add(a, b):
    sum = a + b
    return sum
print(add(10, 5))

# Substraction of two number
def subctraction(a, b):
    sub = a - b
    return sub
print(subctraction(10, 4))

# multiple of  two number
def multiplication(a, b):
    return a*b
print(multiplication(10, 5))

# Divide of two number
def division(a, b):
    divide = a/b
    return divide
print(division(10, 5))

# Square of any numbers
def Square(n):
    return n*n
print(Square(5))

# Cube of any numbers
number= int(input("Enter your number !"))
def cube_of_any_number(n):
    cube = number*number*number
    return cube
print(cube_of_any_number(number))

# Even odd 
number= int(input("Enter your number!"))
def check_even_odd(n):
    if n%2==0:
      return "even"
    else:
        return "odd"
print(check_even_odd(number))

# Possitive negative checker
number=int(input("Enter your number! "))
def possitive_negative_checker(n):
    if n < 0:
        return "Negative"
    elif n > 0:
        return "Positive"
    else:
        return "Zero"
print(possitive_negative_checker(number))

# Choose largest number between two numbers
num1 = int(input("Enter first number! "))
num2 = int(input("Enter Second number !"))
def choose_largest_number(a, b):
    if a > b:
        return "FIRST NUMBER IS GREATER"
    else:
        return "Second number is greater"
print(choose_largest_number(num1, num2))

# Age checker function
age = int(input("Enter your age "))
def age_check(age):
    if age >= 18:
        return "Eligible"
    elif age > 0:
        return "Not Eligible"
    else:
        return "Brother u r under the stomach yet!"
print(age_check(age))

# marks result function
marks = float(input("Enter your obtain marks!"))
def marks_result(result):
    if result > 90 and result <= 100:
        return "YOU GOT A+"
    elif result > 75:
        return "You Got A"
    elif result > 60:
        return "You Got B"
    elif result > 30:
        return "You Got C"
    else:
        return "Dont worry you destroyed the Matrix.."
print(marks_result(marks))

# Calculator operation

def calculator(a, b, operations):
    if operations == "+":
        return a + b
    elif operations == "-":
        return a - b
    elif operations == "*":
        return a * b
    elif operations == "/":
        return a / b
    elif operations == "//":
        return a // b
    else:
        return "Invalid operaations"
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))
operations = input("Enter your opearation , which u want to perform \nlike '+', '-', '*' :")
print(calculator(num1, num2, operations))


# count vowel in any word

def count_vowel(word):
        vowel = "a,e,i,o,u".title
        count = 0
        for letter in word:
            if letter in vowel:
                count += 1
        return count
word = input("Enter a word: ")
print(count_vowel(word))

