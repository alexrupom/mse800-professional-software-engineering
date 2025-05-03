import pandas as pd

class ProcessParquetFile:
  def read_parquet_file():
    file_data = pd.read_parquet('week_3/Sample_data_2.parquet')
    print(file_data.head())


ProcessParquetFile.read_parquet_file()
