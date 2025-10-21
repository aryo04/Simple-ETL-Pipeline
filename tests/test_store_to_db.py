import pandas as pd
from unittest.mock import patch, MagicMock
from utils.store_to_db import get_db_engine, store_df_to_db

def test_get_db_engine():
    """Test koneksi engine database PostgreSQL berhasil dibuat"""
    engine = get_db_engine(user='admin', password='12345', host='localhost', port=5432, database='product')
    assert engine is not None
    url = str(engine.url)
    assert 'postgresql+psycopg2://' in url
    assert 'admin' in url
    assert 'product' in url

def test_store_df_to_db():
    """Test DataFrame berhasil dikonversi dan dikirim ke database"""
    df = pd.DataFrame({
        'id': [1, 2],
        'created_at': pd.to_datetime(['2025-05-16 12:00', '2025-05-17 15:30']),
        'name': ['produk1', 'produk2']
    })

    mock_engine = MagicMock()
    captured_df = None

    # Override to_sql untuk menangkap isi DataFrame
    def fake_to_sql(self, *args, **kwargs):
        nonlocal captured_df
        captured_df = self
        return None
    
    # Patch method to_sql dari pandas
    with patch('pandas.DataFrame.to_sql', new=fake_to_sql):
        store_df_to_db(df, 'produk_fashion', mock_engine, if_exists='replace')

    # Memastikan kolom 'created_at' sudah bertipe object (string ISO format)
    assert captured_df is not None
    assert captured_df['created_at'].dtype == object
    assert captured_df['created_at'].iloc[0] == '2025-05-16T12:00:00'
    assert captured_df['created_at'].iloc[1] == '2025-05-17T15:30:00'

def test_store_df_to_db_handles_exception():
    """Test fungsi tetap berjalan saat terjadi exception saat menyimpan ke DB"""
    df = pd.DataFrame({
        'id': [1],
        'created_at': pd.to_datetime(['2025-05-16 12:00']),
        'name': ['produk1']
    })

    mock_engine = MagicMock()

    # Mensimulasikan error saat pemanggilan to_sql
    def raise_error(*args, **kwargs):
        raise Exception("Mocked DB error")

    with patch('pandas.DataFrame.to_sql', side_effect=raise_error):
        store_df_to_db(df, 'produk_fashion', mock_engine)
