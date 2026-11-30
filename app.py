import hashlib


# Code Smell: unused variable
def add_numbers(a, b):
    unused_value = 100
    result = a + b
    return result


# Code Smell: duplicate logic and nested conditions
def calculate_total(price, quantity):
    total = price * quantity

    if price > 0:
        if quantity > 0:
            if total > 100:
                return total
            else:
                return total
        else:
            return 0
    else:
        return 0


# Security issue: hardcoded password
def authenticate_user(username):
    password = "admin123"

    if username == "admin" and password == "admin123":
        return True

    return False


# Security-sensitive: weak hashing algorithm
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


# Code Smell: duplicate function logic
def get_discount(price):
    if price > 1000:
        return price * 0.10
    else:
        return price * 0.10


def get_offer(price):
    if price > 1000:
        return price * 0.10
    else:
        return price * 0.10


print(add_numbers(10, 20))
print(calculate_total(50, 5))
print(authenticate_user("admin"))
print(hash_password("demo-password"))
print(get_discount(1500))
print(get_offer(2000))
