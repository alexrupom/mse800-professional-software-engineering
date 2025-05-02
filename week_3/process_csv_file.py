import pandas as pd

class ProcessCsvFile:
  def read_csv_file():
    file_data = pd.read_csv('week_3/sample_junk_mail.csv')
    print(file_data.head())


print('read_csv', ProcessCsvFile.read_csv_file())