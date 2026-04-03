import random
import string


def generate_password(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(length))


def calculate_logic(num1, num2, operation):
    if operation == "ADD":
        return num1 + num2
    elif operation == "SUBTRACT":
        return num1 - num2
    elif operation == "MULTIPLY":
        return num1 * num2
    elif operation == "DIVIDE":
        if num2 == 0:
            return None
        return num1 / num2
    return None