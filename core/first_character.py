import fitz  # PyMuPDF
import re

def extract_acrostic_sequence(pdf_path, output_file=None):
    doc = fitz.open(pdf_path)
    sequence = []
    page_map = []  # Track which page each character came from
    source_words = []  # Track the original words that each letter came from
    
    print(f"--- Processing: {pdf_path} ---")
    
    for page_num, page in enumerate(doc, start=1):
        # Extract text layer created by OCRmyPDF
        text = page.get_text("text")
        
        # Split by whitespace to get individual words
        words = text.split()
        
        for word in words:
            # Clean the word: remove anything that isn't a letter or number
            # This prevents dots, commas, or 'ghost' OCR artifacts from being counted
            clean_word = re.sub(r'[^a-zA-Z0-9]', '', word)
            
            if clean_word:
                # Grab the first character and track its page and source word
                sequence.append(clean_word[0])
                page_map.append(page_num)
                source_words.append(clean_word)  # Store the cleaned word
                
    full_string = "".join(sequence)
    
    print(f"Total Words Processed: {len(sequence)}")
    print(f"Resulting String:\n\n{full_string}\n")
    
    # Optional: Break it into chunks of 10 for easier reading/scanning
    formatted = " ".join([full_string[i:i+10] for i in range(0, len(full_string), 10)])
    print("Formatted (chunks of 10):")
    print(formatted)
    
    # Save to file if output_file is specified
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"--- Processing: {pdf_path} ---\n")
            f.write(f"Total Words Processed: {len(sequence)}\n\n")
            f.write(f"Resulting String:\n{full_string}\n\n")
            f.write(f"Formatted (chunks of 10):\n{formatted}\n")
        print(f"\nOutput saved to: {output_file}")
    
    # Save the page map and source words for word finding
    import json
    import os
    
    # Get the script's directory to build relative paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, '..', 'data')
    
    with open(os.path.join(data_dir, 'page_map.json'), 'w', encoding='utf-8') as f:
        json.dump(page_map, f)
    print(f"Page mapping saved to: data/page_map.json")
    
    with open(os.path.join(data_dir, 'source_words.json'), 'w', encoding='utf-8') as f:
        json.dump(source_words, f)
    print(f"Source words saved to: data/source_words.json")

# Replace with your actual filename
if __name__ == "__main__":
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    pdf_path = os.path.join(script_dir, '..', 'data', 'HOL_OCR.pdf')
    output_file = os.path.join(script_dir, '..', 'output', 'acrostic_output.txt')
    extract_acrostic_sequence(pdf_path, output_file)