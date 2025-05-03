class ProcessTextFile:
  def count_text_file():
    counter = 0
    with open("week_3/sample_text.txt", "r") as file:
      for line in file:
        if('__' in line.strip()):
          print(line.strip())
          counter = counter + 1
      print('counter:', counter)


ProcessTextFile.count_text_file()