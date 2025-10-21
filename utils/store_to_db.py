import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine.base import Engine

def get_db_engine(user: str, password: str, host: str, port: int, database: str) -> Engine:
    """
    Membuat koneksi ke PostgreSQL.
    """
    url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
    engine = create_engine(url)
    return engine

def store_df_to_db(df: pd.DataFrame, table_name: str, engine: Engine, if_exists: str = 'append') -> None:
    """
    Menyimpan DataFrame ke PostgreSQL dengan kolom datetime diformat ke ISO string.
    """
    try:
        # Menyalin DataFrame agar tidak mengubah data asli
        df_to_save = df.copy()

        # Mengubah semua kolom datetime menjadi string ISO
        for col in df_to_save.select_dtypes(include=['datetime64[ns]', 'datetime64[ns, UTC]']).columns:
            df_to_save[col] = df_to_save[col].apply(lambda x: x.isoformat() if pd.notnull(x) else None)

        df_to_save.to_sql(table_name, con=engine, if_exists=if_exists, index=False)
        print(f"[INFO] Data berhasil disimpan ke tabel '{table_name}' di PostgreSQL.")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan data ke database: {e}")
