class Factorial:
  def calculate_factorial(number):
    number_list = []
    factorial = 1
    for index in range(number):
      number_list.append(number - index)
    for value in number_list:
      factorial = factorial * value

    return factorial, number_list


print('factorial', Factorial.calculate_factorial(7))
