import pandas as pd

def convert_csv_to_excel(csv_file, excel_file):
    try:
        df = pd.read_csv(csv_file)
        df.to_excel(excel_file, index=False)
        print(f"Successfully converted {csv_file} to {excel_file}")
    except Exception as e:
        print(f"Error converting CSV to Excel: {e}")

if __name__ == "__main__":
    csv_file_path = "products.csv"
    excel_file_path = "products.xlsx"
    convert_csv_to_excel(csv_file_path, excel_file_path)