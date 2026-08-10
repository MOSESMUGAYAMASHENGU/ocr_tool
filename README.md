# Universal OCR Tool

## What This Tool Does
Extracts text from images and returns structured data in CSV and Excel formats.

## Features
- Works with ANY document type
- Auto-detects columns OR you can specify them
- Clean CSV and Excel output
- No assumptions about your data
- You add columns you need after extraction
- Supports JPG, JPEG, PNG formats
- Multiple image processing
- Detailed logging

## Quick Start

### 1. Install Requirements

```bash
pip install -r requirements.txt

2. Add Your API Key

Create a .env file in the project folder and add:

GEMINI_API_KEY=your_actual_api_key_here

How to get your API key:

    Go to: https://aistudio.google.com/

    Sign in with your Google account

    Click "Get API Key"

    Create a new API key

    Copy the key and paste it in .env

3. Add Your Images

Place your images in the sample_data/ folder:

sample_data/
├── page1.jpg
├── page2.jpg
└── page3.jpg

Supported formats: .jpg, .jpeg, .png
4. Run the Tool

Option A: Let Gemini detect columns automatically

python main.py

Option B: Specify your own columns

python run_with_columns.py

Option C: Specify columns via command line

python main.py --columns "NO.,NAME,REGISTRATION NO.,CONTACT,ACTIVITY"

5. Get Your Results

You'll get these output files:

    extracted_data.xlsx - Formatted Excel file

    extracted_data.csv - Universal CSV format

    extraction_metadata.txt - Summary of extraction

    processing_log.txt - Detailed process log

Project Structure

ocr_tool/
│
├── sample_data/              # Put your images here
│   └── page1.jpg
│
├── requirements.txt          # Python packages needed
├── .env                      # Your API key (don't share this!)
│
├── ocr_processor.py          # OCR engine (sends images to Gemini)
├── data_combiner.py          # Combines and cleans CSV data
├── excel_exporter.py         # Exports to Excel and CSV
├── main.py                   # Main entry point (RUN THIS)
├── run_with_columns.py       # Optional - specify columns easily
└── README.md                 # This file

How It Works

The tool follows this workflow:

Images in sample_data/
         ↓
    OCR Processor
  (Sends to Gemini)
         ↓
   CSV Extracted
  (One per image)
         ↓
   Data Combiner
  (Combine & Clean)
         ↓
   Export Files
  (Excel & CSV)

Specifying Your Own Columns

Edit run_with_columns.py and add your columns:
Example 1: Community Groups

my_columns = [
    "NO.",
    "NAME",
    "REGISTRATION NO.",
    "CONTACT",
    "ACTIVITY"
]

Example 2: School Admission

my_columns = [
    "STUDENT NAME",
    "CLASS",
    "PARENT CONTACT",
    "DATE OF BIRTH"
]

Example 3: Hospital Patients

my_columns = [
    "PATIENT NAME",
    "DATE",
    "DIAGNOSIS",
    "DOCTOR"
]

Example 4: Invoices

my_columns = [
    "INVOICE NO.",
    "DATE",
    "ITEM",
    "AMOUNT"
]

Example 5: Let Gemini Detect

my_columns = None  # Gemini figures it out

Output Files Explanation
File	Description	How to Use
extracted_data.xlsx	Formatted Excel file with auto-sized columns	Open in Excel, Google Sheets, or LibreOffice
extracted_data.csv	Universal CSV format (plain text)	Open in any spreadsheet tool or text editor
extraction_metadata.txt	Quick summary of what was extracted	Check what columns and rows were found
processing_log.txt	Detailed log of the entire process	Debug issues or track processing steps
Troubleshooting
Problem: "No images found"

Solution: Check your images are in the sample_data/ folder with correct extensions (.jpg, .jpeg, .png)
Problem: "GEMINI_API_KEY not found"

Solution:

    Check .env file exists in your project folder

    Check the file contains: GEMINI_API_KEY=your_actual_key

    Don't put quotes around the key value

Problem: "No text was extracted"

Solution:

    Check your images are clear and readable

    Make sure text is visible (not blurry)

    Try better lighting or higher resolution photos

Problem: "Module not found" errors

Solution:
pip install -r requirements.txt

Or install individually:
pip install google-genai pandas openpyxl python-dotenv

Problem: CSV parsing error

Solution:

    Check your images contain proper tabular data (rows and columns)

    Ensure documents are complete (not cut off)

    Try specifying columns explicitly instead of auto-detect

Problem: Rate limit errors

Solution:
The tool already has 2-second delays between API calls. If you have many images, you might need to:

    Wait a few minutes and try again

    Process images in smaller batches (10 at a time)

    Upgrade your Gemini API plan

System Requirements

    Python 3.8 or higher

    Internet connection (for Gemini API calls)

    Gemini API key (free tier available)

    4GB RAM minimum (8GB recommended for large batches)

License

This project is open source. Feel free to use, modify, and distribute.
Contributing

Found a bug or have a suggestion?

    Fork the repository

    Make your changes

    Submit a pull request

Support

For issues and questions:

    Check the troubleshooting section above

    Review the processing_log.txt file

    Ensure your images meet the quality requirements

Technical Details
API Used

    Google Gemini 2.5 Flash (fast, accurate OCR)

    Temperature: 0.1 (consistent, factual output)

Supported Image Formats

    JPEG (.jpg, .jpeg)

    PNG (.png)

File Formats

    Input: Images (JPG, JPEG, PNG)

    Output: Excel (.xlsx), CSV (.csv), Text (.txt)

Console Output
============================================================
UNIVERSAL OCR TOOL
============================================================

Processing images from: sample_data/
Found 3 image(s):
   - sample_data/page1.jpg
   - sample_data/page2.jpg
   - sample_data/page3.jpg

Processing Page 1
Uploading: sample_data/page1.jpg
Sending to Gemini for OCR extraction...
OCR extraction complete.

Summary: 3/3 pages processed successfully
Combining CSV chunks...
Combined 45 rows from 3 pages

Saving Excel file: extracted_data.xlsx...
Excel file saved: extracted_data.xlsx
CSV file saved: extracted_data.csv

============================================================
EXTRACTION COMPLETE!
============================================================

Summary:
   - Total Rows: 45
   - Total Columns: 5
   - Columns: NO., NAME, REGISTRATION NO., CONTACT, ACTIVITY

Output Files:
   extracted_data.csv
   extracted_data.xlsx
   extraction_metadata.txt
   processing_log.txt

Sample CSV Output

NO.,NAME,REGISTRATION NO.,CONTACT,ACTIVITY
1,John Doe,LE001,0712345678,Welfare
2,Jane Doe,LE002,0723456789,Farming
3,Peter Smith,LE003,0734567890,Table Banking
4,Mary Johnson,LE004,0745678901,Education

Quick Commands Reference
Command	Description
python main.py	Run with auto-detected columns
python run_with_columns.py	Run with custom columns (edit file first)
python main.py --columns "NAME,AGE"	Run with command line columns
pip install -r requirements.txt	Install all requirements

Ready to use?

    Put your images in sample_data/

    Run python main.py

    Get your data!


---