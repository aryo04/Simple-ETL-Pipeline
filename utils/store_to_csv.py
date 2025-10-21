import pandas as pd

def save_to_csv(df: pd.DataFrame, filename: str = "product.csv") -> None:
    """
    Menyimpan DataFrame ke file CSV tanpa index.
    """
    try:
        df.to_csv(filename, index=False)
        print(f"Data berhasil disimpan ke '{filename}'")
    except Exception as e:
        print(f"Gagal menyimpan data ke CSV: {e}")