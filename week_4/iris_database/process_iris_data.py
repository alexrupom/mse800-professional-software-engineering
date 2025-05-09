import pandas

class ProcessIrisData:
  def read_iris_data(file_path):
    file_data = pandas.read_csv(file_path)
    print(file_data.head())
