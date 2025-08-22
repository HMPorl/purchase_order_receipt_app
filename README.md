# Purchase Order Receipt System

A Streamlit-based application that allows an Accounts department to upload Excel sheets with purchase order data, enables end users to acknowledge receipt of purchase orders, and exports the results back to spreadsheets.

## Features

- 📊 **Excel Upload**: Upload Excel files containing purchase order data
- 📝 **PO Receipt**: Select and acknowledge receipt of purchase orders
- 📷 **Photo Capture**: Take photos of receipts/delivery notes
- 📤 **Export Options**: Export results to Excel or Google Sheets
- 🔗 **Google Sheets Integration**: Write-back capabilities to Google Sheets for security

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   streamlit run main.py
   ```

## Usage

### 1. Upload Purchase Order Data
- Navigate to "Upload PO Data" page
- Upload an Excel file (.xlsx or .xls) containing purchase order information
- Map columns from your Excel file to the required fields:
  - Purchase Order Number
  - Supplier/Vendor
  - Amount/Value
  - Description
  - Order Date
  - Status (optional)

### 2. Receipt Purchase Orders
- Go to "Receipt POs" page
- Filter by status (Pending/Receipted) or search by PO number/supplier
- Click "Receipt This PO" for any pending purchase order
- Fill in receipt information:
  - Your name
  - Upload receipt photo
  - Add optional notes
  - Confirm receipt checkbox

### 3. Export Results
- Visit "Export Results" page
- View summary statistics
- Choose export filter (All Data/Receipted Only/Pending Only)
- Download Excel file or export to Google Sheets

## Google Sheets Integration

For secure write-back capabilities, the system supports Google Sheets integration:

### Setup Steps:

1. **Create Google Cloud Project:**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create new project or select existing

2. **Enable Google Sheets API:**
   - Navigate to "APIs & Services" > "Library"
   - Search and enable "Google Sheets API"

3. **Create Service Account:**
   - Go to "APIs & Services" > "Credentials"
   - Create service account with JSON key

4. **Share Google Sheet:**
   - Share your Google Sheet with the service account email
   - Grant "Editor" permissions

5. **Configure in App:**
   - Upload service account JSON file
   - Enter Google Sheet ID from URL

## File Structure

```
purchase_order_receipt_app/
├── main.py                    # Main Streamlit application
├── google_sheets_integration.py  # Google Sheets functionality
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## Data Schema

The application expects and processes the following data fields:

- **PO_Number**: Purchase Order identifier
- **Supplier**: Vendor/supplier name
- **Amount**: Purchase order value
- **Description**: Item/service description
- **Order_Date**: Date of purchase order
- **Status**: Current status (Pending/Receipted)
- **Receipted**: Boolean flag for receipt status
- **Receipt_Date**: Date/time of receipt
- **Receipt_Photo**: Base64 encoded receipt image
- **Receipted_By**: Name of person who receipted
- **Receipt_Notes**: Additional notes

## Security Considerations

- The application doesn't require write-back privileges to Office 365
- Google Sheets integration provides secure write-back capabilities
- Receipt photos are stored as base64 encoded strings
- Service account credentials provide controlled access

## Requirements

- Python 3.7+
- Streamlit
- Pandas
- OpenPyXL (Excel support)
- Pillow (Image processing)
- Google Sheets API libraries (optional)

## Support

For issues or questions, refer to the application settings page or contact your IT support team.
