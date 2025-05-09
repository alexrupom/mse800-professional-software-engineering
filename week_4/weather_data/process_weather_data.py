import pandas as pd
import matplotlib.pyplot as plt

class ProcessWeatherData:
  def __init__(self, file_path):
    self.data_file = pd.read_csv(file_path)

  def analyse_data(self):
    self.data_file['DATE'] = pd.to_datetime(self.data_file['PERIOD'] + ' ' + self.data_file['YEAR'].astype(str))
    self.data_file = self.data_file.sort_values('DATE')
    self.data_file.set_index('DATE', inplace=True)
    print(self.data_file['STATS_VALUE'].describe())

  def plot_data(self):
    plt.figure(figsize=(12, 6))
    plt.plot(self.data_file.index, self.data_file['STATS_VALUE'], marker='o')
    plt.title("Trend of STATS_VALUE Over Time")
    plt.xlabel("Date")
    plt.ylabel("STATS_VALUE")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
