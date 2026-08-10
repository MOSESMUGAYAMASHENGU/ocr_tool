"""
EXCEL EXPORTER MODULE

This module saves your extracted data to Excel and CSV files

How it works:
1) Takes a DataFrame with your data
2) Saves it to Excel with auto-sized columns
3) Saves it to CSV for universal compatibility

"""

# IMPORT STATEMENTS:
import pandas as pd     # For data manipulation
from openpyxl.utils import get_column_letter    # For autosizing columns in Excel

# FUNCTION 1: save_to_excel()

# Purpose: Save DataFrame to a clean Excel file

# What this function does:
# 1. Checks if we have data
# 2. Creates an Excel file with the data
# 3. Auto-sizes columns for readability
# 4. Saves the file

def save_to_excel (df: pd.DataFrame, output_filename: str = "extracted_data.xlsx"):
    """
    Saves DataFrame to a clean Excel file.
    
    Args:
    df: DataFrame to save
    output_filename: Output filename (default: "extracted_data.xlsx
    
    Example:
    save_to_excel(df, "my_data.xlsx")
    """

    # Step 1: Check if we have data
    if df.empty:
        print("No data to export")
        return

    print(f"Saving Excel file: {output_filename}...")

    # Step 2: Save to Excel
    # we use pd.ExcelWriter to create the file
    # startrow = 1 leaves row 1 empty for potential headers
    # index = False means we don't save row numbers
    with pd.ExcelWriter(output_filename, engine = 'openpyxl') as writer:
        df.to_excel(writer, index = False, sheet_name='Extracted Data', startrow = 1)

    # Step 3: Autosize columns for readability
    # This makes sure each column is wide enough to show all text
    ws = writer.sheets['Extracted Data']

    for col in ws.columns:
        # Find the longest value in the column
        max_len = max(
            (len(str(cell.value or '')) for cell in col if cell.row > 1),
            default = 10
        )
        # Set column width (max 50 characters)
        col_letter = get_column_letter(col[0].column)
        ws.column_dimensions[col_letter].width = min(max_len + 4, 50)

    print(f"Excel file saved: {output_filename}")


# FUNCTION 2: save_to_csv()
# Purpose: Save DataFrame to CSV file

# What this function does:
# 1. Checks if we have data
# 2. Saves to CSV (simpler format, no styling)

def save_to_CSV (df: pd.DataFrame, output_filename: str = "extracted_data.csv"):
    """
    Saves DataFrame to CSV file.
    
    Args: 
        df: DataFrame to save
        output_filename: Output filename (default: "extracted_data.csv")
        
    Example:
    save_to_csv(df, "my_data.csv")
    """

    # STEP 1: Check if we have data:
    if df.empty:
        print("No data to export")
        return

    # STEP 2: Save to CSV
    # index = False means we don't save row numbers
    df.to_csv(output_filename, index = False)
    print(f"CSV file saved: {output_filename}")