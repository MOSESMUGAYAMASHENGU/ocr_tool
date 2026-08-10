"""
OCR PROCESSOR MODULE
Handles everything related to reading images and sending them to Google Gemini
and returns extracted text in CSV format.

How it works:
1. Takes an image path as input
2. Uploads it to Google's Gemini API
3. Gemini reads the text from the image
4. Returns the text in a structured CSV format
5. Can process multiple images in a folder
"""

# Get the necessary imports
import os           # For file paths, folders and environment variables
import glob         # For finding files that match a pattern (e.g., all .jpg files)
import time         # For adding delays between API calls (to avoid rate limits)
from datetime import datetime   # For timestamps in our log file
from typing import Optional, List       # For type hints
from google import genai        # Google's official Gemini API library
from google.genai import types  # For specifying API configuration options
from dotenv import load_dotenv  # For loading our API key from .env file

# Load environment variables from .env file
# This reads your API key and makes it available in the code
load_dotenv()   # looks for a .env file in the project folder and loads it

# FUNCTION 1: process_document_page()
# Purpose: Send ONE image to Gemini and get back structured CSV text

# What this function does step by step:
# 1. Gets your API key from .env file
# 2. Creates a Gemini client (connection to Google's AI)
# 3. Uploads your image to Google's servers
# 4. Tells Gemini what to do (system instruction)
# 5. Sends the request and waits for response
# 6. Returns the extracted text as CSV

def process_document_page (image_path: str, custom_columns: Optional[List[str]] = None) -> str:
    """
    Uploads an image to Gemini and extracts a clean CSV block.
    
    Args:
        image_path: Path to the image file (e.g., "sample_data/page1.jpg)
        custom_columns: Optional list of column names (e.g., ["NAME", "AGE", "ADDRESS"])
                        If None, Gemini will detect columns automatically 
        
        
        
    Returns:
        A string containing CSV-formatted text extracted from the image.
        Example: "NO.,NAME,REGISTRATION NO.,CONTACT,ACTIVITY\n1,John Doe,LE001,0712345678,Welfare"

    Raises:
        ValueError: If API key is missing or no text was extracted
    """

    # Step 1: Get the API key from environment variables
    # The API key is stored in .env file for security
    # os.getenv() reads it from the environment
    api_key = os.getenv("GEMINI_API_KEY")

    # if no API key found, stop and show an error message
    if not api_key:
        raise ValueError ("GEMINI_API_KEY not found in environment variables.\n"
                      " Please add it to .env file like this: GEMINI_API_KEY = your_key_here."
                      )

    # Step 2: Create a Gemini client using our API key, store it in a variable called client
    # This creates a connection to Google's AI servers
    # We pass our API key to authenticate ourselves
    client = genai.Client (api_key=api_key)

    # Step 3: Upload the image to Google's servers
    # The Files API handles large files and returns a reference we can use 
    # This is like sending an image to Gemini's "inbox"
    print(f"Uploading: {image_path}")
    uploaded_file = client.files.upload(file=image_path)


    # STEP 4: Build the instructions for Gemini
    # ============================================
    # There are TWO parts to the instruction:
    # A) System Instruction - Tells Gemini HOW to behave (its "job description")
    # B) User Prompt - Tells Gemini WHAT to do with THIS image
    
    # A) SYSTEM INSTRUCTION - This is like giving Gemini a job description
    # It tells Gemini:
    # - You are an expert data entry operator (role)
    # - Extract all rows from this document (task)
    # - Output as CSV (format)
    # - Do not add extra text 

    if custom_columns:
        # if user specified columns, use them
        columns_str = ", ".join(custom_columns)
        system_instruction = (
            f"You are an expert data entry operator. Perform OCR on the document image. "
            f"Extract all rows from this document. "
            f"Output the data strictly as a raw CSV block with these columns: {columns_str}. "
            f"Do not include any introductory text, Markdown backticks, or explanations. "
            f"Keep all data as text strings. "
        )
        prompt = f"Extract all rows from this document into a raw CSV payload with columns: {columns_str}."
    else:
        # Let Gemini figure out the columns
        system_instruction = (
            "You are an expert data entry operator. Perform OCR on the document image. "
            "Extract all rows from this document. "
            "Output the data strictly as a raw CSV block. "
            "Do not include any introductory text, Markdown backticks, or explanations. "
            "Keep all data as text strings. "
        )
        prompt = "Extract all rows from this document into a raw CSV payload. "

    # Step 5: Tell the user we are sending to Gemini
    print("Sending to Gemini for OCR extraction...")

    # Step 6: Make the actual API call to Gemini
    """
    We pass:
    - model: which Gemini model to use (flash is fast and effective for OCR)
    - contents: the image we uploaded + our prompt
    - config: additional settings like temperature
    """
    response = client.models.generate_content (
    model = 'gemini-3.6-flash', # Fast model, good for OCR tasks
    contents = [uploaded_file, prompt],
    config = types.GenerateContentConfig(
        system_instruction = system_instruction,
        temperature=0.1  #Low temperature = more consistent, factual output 
    )
)

    # Step 7: Return the extracted text
    print("OCR extraction complete.")

    # Check if we actually got text back
    if response.text:
        return response.text
    else:
        # If no text, raise an error so the user knows something went wrong
        raise ValueError(
        "No text was extracted from the image. \n"
        "Possible reasons:\n"
        "  - The image is blurry or unreadable\n"
            "  - The image contains no text\n"
            "  - There was an API error"

    )


