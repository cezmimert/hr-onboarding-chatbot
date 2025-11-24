"""
MCP Tools for Google Sheets Integration
Cevaplanamayan soruları Google Sheets'e loglar.
"""

import os
from datetime import datetime
from typing import Optional
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

try:
    from google.auth.transport.requests import Request
except ImportError:
    Request = None  # Fallback if not available

load_dotenv()

# Google Sheets API scope
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# Spreadsheet ID - Environment variable'dan alınacak
SPREADSHEET_ID = os.getenv("GOOGLE_SHEET_ID", "")
SHEET_NAME = "Onboarding_Chat_Knowledge_Gaps"

# Credentials dosyası yolu
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"


def get_google_sheets_service():
    """
    Google Sheets API servisini döner.
    Credentials yoksa OAuth flow başlatır.
    """
    creds = None
    
    # Token dosyası varsa yükle
    if os.path.exists(TOKEN_FILE):
        try:
            creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
        except Exception as e:
            print(f"Warning: Could not load token file: {e}")
            creds = None
    
    # Geçerli credentials yoksa OAuth flow
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token and Request:
            try:
                creds.refresh(Request())
            except Exception as e:
                print(f"Warning: Could not refresh token: {e}")
                creds = None
        
        if not creds or not creds.valid:
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(
                    f"'{CREDENTIALS_FILE}' dosyası bulunamadı. "
                    "Google Cloud Console'dan OAuth 2.0 credentials indirip proje klasörüne ekleyin."
                )
            try:
                flow = InstalledAppFlow.from_client_secrets_file(
                    CREDENTIALS_FILE, SCOPES
                )
                creds = flow.run_local_server(port=0)
            except Exception as e:
                error_msg = str(e)
                if "access_denied" in error_msg.lower() or "403" in error_msg:
                    raise Exception(
                        "Google OAuth hatası: E-posta adresiniz test kullanıcıları listesinde değil. "
                        "Google Cloud Console'da OAuth consent screen'den test kullanıcısı olarak ekleyin. "
                        f"Hata: {error_msg}"
                    )
                raise
        
        # Token'ı kaydet
        try:
            with open(TOKEN_FILE, 'w') as token:
                token.write(creds.to_json())
        except Exception as e:
            print(f"Warning: Could not save token: {e}")
    
    return build('sheets', 'v4', credentials=creds)


def initialize_sheet():
    """
    Google Sheet'te gerekli başlıkları oluşturur (eğer yoksa).
    Sheet yoksa önce oluşturur.
    """
    if not SPREADSHEET_ID:
        print("Warning: GOOGLE_SHEET_ID not set. Logging will be skipped.")
        return False
    
    try:
        service = get_google_sheets_service()
        sheet = service.spreadsheets()
        
        # Önce spreadsheet'teki tüm sheet'leri kontrol et
        spreadsheet = sheet.get(spreadsheetId=SPREADSHEET_ID).execute()
        sheet_names = [s['properties']['title'] for s in spreadsheet.get('sheets', [])]
        
        # Sheet yoksa oluştur
        if SHEET_NAME not in sheet_names:
            print(f"Sheet '{SHEET_NAME}' not found. Creating it...")
            requests = [{
                'addSheet': {
                    'properties': {
                        'title': SHEET_NAME
                    }
                }
            }]
            sheet.batchUpdate(
                spreadsheetId=SPREADSHEET_ID,
                body={'requests': requests}
            ).execute()
            print(f"Sheet '{SHEET_NAME}' created successfully.")
        
        # Sheet'in var olup olmadığını kontrol et
        try:
            result = sheet.values().get(
                spreadsheetId=SPREADSHEET_ID,
                range=f"{SHEET_NAME}!A1:F1"
            ).execute()
            
            # Başlıklar varsa işlem yapma
            if result.get('values'):
                print(f"Sheet '{SHEET_NAME}' already has headers.")
                return True
        except HttpError as e:
            # Sheet var ama boş olabilir, başlıkları ekleyelim
            print(f"Sheet exists but may be empty. Adding headers...")
        
        # Başlıkları oluştur
        headers = [
            ["timestamp", "user_email", "user_role", "question_text", "retr_score", "response_type"]
        ]
        
        sheet.values().update(
            spreadsheetId=SPREADSHEET_ID,
            range=f"{SHEET_NAME}!A1",
            valueInputOption="RAW",
            body={"values": headers}
        ).execute()
        
        print(f"Sheet '{SHEET_NAME}' initialized successfully with headers.")
        return True
        
    except HttpError as error:
        error_details = error.error_details if hasattr(error, 'error_details') else str(error)
        print(f"Error initializing sheet: {error_details}")
        return False
    except Exception as e:
        print(f"Error initializing sheet: {e}")
        return False


def log_question_to_sheet(
    user_email: str,
    user_role: str,
    question: str,
    retrieval_score: float,
    response_type: str = "no_context"
) -> bool:
    """
    Cevaplanamayan veya düşük güvenli soruyu Google Sheet'e loglar.
    
    Args:
        user_email: Kullanıcı e-posta adresi
        user_role: Kullanıcı rolü (örn: "Junior_Pricing")
        question: Soru metni
        retrieval_score: Retrieval similarity score
        response_type: "no_context" veya "low_confidence"
        
    Returns:
        Başarılı ise True
    """
    if not SPREADSHEET_ID:
        print(f"[SHEET LOG] Warning: GOOGLE_SHEET_ID not set. Question NOT logged: {question[:50]}...")
        return False
    
    try:
        service = get_google_sheets_service()
        sheet = service.spreadsheets()
        
        # Timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Yeni satır
        values = [[
            timestamp,
            user_email,
            user_role,
            question,
            f"{retrieval_score:.2f}",
            response_type
        ]]
        
        # Sheet'e ekle
        sheet.values().append(
            spreadsheetId=SPREADSHEET_ID,
            range=f"{SHEET_NAME}!A:F",
            valueInputOption="RAW",
            insertDataOption="INSERT_ROWS",
            body={"values": values}
        ).execute()
        
        print(f"[SHEET LOG] ✓ Question logged to sheet: {question[:50]}... (Score: {retrieval_score:.2f})")
        return True
        
    except HttpError as error:
        error_details = error.error_details if hasattr(error, 'error_details') else str(error)
        print(f"[SHEET LOG] ✗ HTTP Error logging to sheet: {error_details}")
        print(f"[SHEET LOG] Question that failed: {question[:50]}...")
        return False
    except FileNotFoundError as e:
        print(f"[SHEET LOG] ✗ {e}")
        print(f"[SHEET LOG] Question NOT logged: {question[:50]}...")
        return False
    except Exception as e:
        error_msg = str(e)
        print(f"[SHEET LOG] ✗ Error logging to sheet: {error_msg}")
        print(f"[SHEET LOG] Question that failed: {question[:50]}...")
        if "access_denied" in error_msg.lower() or "403" in error_msg or "test user" in error_msg.lower():
            print(f"[SHEET LOG] → OAuth hatası: Google Cloud Console'da test kullanıcısı ekleyin.")
        return False

