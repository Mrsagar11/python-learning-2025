def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

if __name__ == "__main__":
    print("Calculator Test:")
    print("10 + 5 =", add(10, 5))
    print("10 / 2 =", divide(10, 2))
