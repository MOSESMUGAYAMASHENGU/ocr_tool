"""
DATA COMBINER MODULE

- This module combines  multiple CSV chunks from OCR into a single clean DataFrame.
- It does not add extra columns or make assumptions about the data.
- It simply combines and cleans what was extracted.

How it works:
1) Takes a list of CSV strings
2) Combines them into one big CSV
3) Parses into a Pandas DataFrame
4) Cleans the data (removes empty rows, strips spaces)
5) Returns the clean Dataframe
"""

# Get the necesary imports
import pandas as pd         # For data manipulation and CSV handling
from io import StringIO     # For treating strings like files 

# FUNCTION 1: combine_csv_chunks()

# Purpose: Combine multiple CSV strings into one clean Dataframe

# What this function does:
# 1) Checks if we have any data
# 2) Joins all CSV strings together with newlines
# 3) Parses the combined CSV into a Dataframe
# 4) Cleans column names and data 
# 5) Removes completely empty rows
# 6) Returns the cleaned dataframe

def combine_csv_chunks(csv_chunks: list) -> pd.DataFrame:
    """
    Combines multiple CSV strings into one DataFrame.
    Does not add any extra columns or make assumptions about the data.
    
    Args:
        csv_chunks: List of CSV strings from each page
                    Example: ["NO., NAME, AGE,\n1, John, 30", "NO.,NAME,AGE\n2,Jane,25"]
    
    Returns:
    Cleaned Pandas DataFrame with all the extracted data
        Example:
           NO.    NAME  AGE
            1     John   30
            2     Jane   25
    """

    # Step 1: Check if we have any data:
    if not csv_chunks:
        print("No CSV data to combine")
        return pd.DataFrame()

    print("Combining CSV chunks...")

    # Step 2: Combining all CSV strings into one big string
    # The "\n." puts a newline between each CSV chunk
    # This creates one continous CSV string
    combine_csv_chunks = "\n".join(csv_chunks)
    combined_csv = "\n".join(csv_chunks)


    # Step 3: Parse the combined csv string into a Pandas DataFrame

    try:
        # StringIO treats the combined_csv string like a file so that pd.read_csv() can read it 
        # dtype=str tells pandas to keep everything as text (don't convert numbers)
        # This is important for phone numbers with leading zeros (e.g., 07123456789)
        df = pd.read_csv(
            StringIO(combined_csv), 
            dtype=str,
            on_bad_lines = 'skip',      # Skip problematic rows
            engine = 'python',          # More flexible parser
            skip_blank_lines = True)    # Skip empty lines
    except Exception as e:
        # If parsing fails, show the error and return empty DataFrame
        print(f"Error parsing CSV: {e}")
        print("This might happen if the CSV format is invalid.")
        print("Try checking if your images contain proper tabular data.")
        return pd.DataFrame()

    # STEP 4: Clean column names:
    # Remove any extra spaces from column names
    # This ensures consistency (e.g., "NAME" and "NAME " become "NAME")
    df.columns = [col.strip() for col in df.columns]

    # STEP 5: Clean data in every column
    # For each column:
    # 1. Fill empty values with empty string (instead of NaN)
    # 2. Convert everything to string 
    # 3. Remove extra spaces from beginning and end
    for col in df.columns:
        df[col] = df[col].fillna('').astype(str).str.strip()


    # STEP 6: Remove completely empty rows
    # Some rows might be completely empty (e.g., blank lines)
    # dropna(how='all') removes rows where all columns are empty
    # This cleans up any blank rows from the extraction
    df = df.dropna(how = 'all')


    # STEP 7: Show summary to user
    print(f"Combined {len(df)} rows from {len(csv_chunks)} pages")  # shows the number of rows in the DataFrame and the number of pages you started with

    # If we have data, show a preview
    if not df.empty:
        print(f"Columns detected: {', '.join(df.columns)}")

    return df


# FUNCTION 2: generate_metadata()

# Purpose: Generate basic metadata about the extracted data

# What this function does:
# 1. Counts total rows
# 2. Lists all columns
# 3. Returns this information as a dictionary

def generate_metadata(df: pd.DataFrame) -> dict:
    """
    Generate basic metadata about the extracted data.
    Helps understand what was extracted without looking at the data itself.
    
    Args:
        df: Cleaned DataFrame
        
    Returns:
        Dictionary with metadata:
        {
            'total_rows': 45,
            'total_columns: 5,
            'columns' : ['NO.', 'NAME', 'REGISTRATION NO.', 'CONTACT', 'ACTIVITY']
        }
    """

    # Step 1: Check if  DataFrame is empty
    if df.empty:
        return{}  # Return an empty dictionary

    # Step 2: Build Metadata Dictionary
    metadata = {
        'total_rows': len(df), # Number of rows in the data
        'total_columns': len(df.columns), # Number of columns
        'columns': list(df.columns), # List of column names 
    }

    return metadata


# FUNCTION 3: save_metadata()
# Purpose: Save metadata to a text file

# What this function does:
# 1. Takes metadata dictionary
# 2. Writes it to a text file

def save_metadata(metadata: dict, filename: str = "extraction_metadata.txt"):
    """
    Save metadata to a text file.
    This gives you a quick summary of what was extracted.
    
    Args: 
        metadata: Dictionary with metadata from generate_metadata()
        filename: Output filename (default: "extraction_metadata.txt)
    """

    # Step 1: Open file in write mode
    with open (filename, 'w') as f:
        # Write header
        f.write("EXTRACTION METADATA\n")

        # Write basic stats
        f.write(f"Total Rows Extracted: {metadata.get('total_rows', 0)}\n")
        f.write(f"Total Columns: {metadata.get('total_columns', 0)}\n")

        # Write column list
        f.write("COLUMNS\n")
        for i, col in enumerate(metadata.get('columns', []), 1):
            f.write(f"  {i}. {col}\n")

        # Write footer
        f.write("END OF METADATA\n")

        print(f"Metadata saved to {filename}")


    



    



            

    