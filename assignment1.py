# Question 1: Introduction Program
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

print("My name is", name, "I am", age, "years old and I live in", city)


# Question 2: Electricity Bill Calculator
units = int(input("Enter units consumed: "))
bill = 0

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
else:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5

print("Total electricity bill:", bill)


# Question 3: Leap Year Checker
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# Question 4: Grocery Bill Calculator
total = 0

while True:
    price = input("Enter item price or type 'done': ")
    if price == "done":
        break
    total = total + float(price)

print("Total grocery bill:", total)


# Question 5: Count Vowels and Consonants
sen = input("Enter a sentence: ").lower()
vowels = "aeiou"
vowelc = 0
consonantc = 0

for ch in sen:
    if ch.isalpha():
        if ch in vowels:
            vowelc += 1
        else:
            consonantc += 1

print("Vowels:", vowelc)
print("Consonants:", consonantc)


# Question 6: Simple ATM Program
b = 1000

while True:
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    c = int(input("Enter your choice: "))

    if c == 1:
        print("Balance:", b)
    elif c == 2:
        amount = int(input("Enter deposit amount: "))
        b += amount
    elif c == 3:
        amount = int(input("Enter withdraw amount: "))
        if amount <= b:
            b -= amount
        else:
            print("Insufficient balance")
    else:
        break


# Question 7: Find Maximum and Minimum
n = list(map(int, input("Enter numbers separated by space: ").split()))

print("Maximum number:", max(n))
print("Minimum number:", min(n))


# Question 8: Student Grading System
marks = {
    "Mathew": 85,
    "Sanjay": 72,
    "Meheer": 90
}

for student in marks:
    score = marks[student]
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    else:
        grade = "C"
    print(student, "Grade:", grade)


# Question 9: Remove Duplicates from List
n = [1, 2, 2, 3, 4, 4, 5]
num = list(set(n))

print("List after removing duplicates:", num)


# Question 10: Factorial Using Loop
num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial:", fact)


# Question 11: Strong Password Checker
password = input("Enter password: ")

if len(password) >= 8 and any(c.isdigit() for c in password) and any(c.isupper() for c in password):
    print("Strong Password")
else:
    print("Weak Password")


# Question 12: Weekly Expense Tracker
expenses = []

for i in range(7):
    amount = float(input("Enter expense for day " + str(i + 1) + ": "))
    expenses.append(amount)

total_expense = sum(expenses)
average_expense = total_expense / 7

print("Total Expense:", total_expense)
print("Average Expense:", average_expense)


# Question 13: Fibonacci Series
n = int(input("Enter number of terms: "))
a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()


# Question 14: Voting System
votes = {}

while True:
    name = input("Enter candidate name or 'done': ")
    if name == "done":
        break
    if name in votes:
        votes[name] += 1
    else:
        votes[name] = 1

print("Voting Results:", votes)


# Question 15: Common Elements Between Two Lists
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

common = list(set(list1) & set(list2))
print("Common elements:", common)


# Question 16: Prime Number Checker
num = int(input("Enter a number: "))
is_prime = True

if num < 2:
    is_prime = False
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print("Prime number")
else:
    print("Not a prime number")


# Question 17: Temperature Conversion
celsius = float(input("Enter temperature in Celsius: "))
fahren = (celsius * 9/5) + 32

print("Temperature in Fahrenheit:", fahren)


# Question 18: Contact Management System
contacts = {}

contacts["Mathew"] = "9876543210"
contacts["Jaiden"] = "9123456780"

search_name = input("Enter name to search: ")

if search_name in contacts:
    print("Contact number:", contacts[search_name])
else:
    print("Contact not found")


# Question 19: Salary Tax Calculation
salaries = [30000, 55000, 80000]

for salary in salaries:
    if salary > 50000:
        tax = salary * 0.1
    else:
        tax = 0
    print("Salary:", salary, "Tax:", tax)


# Question 20: Attendance Tracker Using Sets
pres = {"A", "B", "C", "D"}
abs = {"C", "E"}

only_pres = pres - abs
print("Students present:", only_pres)


# Question 21: Shopping Cart System
cart = []

cart.append(150)
cart.append(250)
cart.append(100)

print("Total cart value:", sum(cart))


# Question 22: Palindrome Checker
word = input("Enter a word: ")

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")


# Question 23: Exam Topper Finder
marks = {
    "Mathew": 78,
    "Adith": 92,
    "Prajual": 88
}

topper = max(marks, key=marks.get)
print("Topper is:", topper)


# Question 24: Library Management System
books = ["Hitchhikers Guide To The Galxy", "Pilgrims Progress", "Metamorphosis"]

issue_book = input("Enter book to issue: ")

if issue_book in books:
    books.remove(issue_book)
    print("Book issued successfully")
else:
    print("Book not available")

print("Available books:", books)


# Question 25: Online Food Ordering System
menu = {
    "Burger": 120,
    "Pizza": 250,
    "Sandwich": 100
}

order = input("Enter food item: ")

if order in menu:
    print("Bill amount:", menu[order])
else:
    print("Item not available")
