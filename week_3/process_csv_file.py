import pandas as pd

class ProcessCsvFile:
  def read_csv_file(file_path):
    file_data = pd.read_csv(file_path)
    print(file_data.head())


# ProcessCsvFile.read_csv_file()
