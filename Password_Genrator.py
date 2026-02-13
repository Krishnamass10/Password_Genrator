# Importing random module to generate random characters
import random as r

# Welcome message
print('---Welcome to Password Generator---')

# Taking user input for number of characters required
n_numbers = int(input('Enter how many numbers: '))
n_letters = int(input('Enter how many letters: '))
n_symbols = int(input('Enter how many symbols: '))

# Strings containing all possible characters
number = '1234567890'   # All digits
char = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'  # Lowercase + Uppercase letters
symbol = '!@#$%^&*()_+'  # Special characters

# Empty list to store password characters
password_list = []

# Adding random numbers to password_list
for _ in range(n_numbers):
    password_list.append(r.choice(number))

# Adding random letters to password_list
for _ in range(n_letters):
    password_list.append(r.choice(char))

# Adding random symbols to password_list
for _ in range(n_symbols):
    password_list.append(r.choice(symbol))

# Shuffling the list so characters are in random order
r.shuffle(password_list)

# Joining list elements into a single string
password = ''.join(password_list)

# Displaying final generated password
print("Generated Password:", password)
