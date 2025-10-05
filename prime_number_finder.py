username = "admin"
password = "1234"
login_attempts = 0
logged_in = False
import math


while login_attempts < 3:
    user = input("Enter your username: ")
    pw = input("Enter your password: ")

    if user == username and pw == password:
        logged_in = True
        break
    else:
        print("Username and/or password incorrect. Please try again.")
        login_attempts += 1

if logged_in != True:
    print("Account locked.")
else:
    n = int(input("Please enter a number: "))
    prime_numbers = []
    for num in range(2, n + 1):
        is_prime = True
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            prime_numbers.append(num)
    print("The prime numbers between 2 and ", n, " are: ", prime_numbers)


