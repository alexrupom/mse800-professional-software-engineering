import math

class CalculateArea:
  def calculate():
    diameter = float(input("Enter diameter: "))
    radius = diameter / 2
    area = math.pi * radius ** 2
    print(f"Area for diameter {diameter} is {area:.2f}")
