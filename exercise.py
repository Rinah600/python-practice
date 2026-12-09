'''firstname = input("Enter your first name:")
lastname = input("Enter your last name:")
print("Hello", firstname, lastname)'''


'''def greet(name):
    print(f"My name is {name}")
greet("Alice")

def add(a, b):
    return a+b
result = add(2, 3)
print ("The sum is", result)'''

'''def celsius_to_Fahrenheit(celsius):
    return (celsius * 9/5) + 32
print(celsius_to_Fahrenheit(8)) 

def calculate_factorial(factorial):
    return factorial*4*3*2*1
print(calculate_factorial(5))

def check_password(password):
    return password == 'python123'
print(check_password('py'))

names = ["John Doe", "Jane Smith", "Alice Johnson"]

sorted_names = sorted(names, key=lambda name: name[1])

print(sorted_names)


evens = {x for x in range(10) if x % 2 == 0}
print(evens)

class Bank_account:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount} UGX")
        else:
            print("Deposit amount must be greater than zero.")
    def withdraw(self, balance, amount):
        if balance < amount:
            print ("Insufficient balance")
        else:
            balance -= amount
            return balance  
                
    def check_balance(self, balance):'''
    
    
'''class Shape:
    def __init__(self):
        pass

class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__()
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

shape = Triangle(2, 8)

print(f"Area: {shape.area()}")'''


'''def read_file(filename):
  try:
    with open(filename, "r") as file:
      content = file.read()
      print("File content:")
      print(content)
  except FileNotFoundError:
    print(f"Error: File '{filename}' not found.")
  except PermissionError:
    print(f"Error: You don't have permission to read '{filename}'.")
  except Exception as e:
    print(f"An unexpected error occurred: {e}")
  else:
    print("File read successfully.")
  finally:
    print("File operation complete.")

# Test the function
read_file("example.txt")'''

'''import os

if os.path.exists("example.txt"):
  print("File exists!")
else:
  print("File not found.")'''
  
'''import os 
os.rename("new_app.py", "app.py")'''

import csv

# Reading a CSV file
with open("data.csv", "r") as file:
  reader = csv.reader(file)

  for row in reader:
    print(row)
  
# Writing to a CSV file
with open("output.csv", "w") as file:
  writer = csv.writer(file)
  writer.writerow(["Name", "Age"])
  writer.writerow(["Alice", 25])
  writer.writerow(["Bob", 30])

        