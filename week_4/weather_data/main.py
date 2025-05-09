from process_weather_data import ProcessWeatherData

def main():
    print('reading CSV week_4/weather_data/weather-data.csv')
    service = ProcessWeatherData('week_4/weather_data/weather-data.csv')
    service.analyse_data()
    service.plot_data()

if __name__ == "__main__":
    main()
