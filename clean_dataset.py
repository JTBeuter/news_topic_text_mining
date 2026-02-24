import pandas as pd
import re

def clean_text(text):
    if not isinstance(text, str):
        return ""
    
    # Remove large blocks of non-standard characters (e.g., encoded binary data)
    # This regex looks for long sequences (more than 20 chars) of mostly non-alphanumeric characters
    # It targets mixed dense blocks of symbols, numbers, and capital letters often found in uuencoded/base64 sections
    text = re.sub(r'[^\s\w\.]{20,}', ' ', text)
    
    # Remove lines that look like uuencoded data (starting with 'M' and having uniform length usually)
    text = re.sub(r'(?m)^M.{50,}$', ' ', text)
    
    # Remove "Begin " and "End " blocks typical of encoded files
    text = re.sub(r'begin \d{3} .+\n[\s\S]*?\nend', ' ', text)
    
    # Basic cleanup of extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def main():
    print("Loading dataset...")
    df = pd.read_csv('data/20_newsgroups.csv')
    
    print(f"Original size: {len(df)} rows")
    
    print("Cleaning text...")
    # Apply cleaning
    df['text'] = df['text'].fillna('').apply(clean_text)
    
    # Remove empty rows after cleaning
    df = df[df['text'].str.strip().astype(bool)]
    
    print(f"Cleaned size: {len(df)} rows")
    
    output_path = 'data/20_newsgroups_cleaned.csv'
    print(f"Saving to {output_path}...")
    df.to_csv(output_path, index=False)
    print("Done!")

if __name__ == "__main__":
    main()
