"""
RUN WITH CUSTOM COLUMNS

This file is a convenient way to specify your own columns.
Edit the columns list for your document type, then run this file.


Example use cases:
- Community groups: ["NO.", "NAME", "REGISTRATION NO.", "CONTACT", "ACTIVITY"]
- School forms: ["STUDENT NAME", "CLASS", "PARENT CONTACT"]
- Hospital forms: ["PATIENT NAME", "DATE", "DIAGNOSIS"]
- Invoices: ["INVOICE NO.", "DATE", "ITEM", "AMOUNT"]
- Surveys: ["RESPONDENT", "AGE", "GENDER", "RESPONSE"]

"""

from main import run_pipeline

# STEP 1: DEFINE YOUR COLUMNS HERE
# Edit this list to match your document's columns

# Example 1: Community group registration form
my_columns = [
    "NO.",
    "NAME",
    "REGISTRATION NO."
    "CONTACT",
    "ACTIVITY"
]

# Example 2: School admission form (uncomment to use)
# my_columns = [
#     "STUDENT NAME",
#     "CLASS",
#     "PARENT CONTACT",
#     "DATE OF BIRTH",
#     "ADDRESS"
# ]

# Example 3: Hospital patient form (uncomment to use)
# my_columns = [
#     "PATIENT NAME",
#     "DATE",
#     "DIAGNOSIS",
#     "DOCTOR",
#     "WARD"
# ]

# Example 4: Let Gemini detect columns (uncomment to use)
my_columns = None


# STEP 2: RUN THE PIPELINE WITH YOUR COLUMNS:
print("Running OCR with custom columns...")
print(f" Columns: {', '.join(my_columns) if my_columns else 'Autodetect'}")

run_pipeline("sample_data/", my_columns)

print("\n Done! Check the output files in your folder.")
