import os
import pandas as pd
import pytest
from unittest.mock import patch
from utils.store_to_csv import save_to_csv

@pytest.fixture
def sample_df():
    """Fixture untuk menghasilkan contoh DataFrame"""
    return pd.DataFrame([{
        "Title": "Cool Shirt",
        "Price": 160000.0,
        "Rating": 4.5,
        "Colors": 3,
        "Size": "M",
        "Gender": "Men",
        "Timestamp": "2025-05-15T12:00:00"
    }])

@pytest.fixture
def test_filename():
    """Fixture untuk nama file CSV uji coba dan hapus file setelah test"""
    fname = "test_output.csv"
    yield fname
    if os.path.exists(fname):
        os.remove(fname)

def test_store_to_csv_creates_file(sample_df, test_filename):
    """Test file CSV berhasil dibuat setelah menyimpan"""
    save_to_csv(sample_df, test_filename)
    assert os.path.exists(test_filename)

def test_store_to_csv_raises_exception(sample_df, test_filename):
    """Test fungsi tetap aman meski terjadi exception saat menyimpan"""
    with patch("pandas.DataFrame.to_csv") as mock_to_csv:
        mock_to_csv.side_effect = Exception("Disk full")
        save_to_csv(sample_df, test_filename)
