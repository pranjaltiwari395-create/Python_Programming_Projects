# Password Generator
import random
letters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
numbers = ["0","1","2","3","4","5","6","7","8","9"]
symbols = ["!","@","~","#","$","%","^","&","*"]
print("Welcome to the Password Generator!")
given_letters = int(input("How many letters would you like in your password ? "))
given_numbers = int(input("How many numbers would you like in your password ? "))
given_symbols = int(input("How many symbols would you like in your password ? "))
# Easy Level (one by one in sequence)
password = ""
for char in range(0, given_letters):
    password += random.choice(letters)
for char in range(0, given_symbols):
    password += random.choice(symbols)
for char in range(0, given_numbers):
    password += random.choice(numbers)
print(password)
# Hard Level (mixing of password)
password_list = []
for char in range(0, given_letters):
    password_list.append(random.choice(letters))
for char in range(0, given_symbols):
    password_list.append(random.choice(symbols))
for char in range(0, given_numbers):
    password_list.append(random.choice(numbers))
random.shuffle(password_list)
print(password_list)
password = ""
for char in password_list:
    password += char 
print(f"Your Password is : {password}")
