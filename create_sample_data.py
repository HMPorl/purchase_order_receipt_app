import pandas as pd
from datetime import datetime, timedelta
import random

# Sample data for testing
sample_data = [
    {
        'PO_Number': 'PO-2024-001',
        'Supplier': 'Office Supplies Ltd',
        'Amount': 245.50,
        'Description': 'Stationery and office materials',
        'Order_Date': '2024-01-15',
        'Status': 'Pending'
    },
    {
        'PO_Number': 'PO-2024-002',
        'Supplier': 'Tech Solutions Inc',
        'Amount': 1299.99,
        'Description': 'Computer equipment and accessories',
        'Order_Date': '2024-01-18',
        'Status': 'Pending'
    },
    {
        'PO_Number': 'PO-2024-003',
        'Supplier': 'Facilities Management Co',
        'Amount': 450.00,
        'Description': 'Cleaning supplies and maintenance',
        'Order_Date': '2024-01-20',
        'Status': 'Pending'
    },
    {
        'PO_Number': 'PO-2024-004',
        'Supplier': 'Printing Services',
        'Amount': 89.99,
        'Description': 'Business cards and marketing materials',
        'Order_Date': '2024-01-22',
        'Status': 'Pending'
    },
    {
        'PO_Number': 'PO-2024-005',
        'Supplier': 'Catering Solutions',
        'Amount': 320.00,
        'Description': 'Meeting refreshments and lunch',
        'Order_Date': '2024-01-25',
        'Status': 'Pending'
    }
]

# Create DataFrame
df = pd.DataFrame(sample_data)

# Save to Excel
df.to_excel('sample_purchase_orders.xlsx', index=False, sheet_name='Purchase_Orders')

print("Sample Excel file 'sample_purchase_orders.xlsx' created successfully!")
print(f"Contains {len(sample_data)} sample purchase orders")
print("\nSample data preview:")
print(df.to_string(index=False))
