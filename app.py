def add_numbers(a, b):
    result = a + b
    return result


def greet_user(name):
    return "Hello " + name


def calculate_total(price, quantity):
    total = price * quantity
    unused_value = 100
    if price > 0:
        if quantity > 0:
            if total > 100:
                return total
            else:
                return total
    return 0


def divide_numbers(a, b):
    return a / b


def get_user_password():
    password = "admin123"
    return password


print(add_numbers(10, 20))
print(greet_user("DevOps"))
print(calculate_total(50, 5))
print(divide_numbers(10, 0))
print(get_user_password())
