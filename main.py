import random

lowercase_letters = list("abcdefghijklmnopqrstuvwxyz")
uppercase_letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
digits = list("0123456789")
symbols = list("!@#$%^&*-_=+;:,.?")

def generate_password(lenght):
    password = []
    for _ in range(lenght):
        password.append(random.choice(lowercase_letters + uppercase_letters + digits + symbols))
    return "".join(password)

while True:
    q = int(input("How many characters do you want in your password? "))
    if q == 0:
        break

    
    print("Your password is:", generate_password(q))