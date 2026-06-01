password = input("Enter your password: ")

score = 0

if len(password) >= 8:
    score += 1

has_number = False
for char in password:
    if char.isdigit():
        has_number = True

if has_number:
    score += 1

has_upper = False
for char in password:
    if char.isupper():
        has_upper = True

if has_upper:
    score += 1

symbols = "!@#$%^&*()"
has_symbol = False

for char in password:
    if char in symbols:
        has_symbol = True

if has_symbol:
    score += 1

if score <= 1:
    print("Weak Password")

elif score <= 3:
    print("Medium Password")

else:
    print("Strong Password")