import pandas as pd

class ProcessParquetFile:
  def read_parquet_file(file_path):
    file_data = pd.read_parquet(file_path)
    print(file_data.head())
    print('number of features', len(file_data.columns))


# ProcessParquetFile.read_parquet_file()
