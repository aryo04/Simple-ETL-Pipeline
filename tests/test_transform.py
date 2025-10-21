import pandas as pd
from utils import transform 

def test_clean_title_normal():
    """Test menghapus judul 'Unknown Product' dari kolom Title"""
    df = pd.DataFrame({'Title': ['Unknown Product', 'Product 1']})
    result = transform.clean_title(df)
    assert 'Unknown Product' not in result['Title'].values

def test_clean_title_exception():
    """Test handling jika kolom 'Title' tidak ada"""
    df = pd.DataFrame({'Name': ['a', 'b']})
    result = transform.clean_title(df)
    assert isinstance(result, pd.DataFrame)

def test_clean_title_trigger_exception_in_transform_data():
    """Test transform_data saat tidak ada kolom Title"""
    df = pd.DataFrame({
        'NoTitle': ['a', 'b'],
        'Price': ['$10', '$20'],
        'Rating': ['4.5', '3.0'],
        'Colors': ['1', '2'],
        'Size': ['Size: M', 'Size: L'],
        'Gender': ['Gender: Male', 'Gender: Female']
    })
    result = transform.transform_data(df)
    assert isinstance(result, pd.DataFrame)

def test_convert_price_to_idr_normal():
    """Test konversi harga dari dolar ke IDR (normal case)"""
    df = pd.DataFrame({'Price': ['$10', '$20']})
    result = transform.convert_price_to_idr(df)
    assert all(result['Price'] >= 0)

def test_convert_price_to_idr_with_none_and_int():
    """Test konversi harga dengan nilai None dan angka langsung"""
    df = pd.DataFrame({'Price': [None, 10, '$30']})
    result = transform.convert_price_to_idr(df)
    assert 'Price' in result.columns

def test_clean_rating_normal():
    """Test pembersihan data rating menjadi nilai numerik"""
    df = pd.DataFrame({'Rating': ['4.5 stars', 'Invalid Rating', None]})
    result = transform.clean_rating(df)
    assert pd.api.types.is_numeric_dtype(result['Rating'])

def test_extract_colors_normal():
    """Test ekstraksi jumlah warna dari teks di kolom Colors"""
    df = pd.DataFrame({'Colors': ['3 colors', None, 'five']})
    result = transform.extract_colors(df)
    assert 'Colors' in result.columns

def test_clean_size_gender_normal():
    """Test pembersihan data pada kolom Size dan Gender"""
    df = pd.DataFrame({'Size': ['Size: M', None], 'Gender': ['Gender: Male', None]})
    result = transform.clean_size_gender(df)
    assert 'Size' in result.columns
    assert 'Gender' in result.columns

def test_transform_data_empty():
    """Test transform_data jika input adalah DataFrame kosong."""
    df = pd.DataFrame()
    result = transform.transform_data(df)
    assert result.empty

def test_transform_data_missing_columns():
    """Test transform_data jika beberapa kolom tidak lengkap"""
    df = pd.DataFrame({'Title': ['Unknown Product', 'Product 1'], 'Price': ['$10', '$20']})
    result = transform.transform_data(df)
    assert isinstance(result, pd.DataFrame)

def test_transform_data_with_nan_colors():
    """Test transform_data dengan nilai Colors bernilai None"""
    df = pd.DataFrame({
        'Title': ['Product A', 'Unknown Product'],
        'Price': ['$10', '$20'],
        'Rating': ['4.5', '3.0'],
        'Colors': [None, '2'],
        'Size': ['Size: M', 'Size: L'],
        'Gender': ['Gender: Male', 'Gender: Female']
    })
    result = transform.transform_data(df)
    assert 'Colors' in result.columns
    assert result['Colors'].dtype == int
