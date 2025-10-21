import pandas as pd

def clean_title(df: pd.DataFrame) -> pd.DataFrame:
    """Menghapus baris dengan judul produk Unknown"""
    try:
        return df[df['Title'] != "Unknown Product"].copy()
    except Exception as e:
        print(f"[ERROR] Gagal membersihkan Title: {e}")
        return df

def convert_price_to_idr(df: pd.DataFrame) -> pd.DataFrame:
    """Menghapus simbol '$' dan konversi harga ke IDR"""
    try:
        df['Price'] = df['Price'].str.replace('$', '', regex=False)
        df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * 16000
    except Exception as e:
        print(f"[ERROR] Gagal mengonversi harga ke IDR: {e}")
    return df

def clean_rating(df: pd.DataFrame) -> pd.DataFrame:
    """Mengambil angka rating dari string dan konversi ke float"""
    try:
        df['Rating'] = df['Rating'].replace("Invalid Rating", None)
        df['Rating'] = df['Rating'].str.extract(r'([\d.]+)')
        df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
    except Exception as e:
        print(f"[ERROR] Gagal membersihkan Rating: {e}")
    return df

def extract_colors(df: pd.DataFrame) -> pd.DataFrame:
    """Mengambil angka dari kolom Colors dan ubah ke numerik"""
    try:
        df['Colors'] = df['Colors'].str.extract(r'(\d+)')
        df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce')
    except Exception as e:
        print(f"[ERROR] Gagal mengekstrak Colors: {e}")
    return df

def clean_size_gender(df: pd.DataFrame) -> pd.DataFrame:
    """Membersihkan  'Size' dan 'Gender'"""
    try:
        df['Size'] = df['Size'].str.replace('Size:', '', regex=False).str.strip()
        df['Gender'] = df['Gender'].str.replace('Gender:', '', regex=False).str.strip()
    except Exception as e:
        print(f"[ERROR] Gagal membersihkan Size dan Gender: {e}")
    return df

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Menjalankan semua langkah transformasi data secara berurutan"""
    if df.empty:
        print("[WARNING] DataFrame kosong, tidak ada data untuk ditransformasi.")
        return df

    print(f"[INFO] Jumlah awal data: {len(df)}")

    try:
        df = clean_title(df)
        df = convert_price_to_idr(df)
        df = clean_rating(df)
        df = extract_colors(df)
        df = clean_size_gender(df)

        df = df.dropna(subset=['Price', 'Colors'])
        df['Colors'] = df['Colors'].astype(int)
        df.reset_index(drop=True, inplace=True)

        print(f"[INFO] Jumlah data setelah transformasi: {len(df)}")
        return df
    except Exception as e:
        print(f"[ERROR] Transformasi data gagal: {e}")
        return df
        