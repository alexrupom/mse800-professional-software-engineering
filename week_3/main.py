from process_csv_file import ProcessCsvFile
from process_text_file import ProcessTextFile
from process_parquet_file import ProcessParquetFile

def main():
    print('reading CSV week_3/sample_junk_mail.csv')
    ProcessCsvFile.read_csv_file('week_3/sample_junk_mail.csv')
    print('reading Parquet file week_3/Sample_data_2.parquet')
    ProcessParquetFile.read_parquet_file('week_3/Sample_data_2.parquet')
    print('reading Text file week_3/sample_text.txt')
    ProcessTextFile.count_text_file('week_3/sample_text.txt')

if __name__ == "__main__":
    main()