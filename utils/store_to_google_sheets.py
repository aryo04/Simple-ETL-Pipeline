import pandas as pd
import os
import logging
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from dotenv import load_dotenv  # opsional tapi praktis

# Load .env jika ada
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def store_df_to_google_sheets(
    df: pd.DataFrame, 
    spreadsheet_id: str = '1gkoC3eZCXTYCPWKKZouBLfjXk9b_pQVx-epwQu8jlL8', 
    worksheet_name: str = 'Sheet1'
) -> None:
    try:
        # Ambil path kredensial dari environment variable
        service_account_file = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

        if not service_account_file or not os.path.exists(service_account_file):
            raise FileNotFoundError(
                f"File kredensial tidak ditemukan. Set environment variable GOOGLE_APPLICATION_CREDENTIALS terlebih dahulu."
            )

        # Setup credentials dan akses ke Google Sheets API
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        creds = Credentials.from_service_account_file(service_account_file, scopes=SCOPES)
        service = build('sheets', 'v4', credentials=creds)
        sheet = service.spreadsheets()

        # Menggabungkan header dan isi data
        data = [df.columns.tolist()] + df.astype(str).values.tolist()
        range_name = f'{worksheet_name}!A1'
        body = {'values': data}

        # Update data ke sheet
        result = sheet.values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption='USER_ENTERED',
            body=body
        ).execute()

        logger.info(f"Berhasil menyimpan data ke Google Sheets: {result.get('updatedCells')} cells updated.")
    except FileNotFoundError as e:
        logger.error(e)
    except Exception as e:
        logger.error(f"Gagal menyimpan data ke Google Sheets: {e}")
