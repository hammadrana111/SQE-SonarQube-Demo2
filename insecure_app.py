# insecure_app.py
# This code is intentionally bad for SonarQube demo

import sqlite3
import hashlib
import os

# Security Issue: Hardcoded secret
SECRET_KEY = "my_super_secret_key_123"
ADMIN_PASSWORD = "admin123"

def login(username, password):
    # Security Issue: Hardcoded admin credentials
    if username == "admin" and password == ADMIN_PASSWORD:
        print("Login successful")
        return True
    else:
        print("Login failed")
        return False


def get_user_data(user_id):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    # Security Issue: SQL Injection risk
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)

    result = cursor.fetchall()
    connection.close()
    return result


def hash_password(password):
    # Security Issue: Weak hashing algorithm
    return hashlib.md5(password.encode()).hexdigest()


def calculate_discount(price, discount):
    # Bug: Possible division by zero
    final_price = price - (price / discount)
    return final_price


def read_file(filename):
    # Security Issue: Path traversal risk
    file = open(filename, "r")
    content = file.read()
    file.close()
    return content


def process_payment(amount):
    unused_variable = 500  # Code smell: unused variable

    if amount > 0:
        print("Payment processing")
    if amount > 0:
        print("Payment processing")
    if amount > 0:
        print("Payment processing")

    return True


def dangerous_eval(user_input):
    # Security Issue: Dangerous use of eval
    return eval(user_input)


def empty_function():
    # Code smell: Empty function
    pass


def too_many_conditions(a, b, c, d, e):
    # Code smell: Complex condition
    if a == True and b == True and c == True and d == True and e == True:
        print("All true")
    else:
        print("Not all true")


def main():
    login("admin", "admin123")
    print(hash_password("password123"))
    print(calculate_discount(100, 0))
    print(dangerous_eval("2 + 2"))


main()
