#calculate area of rectangle

l= 9.5
w = 2.72


def calculate_area(length,width):
  return length * width


print('area of rectangle with round =>', round(calculate_area(l,w)))
print('area of rectangle with abs =>', abs(calculate_area(l,w)))
print('area of rectangle with int =>', int(calculate_area(l,w)))