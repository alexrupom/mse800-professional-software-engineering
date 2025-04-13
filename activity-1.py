import numpy as np
temperatures = np.array([18.5, 19, 20, 25.0, 2, 30, 13.9])
selected_temperature = 20

print('prints average temperature')
average_temperature = sum(temperatures) / len(temperatures)
print('average temperature {}'.format(average_temperature))

print('Maximum temperature')
print('max temperature: {}'.format(max(temperatures)))

print('Minimum temperature')
print('min temperature: {}'.format(min(temperatures)))

print('prints all temperature in celsius to fahrenheit')
for celsius in temperatures:
  fahrenheit = celsius * 9/5 + 32
  print(fahrenheit)

print('prints all temperature in celsius which in above 20')
for index, temperature in enumerate(temperatures):
    if temperature > selected_temperature:
      print("This {} index is above 20 celsius".format(index))