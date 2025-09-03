import os
import argparse
from scrapaga import main as run_scraper, scrape_single_product
from csv_to_excel import convert_csv_to_excel
import threading

def main():
    parser = argparse.ArgumentParser(description='Scrape product data from Agidra.')
    parser.add_argument('--url', type=str, help='URL of a single product to scrape.')
    args = parser.parse_args()

    if args.url:
        csv_file = 'test_product.csv'
        excel_file = 'test_product.xlsx'
        image_dir = 'product_images'
        
        print(f"Scraping single product from {args.url}...")
        scrape_single_product(args.url, csv_file, image_dir)
        print("Scraping finished.")

    else:
        csv_file = 'products.csv'
        excel_file = 'products.xlsx'
        image_dir = 'product_images'

        # Run scraper only if products.csv does not exist
        if not os.path.exists(csv_file):
            print("Le fichier products.csv n'existe pas. Démarrage du scraper...")
            stop_event = threading.Event()
            def output_callback(message):
                print(message)
            run_scraper(num_processes=1, output_callback=output_callback, stop_event=stop_event, image_dir=image_dir)
            print("Scraper terminé.")
        else:
            print("Le fichier products.csv existe déjà. Le scraping est ignoré.")

    # Convert CSV to Excel
    if os.path.exists(csv_file):
        print(f"Conversion de {csv_file} en {excel_file}...")
        # Remove old excel file
        if os.path.exists(excel_file):
            os.remove(excel_file)
        convert_csv_to_excel(csv_file, excel_file)
        print("Conversion terminée.")
        print(f"Le fichier {excel_file} a été créé.")
    else:
        print(f"Erreur : Le fichier {csv_file} n'a pas été créé et n'existait pas.")

if __name__ == "__main__":
    main()