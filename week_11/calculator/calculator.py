import math
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(a, b): return a ** b

def root(a, b):
    if a < 0 and b % 2 == 0:
        raise ValueError("Cannot take even root of negative number.")
    return a ** (1 / b)

def sin_deg(a): return math.sin(math.radians(a))

def cos_deg(a): return math.cos(math.radians(a))

def tan_deg(a):
    if math.isclose(math.cos(math.radians(a)), 0, abs_tol=1e-9):
        raise ValueError("Tangent undefined at this angle.")
    return math.tan(math.radians(a))
