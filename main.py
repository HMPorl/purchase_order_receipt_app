import streamlit as st
import pandas as pd
import os
from datetime import datetime
import io
from PIL import Image
import base64

# Set page config
st.set_page_config(
    page_title="Purchase Order Receipt System",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'po_data' not in st.session_state:
    st.session_state.po_data = None
if 'selected_po' not in st.session_state:
    st.session_state.selected_po = None
if 'receipted_pos' not in st.session_state:
    st.session_state.receipted_pos = []

def main():
    st.title("📦 Purchase Order Receipt System")
    st.markdown("---")
    
    # Sidebar for navigation
    with st.sidebar:
        st.header("Navigation")
        page = st.selectbox(
            "Select Page:",
            ["Upload PO Data", "Receipt POs", "Export Results", "Settings"]
        )
    
    if page == "Upload PO Data":
        upload_po_data()
    elif page == "Receipt POs":
        receipt_pos()
    elif page == "Export Results":
        export_results()
    elif page == "Settings":
        settings_page()

def upload_po_data():
    st.header("📊 Upload Purchase Order Data")
    
    uploaded_file = st.file_uploader(
        "Choose an Excel file with Purchase Order data",
        type=['xlsx', 'xls'],
        help="Upload an Excel file containing purchase order information"
    )
    
    if uploaded_file is not None:
        try:
            # Read the Excel file
            df = pd.read_excel(uploaded_file)
            
            # Display preview
            st.success("✅ File uploaded successfully!")
            st.subheader("Data Preview")
            st.dataframe(df.head())
            
            # Column mapping
            st.subheader("Column Mapping")
            st.info("Please map the columns from your Excel file to the required fields:")
            
            columns = df.columns.tolist()
            
            col1, col2 = st.columns(2)
            
            with col1:
                po_number_col = st.selectbox("Purchase Order Number", columns, key="po_num")
                supplier_col = st.selectbox("Supplier/Vendor", columns, key="supplier")
                amount_col = st.selectbox("Amount/Value", columns, key="amount")
            
            with col2:
                description_col = st.selectbox("Description", columns, key="description")
                date_col = st.selectbox("Order Date", columns, key="date")
                status_col = st.selectbox("Status (Optional)", columns + [None], key="status")
            
            if st.button("Process Data", type="primary"):
                # Create standardized dataframe
                processed_df = pd.DataFrame({
                    'PO_Number': df[po_number_col],
                    'Supplier': df[supplier_col],
                    'Amount': df[amount_col],
                    'Description': df[description_col],
                    'Order_Date': df[date_col],
                    'Status': df[status_col] if status_col else 'Pending',
                    'Receipted': False,
                    'Receipt_Date': None,
                    'Receipt_Photo': None,
                    'Receipted_By': None
                })
                
                st.session_state.po_data = processed_df
                st.success(f"✅ Processed {len(processed_df)} purchase orders!")
                st.balloons()
                
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")

def receipt_pos():
    st.header("📝 Receipt Purchase Orders")
    
    if st.session_state.po_data is None:
        st.warning("⚠️ Please upload purchase order data first!")
        return
    
    # Filter options
    col1, col2 = st.columns(2)
    
    with col1:
        filter_status = st.selectbox(
            "Filter by Status:",
            ["All", "Pending", "Receipted"],
            index=1  # Default to Pending
        )
    
    with col2:
        search_term = st.text_input("Search PO Number or Supplier:")
    
    # Filter data
    filtered_data = st.session_state.po_data.copy()
    
    if filter_status == "Pending":
        filtered_data = filtered_data[filtered_data['Receipted'] == False]
    elif filter_status == "Receipted":
        filtered_data = filtered_data[filtered_data['Receipted'] == True]
    
    if search_term:
        mask = (
            filtered_data['PO_Number'].astype(str).str.contains(search_term, case=False, na=False) |
            filtered_data['Supplier'].astype(str).str.contains(search_term, case=False, na=False)
        )
        filtered_data = filtered_data[mask]
    
    if len(filtered_data) == 0:
        st.info("No purchase orders found matching your criteria.")
        return
    
    # Display POs
    st.subheader(f"Purchase Orders ({len(filtered_data)} found)")
    
    for idx, row in filtered_data.iterrows():
        with st.expander(f"PO: {row['PO_Number']} - {row['Supplier']} - ${row['Amount']:.2f}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.write(f"**Description:** {row['Description']}")
                st.write(f"**Order Date:** {row['Order_Date']}")
                st.write(f"**Status:** {row['Status']}")
                
                if row['Receipted']:
                    st.success(f"✅ Receipted on {row['Receipt_Date']} by {row['Receipted_By']}")
                    if row['Receipt_Photo']:
                        st.image(row['Receipt_Photo'], caption="Receipt Photo", width=200)
            
            with col2:
                if not row['Receipted']:
                    if st.button(f"Receipt This PO", key=f"receipt_{idx}"):
                        st.session_state.selected_po = idx
                        st.rerun()

def receipt_pos():
    st.header("📝 Receipt Purchase Orders")
    
    if st.session_state.po_data is None:
        st.warning("⚠️ Please upload purchase order data first!")
        return
    
    # If a PO is selected for receipting
    if st.session_state.selected_po is not None:
        receipt_single_po()
        return
    
    # Filter options
    col1, col2 = st.columns(2)
    
    with col1:
        filter_status = st.selectbox(
            "Filter by Status:",
            ["All", "Pending", "Receipted"],
            index=1  # Default to Pending
        )
    
    with col2:
        search_term = st.text_input("Search PO Number or Supplier:")
    
    # Filter data
    filtered_data = st.session_state.po_data.copy()
    
    if filter_status == "Pending":
        filtered_data = filtered_data[filtered_data['Receipted'] == False]
    elif filter_status == "Receipted":
        filtered_data = filtered_data[filtered_data['Receipted'] == True]
    
    if search_term:
        mask = (
            filtered_data['PO_Number'].astype(str).str.contains(search_term, case=False, na=False) |
            filtered_data['Supplier'].astype(str).str.contains(search_term, case=False, na=False)
        )
        filtered_data = filtered_data[mask]
    
    if len(filtered_data) == 0:
        st.info("No purchase orders found matching your criteria.")
        return
    
    # Display POs
    st.subheader(f"Purchase Orders ({len(filtered_data)} found)")
    
    for idx, row in filtered_data.iterrows():
        with st.expander(f"PO: {row['PO_Number']} - {row['Supplier']} - ${row['Amount']:.2f}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.write(f"**Description:** {row['Description']}")
                st.write(f"**Order Date:** {row['Order_Date']}")
                st.write(f"**Status:** {row['Status']}")
                
                if row['Receipted']:
                    st.success(f"✅ Receipted on {row['Receipt_Date']} by {row['Receipted_By']}")
                    if row['Receipt_Photo']:
                        # Display base64 encoded image
                        try:
                            image_data = base64.b64decode(row['Receipt_Photo'])
                            image = Image.open(io.BytesIO(image_data))
                            st.image(image, caption="Receipt Photo", width=200)
                        except:
                            st.write("Receipt photo available")
            
            with col2:
                if not row['Receipted']:
                    if st.button(f"Receipt This PO", key=f"receipt_{idx}"):
                        st.session_state.selected_po = idx
                        st.rerun()

def receipt_single_po():
    """Handle the receipting of a single PO"""
    idx = st.session_state.selected_po
    po_row = st.session_state.po_data.iloc[idx]
    
    st.header(f"📝 Receipting PO: {po_row['PO_Number']}")
    
    # Display PO details
    with st.container():
        st.subheader("Purchase Order Details")
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**PO Number:** {po_row['PO_Number']}")
            st.write(f"**Supplier:** {po_row['Supplier']}")
            st.write(f"**Amount:** ${po_row['Amount']:.2f}")
        
        with col2:
            st.write(f"**Description:** {po_row['Description']}")
            st.write(f"**Order Date:** {po_row['Order_Date']}")
    
    st.markdown("---")
    
    # Receipt form
    with st.form("receipt_form"):
        st.subheader("Receipt Information")
        
        # User name
        receipted_by = st.text_input("Your Name:", placeholder="Enter your full name")
        
        # Photo upload
        st.subheader("Receipt Photo")
        uploaded_photo = st.file_uploader(
            "Upload a photo of the receipt:",
            type=['jpg', 'jpeg', 'png'],
            help="Take a clear photo of the receipt/delivery note"
        )
        
        # Optional notes
        notes = st.text_area("Additional Notes (Optional):", placeholder="Any additional comments about the receipt...")
        
        # Confirmation
        st.subheader("Confirmation")
        confirm_receipt = st.checkbox("I confirm that I have received the goods/services for this purchase order")
        
        # Submit buttons
        col1, col2 = st.columns(2)
        
        with col1:
            submit_receipt = st.form_submit_button("✅ Confirm Receipt", type="primary", disabled=not confirm_receipt)
        
        with col2:
            cancel_receipt = st.form_submit_button("❌ Cancel")
    
    if cancel_receipt:
        st.session_state.selected_po = None
        st.rerun()
    
    if submit_receipt and confirm_receipt:
        if not receipted_by.strip():
            st.error("Please enter your name")
            return
        
        # Process the receipt
        receipt_data = {
            'Receipted': True,
            'Receipt_Date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'Receipted_By': receipted_by.strip(),
            'Receipt_Notes': notes
        }
        
        # Handle photo
        if uploaded_photo is not None:
            # Convert image to base64 for storage
            image = Image.open(uploaded_photo)
            buffered = io.BytesIO()
            image.save(buffered, format="JPEG")
            img_str = base64.b64encode(buffered.getvalue()).decode()
            receipt_data['Receipt_Photo'] = img_str
        
        # Update the dataframe
        for key, value in receipt_data.items():
            st.session_state.po_data.loc[idx, key] = value
        
        st.success("✅ Purchase order receipted successfully!")
        st.balloons()
        
        # Clear selection
        st.session_state.selected_po = None
        
        # Auto-refresh after a short delay
        st.rerun()

def export_results():
    st.header("📤 Export Results")
    
    if st.session_state.po_data is None:
        st.warning("⚠️ No data to export. Please upload and process purchase orders first!")
        return
    
    # Summary statistics
    total_pos = len(st.session_state.po_data)
    receipted_pos = len(st.session_state.po_data[st.session_state.po_data['Receipted'] == True])
    pending_pos = total_pos - receipted_pos
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total POs", total_pos)
    with col2:
        st.metric("Receipted", receipted_pos)
    with col3:
        st.metric("Pending", pending_pos)
    
    st.markdown("---")
    
    # Export options
    st.subheader("Export Options")
    
    export_filter = st.selectbox(
        "What to export:",
        ["All Data", "Receipted Only", "Pending Only"]
    )
    
    # Filter data based on selection
    export_data = st.session_state.po_data.copy()
    
    if export_filter == "Receipted Only":
        export_data = export_data[export_data['Receipted'] == True]
    elif export_filter == "Pending Only":
        export_data = export_data[export_data['Receipted'] == False]
    
    # Preview export data
    st.subheader("Export Preview")
    st.dataframe(export_data)
    
    if len(export_data) > 0:
        # Export to Excel
        def create_excel_download():
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
                # Remove the Receipt_Photo column for Excel export (too large)
                export_df = export_data.drop('Receipt_Photo', axis=1, errors='ignore')
                export_df.to_excel(writer, index=False, sheet_name='PO_Receipt_Data')
                
                # Get workbook and worksheet
                workbook = writer.book
                worksheet = writer.sheets['PO_Receipt_Data']
                
                # Add formatting
                header_format = workbook.add_format({
                    'bold': True,
                    'text_wrap': True,
                    'valign': 'top',
                    'fg_color': '#D7E4BC',
                    'border': 1
                })
                
                # Apply header format
                for col_num, value in enumerate(export_df.columns.values):
                    worksheet.write(0, col_num, value, header_format)
                
                # Adjust column widths
                worksheet.set_column('A:A', 15)  # PO Number
                worksheet.set_column('B:B', 20)  # Supplier
                worksheet.set_column('C:C', 12)  # Amount
                worksheet.set_column('D:D', 30)  # Description
                worksheet.set_column('E:E', 15)  # Order Date
                worksheet.set_column('F:J', 15)  # Other columns
            
            output.seek(0)
            return output
        
        excel_data = create_excel_download()
        
        st.download_button(
            label="📥 Download Excel File",
            data=excel_data,
            file_name=f"PO_Receipt_Export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        
        # Google Sheets integration section
        st.markdown("---")
        st.subheader("🔗 Google Sheets Integration")
        st.info("For write-back capabilities, you can integrate with Google Sheets:")
        
        with st.expander("Google Sheets Setup Instructions"):
            st.markdown("""
            **To set up Google Sheets integration:**
            
            1. **Create a Google Sheets document** for your PO data
            2. **Set up Google Service Account:**
               - Go to Google Cloud Console
               - Create a new project or select existing
               - Enable Google Sheets API
               - Create service account credentials
               - Download the JSON key file
            
            3. **Share your Google Sheet** with the service account email
            4. **Upload the credentials file** using the file uploader below
            5. **Enter your Google Sheet ID** (found in the URL)
            """)
        
        # Google Sheets Integration
        from google_sheets_integration import setup_google_sheets_integration, export_to_google_sheets
        
        gs_connected = setup_google_sheets_integration()
        
        if gs_connected and len(export_data) > 0:
            st.markdown("---")
            
            worksheet_name = st.text_input(
                "📋 Worksheet Name:",
                value="PO_Receipt_Data",
                help="Name for the worksheet in Google Sheets"
            )
            
            if st.button("📤 Export to Google Sheets", type="primary"):
                with st.spinner("Exporting to Google Sheets..."):
                    success, message = export_to_google_sheets(export_data, worksheet_name)
                    
                    if success:
                        st.success(message)
                        
                        # Show link to sheet
                        if hasattr(st.session_state, 'gs_manager') and st.session_state.gs_manager.sheet:
                            sheet_url = st.session_state.gs_manager.get_sheet_url()
                            if sheet_url:
                                st.markdown(f"🔗 **View in Google Sheets:** [Open Sheet]({sheet_url})")
                    else:
                        st.error(message)

def settings_page():
    st.header("⚙️ Settings")
    
    st.subheader("Application Settings")
    
    # Clear data option
    if st.button("🗑️ Clear All Data", type="secondary"):
        if st.checkbox("I understand this will delete all uploaded data"):
            st.session_state.po_data = None
            st.session_state.selected_po = None
            st.session_state.receipted_pos = []
            st.success("✅ All data cleared!")
            st.rerun()
    
    st.markdown("---")
    
    # About
    st.subheader("About")
    st.markdown("""
    **Purchase Order Receipt System v1.0**
    
    This application helps streamline the purchase order receipt process by:
    - Uploading Excel files with PO data
    - Allowing users to acknowledge receipt of goods/services
    - Capturing receipt photos
    - Exporting results for accounts processing
    
    **Features:**
    - 📊 Excel file upload and processing
    - 📝 PO receipt acknowledgment
    - 📷 Photo capture for receipts
    - 📤 Export to Excel
    - 🔗 Google Sheets integration (optional)
    """)

if __name__ == "__main__":
    main()
