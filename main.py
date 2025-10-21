from utils.extract import scrape_all
from utils.transform import transform_data
from utils.store_to_csv import save_to_csv
from utils.store_to_google_sheets import store_df_to_google_sheets
from utils.store_to_db import get_db_engine, store_df_to_db


def main():
    print("Mulai scraping data...")
    df = scrape_all()
    print("\nDataset hasil scrape:")
    print(df.head())

    print("\nMulai transform data...")
    df_transformed = transform_data(df)
    print("\nDataset hasil transformasi:")
    print(df_transformed.head())
    print("\nTipe data dari dataset:")
    print(df_transformed.info())

    if not df_transformed.empty:
        print("\nMenyimpan data ke CSV...")
        save_to_csv(df_transformed)
        
        print("\nMenyimpan data ke Google Sheets...")
        store_df_to_google_sheets(df_transformed)

        print("\nMenyimpan data ke PostgreSQL...")
        engine = get_db_engine(
            user='admin',
            password='12345',
            host='localhost',
            port=5432,
            database='product'
        )
        store_df_to_db(df_transformed, 'produk', engine, if_exists='replace')
    else:
        print("\nData kosong setelah transformasi, tidak disimpan.")

if __name__ == "__main__":
    main()
