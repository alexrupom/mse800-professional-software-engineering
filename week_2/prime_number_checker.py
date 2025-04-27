class PrimeNumberChecker:
  def __init__(self):
    self.number = None

  def call(self):
    self.number = int(input('input your number: '))
    if self.check_number(self.number):
      print(f'{self.number} prime number!!!')
    else:
      print(f'{self.number} not prime number!!!')

  def check_number(self, number):
    flag = False

    if number == 0 or number == 1:
      flag = False 
    elif number > 1:
        # check for factors
        for i in range(2, number):
            if (number % i) == 0:
                # if factor is found, set flag to True
                flag = True
                # break out of loop
                break

    return flag
PrimeNumberChecker().call()