import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# User-Agent agar tidak diblokir oleh server
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0.0.0 Safari/537.36"
    )
}

def scrape_page(page_num):
    """
    Mengambil dan mengekstrak data produk dari satu halaman website.
    """
    try:
        if page_num == 1:
            url = "https://fashion-studio.dicoding.dev"
        else:
            url = f"https://fashion-studio.dicoding.dev/page{page_num}"
        
        # Mengirim request dan parsing HTML-nya
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Mencari semua kartu produk
        products = soup.find_all("div", class_="collection-card")
        timestamp = datetime.now()
        data = []

        for item in products:
            try:
                # Mengambil data dari elemen HTML
                title_tag = item.find("h3", class_="product-title")
                title = title_tag.text.strip() if title_tag else "Unknown"

                price_tag = item.find("span", class_="price")
                price = price_tag.text.strip() if price_tag else "Unknown"

                details = item.find_all("p")
                rating = details[0].text.strip().replace("Rating:", "").strip() if len(details) > 0 else "Unknown"
                colors = details[1].text.strip().replace("Colors:", "").strip() if len(details) > 1 else "Unknown"
                size = details[2].text.strip().replace("Size:", "").strip() if len(details) > 2 else "Unknown"
                gender = details[3].text.strip().replace("Gender:", "").strip() if len(details) > 3 else "Unknown"
                
                # Menyimpan dalam list of dict
                data.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Colors": colors,
                    "Size": size,
                    "Gender": gender,
                    "Timestamp": timestamp
                })
            except Exception as e:
                print(f"Melewati satu produk karena error: {e}")
                continue

        print(f"Halaman {page_num} berhasil diambil: {len(data)} produk")
        return data

    except Exception as e:
        print(f"Gagal mengambil halaman {page_num}: {e}")
        return []

def scrape_all():
    """
    Mengambil data dari 50 halaman dan menggabungkannya ke dalam satu DataFrame.
    """
    all_data = []
    for i in range(1, 51):
        print(f"Mengambil data dari halaman {i}...")
        page_data = scrape_page(i)
        all_data.extend(page_data)
    print(f"\n✅ Selesai mengambil semua halaman. Total produk: {len(all_data)}")
    return pd.DataFrame(all_data)
