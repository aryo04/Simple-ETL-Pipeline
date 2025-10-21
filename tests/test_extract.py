import requests
from unittest.mock import patch, Mock
from utils import extract

@patch("utils.extract.requests.get")
def test_scrape_page_success(mock_get):
    """Test parsing HTML dengan struktur lengkap dan valid"""
    html = """
    <div class="collection-card">
        <h3 class="product-title">Test Product</h3>
        <span class="price">$10</span>
        <p>Rating: 4.5</p>
        <p>Colors: 3</p>
        <p>Size: M</p>
        <p>Gender: Male</p>
    </div>
    """
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = html
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    data = extract.scrape_page(1)
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]["Title"] == "Test Product"
    assert data[0]["Price"] == "$10"
    assert data[0]["Rating"] == "4.5"
    assert data[0]["Colors"] == "3"
    assert data[0]["Size"] == "M"
    assert data[0]["Gender"] == "Male"

@patch("utils.extract.requests.get")
def test_scrape_page_non_page1(mock_get):
    """Test scraping halaman selain page 1."""
    html = """
    <div class="collection-card">
        <h3 class="product-title">Another Product</h3>
        <span class="price">$20</span>
        <p>Rating: 4.0</p>
        <p>Colors: 2</p>
        <p>Size: L</p>
        <p>Gender: Female</p>
    </div>
    """
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = html
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    data = extract.scrape_page(2)
    assert data[0]["Title"] == "Another Product"

@patch("utils.extract.requests.get")
def test_scrape_page_invalid_structure(mock_get):
    """Test jika struktur HTML tidak lengkap, fallback ke 'Unknown'"""
    html = """
    <div class="collection-card">
        <!-- Tidak ada tag h3, span, dan p -->
    </div>
    """
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.text = html
    mock_response.raise_for_status = Mock()
    mock_get.return_value = mock_response

    data = extract.scrape_page(1)
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["Title"] == "Unknown"

@patch("utils.extract.requests.get")
def test_scrape_page_request_failure(mock_get):
    """Test jika permintaan HTTP gagal, return list kosong"""
    mock_get.side_effect = Exception("Network error")
    data = extract.scrape_page(1)
    assert data == []

@patch("utils.extract.scrape_page")
def test_scrape_all(mock_scrape_page):
    """Test scrape_all berhenti saat halaman kosong, hanya ambil data sampai page ke-2."""
    mock_scrape_page.side_effect = [
        [{"Title": "Product A"}],
        [{"Title": "Product B"}],
        [],
    ] + [[]] * 47  # total 50 halaman

    df = extract.scrape_all()
    assert len(df) == 2
    assert "Title" in df.columns
