from process_csv_file import ProcessCsvFile
from process_text_file import ProcessTextFile
from process_parquet_file import ProcessParquetFile
from process_image_file import ProcessImageFile
from calculate_sin_cos import CalculateSinCos
from calculate_area import CalculateArea

def main():
    print('reading CSV week_3/sample_junk_mail.csv')
    ProcessCsvFile.read_csv_file('week_3/sample_junk_mail.csv')
    print('reading Parquet file week_3/Sample_data_2.parquet')
    ProcessParquetFile.read_parquet_file('week_3/Sample_data_2.parquet')
    print('reading Text file week_3/sample_text.txt')
    ProcessTextFile.count_text_file('week_3/sample_text.txt')
    print('fetching and showing images')
    ProcessImageFile.fetch_and_show_image()
    print('calculating Sin and Cos from angel')
    CalculateSinCos.calculate()
    print('calculating area from diameter')
    CalculateArea.calculate()


if __name__ == "__main__":
    main()