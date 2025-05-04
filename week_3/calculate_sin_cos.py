import math

class CalculateSinCos:
  def calculate():
    angle_degrees = float(input("degrees: "))
    angle_radians = math.radians(angle_degrees)
    sin_value = math.sin(angle_radians)
    cos_value = math.cos(angle_radians)
    print(f"sin({angle_degrees}) = {sin_value}")
    print(f"cos({angle_degrees}) = {cos_value}")
