import gspread
from google.oauth2.service_account import Credentials
import pandas as pd
import json
import streamlit as st
from datetime import datetime

class GoogleSheetsManager:
    def __init__(self):
        self.client = None
        self.sheet = None
        
    def authenticate(self, credentials_json, sheet_id):
        """Authenticate with Google Sheets using service account credentials"""
        try:
            # Define the scope
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            
            # Load credentials from JSON
            if isinstance(credentials_json, str):
                creds_dict = json.loads(credentials_json)
            else:
                creds_dict = json.load(credentials_json)
            
            # Create credentials object
            credentials = Credentials.from_service_account_info(creds_dict, scopes=scope)
            
            # Authorize the client
            self.client = gspread.authorize(credentials)
            
            # Open the spreadsheet
            self.sheet = self.client.open_by_key(sheet_id)
            
            return True, "Successfully connected to Google Sheets!"
            
        except Exception as e:
            return False, f"Authentication failed: {str(e)}"
    
    def create_or_update_worksheet(self, worksheet_name, dataframe):
        """Create or update a worksheet with the provided data"""
        try:
            # Check if worksheet exists
            try:
                worksheet = self.sheet.worksheet(worksheet_name)
                # Clear existing data
                worksheet.clear()
            except gspread.WorksheetNotFound:
                # Create new worksheet
                worksheet = self.sheet.add_worksheet(title=worksheet_name, rows=1000, cols=26)
            
            # Prepare data for upload
            # Remove Receipt_Photo column if it exists (too large for sheets)
            upload_df = dataframe.drop('Receipt_Photo', axis=1, errors='ignore')
            
            # Convert dataframe to list of lists
            data = [upload_df.columns.values.tolist()] + upload_df.values.tolist()
            
            # Upload data
            worksheet.update('A1', data)
            
            # Format header row
            worksheet.format('A1:Z1', {
                'backgroundColor': {'red': 0.84, 'green': 0.89, 'blue': 0.74},
                'textFormat': {'bold': True}
            })
            
            # Auto-resize columns
            worksheet.columns_auto_resize(0, len(upload_df.columns))
            
            return True, f"Successfully updated worksheet '{worksheet_name}' with {len(upload_df)} rows"
            
        except Exception as e:
            return False, f"Failed to update worksheet: {str(e)}"
    
    def export_po_data(self, po_dataframe, worksheet_name="PO_Receipt_Data"):
        """Export PO data to Google Sheets"""
        if self.sheet is None:
            return False, "Not authenticated with Google Sheets"
        
        try:
            # Add export timestamp
            export_df = po_dataframe.copy()
            export_df['Export_Timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            success, message = self.create_or_update_worksheet(worksheet_name, export_df)
            return success, message
            
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def get_sheet_url(self):
        """Get the URL of the current sheet"""
        if self.sheet:
            return f"https://docs.google.com/spreadsheets/d/{self.sheet.id}/edit"
        return None
    
    def list_worksheets(self):
        """List all worksheets in the spreadsheet"""
        if self.sheet:
            return [ws.title for ws in self.sheet.worksheets()]
        return []

def setup_google_sheets_integration():
    """Streamlit UI for setting up Google Sheets integration"""
    st.subheader("🔗 Google Sheets Integration Setup")
    
    # Instructions
    with st.expander("📋 Setup Instructions", expanded=False):
        st.markdown("""
        **Step-by-step setup:**
        
        1. **Create a Google Cloud Project:**
           - Go to [Google Cloud Console](https://console.cloud.google.com/)
           - Create a new project or select an existing one
        
        2. **Enable Google Sheets API:**
           - Navigate to "APIs & Services" > "Library"
           - Search for "Google Sheets API" and enable it
        
        3. **Create Service Account:**
           - Go to "APIs & Services" > "Credentials"
           - Click "Create Credentials" > "Service Account"
           - Fill in the details and create
        
        4. **Download Credentials:**
           - Click on the created service account
           - Go to "Keys" tab
           - Click "Add Key" > "Create New Key" > "JSON"
           - Download the JSON file
        
        5. **Share Your Google Sheet:**
           - Open your Google Sheet
           - Click "Share" button
           - Add the service account email (found in the JSON file)
           - Give "Editor" permissions
        
        6. **Get Sheet ID:**
           - Copy the ID from your Google Sheet URL
           - URL format: `https://docs.google.com/spreadsheets/d/SHEET_ID/edit`
        """)
    
    # Initialize Google Sheets manager in session state
    if 'gs_manager' not in st.session_state:
        st.session_state.gs_manager = GoogleSheetsManager()
    
    # File upload for credentials
    creds_file = st.file_uploader(
        "📁 Upload Service Account JSON Credentials:",
        type=['json'],
        help="Upload the JSON credentials file from Google Cloud Console"
    )
    
    # Sheet ID input
    sheet_id = st.text_input(
        "📋 Google Sheet ID:",
        placeholder="1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms",
        help="Find this in your Google Sheet URL between '/d/' and '/edit'"
    )
    
    # Authentication
    if creds_file and sheet_id:
        if st.button("🔗 Connect to Google Sheets", type="primary"):
            with st.spinner("Connecting to Google Sheets..."):
                success, message = st.session_state.gs_manager.authenticate(creds_file, sheet_id)
                
                if success:
                    st.success(message)
                    st.session_state.gs_connected = True
                    
                    # Show sheet info
                    sheet_url = st.session_state.gs_manager.get_sheet_url()
                    if sheet_url:
                        st.markdown(f"📊 **Connected Sheet:** [Open in Google Sheets]({sheet_url})")
                    
                    worksheets = st.session_state.gs_manager.list_worksheets()
                    if worksheets:
                        st.write("📋 **Existing Worksheets:**", ", ".join(worksheets))
                
                else:
                    st.error(message)
                    st.session_state.gs_connected = False
    
    return st.session_state.get('gs_connected', False)

def export_to_google_sheets(po_data, worksheet_name="PO_Receipt_Data"):
    """Export data to Google Sheets"""
    if 'gs_manager' not in st.session_state:
        return False, "Google Sheets not configured"
    
    gs_manager = st.session_state.gs_manager
    
    if gs_manager.sheet is None:
        return False, "Not connected to Google Sheets"
    
    return gs_manager.export_po_data(po_data, worksheet_name)
