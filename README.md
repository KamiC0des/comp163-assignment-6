# comp163-assignment-6

# DESCRIPTION
This program reads inconsistent or messy contact information and cleans it using Python string methods. Each contact includes a name, phone number, email, and address separated by the "|" symbol.

# HOW IT WORKS
1. The user enters multiple contact records, each formatted as:
   
      name|phone|email|address
   
    The input continues until the user types "DONE".

2. The program parses each record using .split('|') and applies
    string-cleaning methods:
       - .strip() removes extra spaces
       - .title() fixes capitalization for names and addresses
       - .lower() ensures all emails are lowercase
       - .upper() standardizes 2-letter state abbreviations
       - .replace() and .isdigit() clean phone numbers
       - .split() and .join() rebuild properly formatted addresses
   
3. The program prints each cleaned contact with aligned labels. After processing all records, it displays a directory summary and a formatted list ready for printing.

# AI ASSISTANCE
I used ChatGpt to break the assignment's requirements (without solving it). My code also kept resulting in EOF and index erros so I used ChatGpt to find the problem within my code.
