import os

import re

def clean_text(text):
    """
    clean the input text by removing extra space and special char

    """
    text = re.sub(r"\s+"," ",text)
    text = text.strip()
    return text

def get_pdf_files(data_path = "data"):
    """
    Return all pdf files fromate data folder
    """
    pdf_files = []
    
    for file in os.listdir(data_path):
        if file.endswith(".pdf"):
            pdf_files.append(file)
    return pdf_files

def print_separator():
    """
    print a seperate line
    
    """
    print("="*70)
    
def print_heading(title):
    """
    print a formatted heading
    
    """
    print("\n" + "="*70)
    print(title)
    print("="*70)
    
    