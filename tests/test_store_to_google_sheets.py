import unittest
from unittest.mock import patch, MagicMock
import pandas as pd
import os
from utils.store_to_google_sheets import store_df_to_google_sheets

class TestStoreToGoogleSheets(unittest.TestCase):
    @patch('utils.store_to_google_sheets.build')  # Mock Google API build function
    @patch('utils.store_to_google_sheets.Credentials.from_service_account_file')  # Mock Credentials
    def test_store_df_to_google_sheets_success(self, mock_creds, mock_build):
        """Test penyimpanan DataFrame ke Google Sheets berhasil"""
        
        # Dummy DataFrame sebagai input
        df = pd.DataFrame({
            "Title": ["T-Shirt Cotton Unisex", "Blazer Formal Wanita"],
            "Price": [120000, 350000],
            "Rating": [4.5, 4.7],
            "Colors": ["Red, Black", "Navy"],
            "Size": ["M, L", "S, M"],
            "Gender": ["Unisex", "Female"],
            "Timestamp": ["2025-05-15 10:00:00", "2025-05-15 10:05:00"]
        })


        # Mock chaining method update().execute() untuk service Google Sheets
        mock_service = MagicMock()
        mock_values = mock_service.spreadsheets.return_value.values.return_value
        mock_values.update.return_value.execute.return_value = {'updatedCells': 6}
        mock_build.return_value = mock_service

        # Menjalankan fungsi
        store_df_to_google_sheets(df)

        # Memastikan fungsi update dipanggil sekali
        mock_values.update.assert_called_once()

    @patch('utils.store_to_google_sheets.Credentials.from_service_account_file', side_effect=FileNotFoundError)
    def test_store_df_to_google_sheets_file_not_found(self, mock_creds):
        """Test jika file kredensial tidak ditemukan (FileNotFoundError)"""
        df = pd.DataFrame({'Test': [1, 2]})
        with self.assertLogs(level='INFO') as cm:
            store_df_to_google_sheets(df)