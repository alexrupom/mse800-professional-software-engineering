import pandas as pd

class ProcessParquetFile:
  def read_parquet_file():
    file_data = pd.read_parquet('week_3/Sample_data_2.parquet')
    print(file_data.head())
    print('number of features', len(file_data.columns))


ProcessParquetFile.read_parquet_file()
