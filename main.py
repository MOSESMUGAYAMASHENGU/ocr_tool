"""
MAIN PIPELINE - ENTRY POINT

This is the main file you run to process your images.
It orchestrates the entire OCR pipeline:

1. Finds images in your target folder
2. Sends them to Gemini for OCR
3. Combines the results
4. Saves to Excel and CSV
5. Generates Metadata

No assumptions are made about document type.
You get clean, structured data from any document.

"""
# IMPORT STATEMENTS
import os # For file paths and folders
import sys # For command line arguments
from typing import Optional, List
from dotenv import load_dotenv  # For loading the API key
from ocr_processor import process_folder # Our OCR functions
from data_combiner import combine_csv_chunks, generate_metadata, save_metadata
from excel_exporter import save_to_excel, save_to_CSV

# Load environment variables from .env file
load_dotenv()

# FUNCTION: run_pipeline()
# - Purpose: Run the entire OCR pipeline

# What this function does:
# 1. Shows a nice header
# 2. Processes all images in the folder
# 3. Combines the CSV chunks
# 4. Generates metadata
# 5. Exports to CSV and Excel
# 6. Shows a preview of the data
# 7. Prints completion message

def run_pipeline(image_folder_path: str = "sample_data/", custom_columns: Optional[list] = None):
    """
    Main pipeline: processes all images and generates Excel/CSV outputs.
    
    Args:
        image_folder_path: Path to folder containing images (default: "sample_data/")
        custom_columns: Optional list of column names to use for extraction

    Example usage"
        # Let Gemini detect columns
        run_pipeline("sample_data/")

        # Specify your own columns
        run_pipeline("sample_data/", ["NAME", "AGE", "ADDRESS"])

    """

    # STEP 1: PRINT HEADER:
    print("=" * 60)
    print("UNIVERSAL OCR TOOL")
    print("=" *60)
    print ("\nThis tool extracts texts from images and returns structured data")
    print("\n No assumptions are made about document type.")
    print("\n   You get clean CSV and Excel files ready for analysis.")

    if custom_columns:
        print(f"Using columns: {', '.join(custom_columns)}")
    else:
        print("No columns specified, Gemini will automatically detect them")


    # STEP 2: PROCESS IMAGES WITH OCR
    print(f"\n Processing images from: {image_folder_path}")
    csv_chunks = process_folder(image_folder_path, custom_columns)

    # Check if we got any data
    if not csv_chunks:
        print("No data extracted. Exiting.")
        print(" Possible reasons:")
        print("   - No images found in the folder")
        print("   - All images failed to process")
        print("   - API key is missing or invalid")
        return

    # STEP 3: COMBINE THE CSV CHUNKS:
    df = combine_csv_chunks(csv_chunks)

    # Check if we have valid data
    if df.empty:
        print(" No valid data. Exiting.")
        print("   Possible reasons:")
        print("   - CSV format was invalid")
        print("   - No rows were extracted")
        print("   - Data was corrupted")
        return

    # STEP 4: GENERATE METADATA:
    metadata = generate_metadata (df)
    save_metadata(metadata)

    # STEP 5: EXPORT TO CSV:
    save_to_CSV(df, "extracted_data.csv")

    # STEP 6: EXPORT TO EXCEL:
    save_to_excel(df, "extracted_data.xlsx")

    # STEP 7: PRINT DATA PREVIEW
    print("\n Data Preview (First 5 Rows): ")
    print("=" * 60)
    print(df.head(5).to_string())

    # STEP 8: PRINT COMPLETION MESSAGE:
    print("\n" + "=" * 60)
    print("EXTRACTION COMPLETED")
    print("\n" + "=" * 60)
    print(f"\n Summary: ")
    print(f"        -  Total Rows: {metadata.get('total_rows', 0)}")
    print(f"        -  Total Columns: {metadata.get('total_columns', 0)}")
    print(f"        -  Columns: {', '.join(metadata.get('columns', []))}")
    print("\n   Output Files:")
    print("     extracted_data.csv - Universal format, open in any tool")
    print("     extracted_data.xlsx - Formatted Excel file")
    print("     extraction_metadata.txt - Summary of extraction")
    print("     processing_log.txt - Detailed process log")
    print("\n Next steps:")
    print("     1. Open extracted_data.xlsx in Excel")
    print("     2. Review the extracted data")
    print("     3. Add/edit columns as needed")
    print("     4. Use the data for your reports, analysis, or database")


# ENTRY POINT: This runs when you execute main.py

if __name__ == "__main__":
    # Step 1: Create sample_data folder if it doesn't exist

    if not os.path.exists("sample_data"):
        os.makedirs("sample_data")
        print("Created 'sample_data' folder")
        print("\n INSTRUCTIONS: ")
        print("     1. Place your images in the 'sample_data' folder")
        print("     2. Name them page1.jpg, page2.jpg, etc...")
        print("     3. Run: python main.py")
        print("\n Supported formats: .jpg, .jpeg, .png")
        sys.exit(0)
    # Step 2: Parse command line arguments
    # Usage: python main.py --columns "NO., NAME, REGISTRATION NO, CONTACT, ACTIVITY"
    custom_cols = None
    if len(sys.argv) > 2 and sys.argv[1] == "--columns":
        # Get columns from command line
        # Split by comma and remove extra spaces
        custom_cols = [col.strip() for col in sys.argv[2].split(",")]
        print(f"Using custom columns from command line")

    # STEP 3: Run the pipeline
    run_pipeline("sample_data/", custom_cols)