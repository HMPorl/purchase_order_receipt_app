# Configuration file for Purchase Order Receipt System

# Application Settings
APP_TITLE = "Purchase Order Receipt System"
APP_ICON = "📦"
VERSION = "1.0.0"

# File Upload Settings
ALLOWED_EXCEL_EXTENSIONS = ['xlsx', 'xls']
ALLOWED_IMAGE_EXTENSIONS = ['jpg', 'jpeg', 'png']
MAX_FILE_SIZE_MB = 10

# Default Column Mappings (can be customized per upload)
DEFAULT_COLUMN_MAPPING = {
    'po_number': ['PO Number', 'Purchase Order', 'PO_Number', 'Order Number'],
    'supplier': ['Supplier', 'Vendor', 'Company', 'Supplier Name'],
    'amount': ['Amount', 'Value', 'Total', 'Cost', 'Price'],
    'description': ['Description', 'Details', 'Item', 'Product'],
    'date': ['Date', 'Order Date', 'Purchase Date', 'Created Date'],
    'status': ['Status', 'State', 'Condition']
}

# Google Sheets Settings
GOOGLE_SHEETS_SCOPES = [
    'https://spreadsheets.google.com/feeds',
    'https://www.googleapis.com/auth/drive'
]

# Export Settings
EXPORT_FORMATS = ['Excel', 'Google Sheets']
DEFAULT_WORKSHEET_NAME = "PO_Receipt_Data"

# UI Settings
ITEMS_PER_PAGE = 10
PHOTO_DISPLAY_WIDTH = 200

# Security Settings
REQUIRE_NAME_FOR_RECEIPT = True
REQUIRE_PHOTO_FOR_RECEIPT = False
REQUIRE_CONFIRMATION_CHECKBOX = True