# FUNCTION 2: find_images()
# Purpose: Find all image files in a folder

# What this function does:
# 1. Looks for files with .jpg, .jpeg, .png extensions
# 2. Returns a sorted list of all image file paths

def find_images (folder_path: str) -> list:
    """
    Find all image files in a folder.
    
    Args: 
        folder_path: Path to folder containing images (e.g., "sample_data/")
        
    Returns:
        List of image file paths alphabetically sorted (e.g., ["sample_data/page1.jpg", "sample_data/page2.jpg"])
    """

    # Step 1: Define which file extensions count as images
    image_extensions = ["*.jpg", "*jpeg", "*.png"] # The * is a wildcard meaning "any filename"

    # Step 2: Create an empty list to store found images 
    image_files = []

    # Step 3: Loop through each extension and find matching files 
    for ext in image_extensions:
        # glob.glob() finds all files matching the pattern
        # os.path.join() safely joins folder path and pattern (handles slahes correctly)
        found_files = glob.glob(os.path.join(folder_path, ext))
        image_files.extend(found_files) # Add found files to our list

    # Step 4: Sort the list alphabetically for consistent ordering
    # This ensures page1.jpg comes before page10.jpg, etc.
    return sorted (image_files)


# FUNCTION 3: process_folder()
# Purpose: Process ALL images in a folder and return all extracted CSV chunks

# What this function does:
# 1. Finds all images in the folder
# 2. Processes each image one by one
# 3. Collects all CSV results
# 4. Logs everything to a file
# 5. Returns all CSV chunks as a list

def process_folder(folder_path: str, custom_columns: Optional[List[str]] = None, log_file: str = "processing_log.txt") -> List[str]:
    """
    Process all images in a folder and return csv chunks.
    
    Args:
    folder_path: Path to folder containing images (e.g., "sample_data/")
    custom_columns: Optional list of column names to use for extraction
    log_file: Path to log file (default: "processing_log.txt")
    
    Returns:
    List of CSV strings from each page (one string per image)
    Example: ["CSV from page1", "CSV from page2", "CSV from page3 ]
    """

    # Step 1: Start the log file
    # 'w' mode = write (overwrites any existing log)
    # We write the start time and folder name
    with open (log_file, 'w') as log:
        log.write (f"Processing started: {datetime.now()}\n")
        log.write(f"Folder: {folder_path}\n")
        if custom_columns is not None:
            log.write(f"Columns: {', '.join(custom_columns)}\n")


    # Step 2: Find all images in the folder (calls function 2 above: find_images())
    image_files = find_images(folder_path)

    # Step 3: Check if we found any images
    if not image_files:
        # No images found, log the error and return an empty list
        with open (log_file, 'a') as log: # 'a' mode appends to existing file
            log.write("ERROR: no images found\n") # (basically open the log file and add the following message)
        print(f"No images found in folder:  {folder_path}")

    # Step 4: Tell the user what we found, then log the found images
    print(f"Found {len(image_files)} image(s): ")
    for img in image_files:
        print(f"    - {img}")

    # log the found images 
    with open (log_file, 'a') as log:
        log.write (f"Found {len(image_files)} image(s)\n")

    # Step 5: Process each image one by one in a loop
    csv_chunks = []  # A list to store CSV text from each page
    success_count = 0 # Counter for successful pages

    # Loop through each image with index (starting at 1 for user-friendly display)
    for i, img_path in enumerate(image_files, 1):
        print (f"\n Processing Page {i} ")

        try:
            # Try to process this image using function one (process_document_page())
            csv_text = process_document_page(img_path, custom_columns)
            csv_chunks.append(csv_text) # Store the result
            success_count = +1

            # Log Success
            with open (log_file, 'a') as log:
                log.write(f"Page {i} ({img_path}): Success\n")

        except Exception as e:
            # If something went wrong, catch the error and continue
            error_msg = f" Page {i} ({img_path}): Error: {str(e)}"
            print(error_msg)

            # Log the error
            with open (log_file, 'a') as log:
                log.write (f"{error_msg}\n")

            # Continue with the next page (don't stop the whole process)
            # This is useful if one image is corrupt - we still process the rest
            continue


    # STEP 6: Add delay between API calls
    # To prevent hitting Google's rate limits
    # Sending too many requests too fast will lead to Gemini blocking the user
    # 2 seconds is a safe delay between requests
        if i < len(image_files):
            time.sleep (2)


    # STEP 7: Write summary to log
    with open (log_file, 'a') as log:
        log.write (f"\nSummary: {success_count}/{len(image_files)} pages processed successfully\n")
        log.write(f"Processing ended: {datetime.now()}\n")

    # STEP 8: Show summary to user
    print(f"\n Summary: {success_count}/{len(image_files)} pages processed successfully")

    # STEP 9: Return all extracted CSV chunks
    return csv_chunks






