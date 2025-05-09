from process_iris_data import ProcessIrisData

def main():
    print('reading CSV week_4/iris_database/iris.data')
    ProcessIrisData.read_iris_data('week_4/iris_database/iris.data')

if __name__ == "__main__":
    main()