class ProcessTextFile:
  def count_text_file():
    with open("week_3/sample_text.txt", "r") as file:
      print('counter:', file.read().count("__"))


ProcessTextFile.count_text_file()