import pandas as pd
from sklearn.datasets import fetch_20newsgroups
import os

def fetch_and_save_data():
    """
    Fetches the 20 newsgroups dataset and saves it to a CSV file.
    """
    print("Fetching 20 newsgroups dataset...")
    # Fetch the dataset
    newsgroups = fetch_20newsgroups(subset='all', remove=('headers', 'footers', 'quotes'))
    
    print("Creating DataFrame...")
    # Create a DataFrame
    df = pd.DataFrame({
        'text': newsgroups.data,
        'target': newsgroups.target,
        'target_name': [newsgroups.target_names[t] for t in newsgroups.target]
    })
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    output_path = 'data/20_newsgroups.csv'
    print(f"Saving to {output_path}...")
    # Save to CSV
    df.to_csv(output_path, index=False)
    print("Done!")

if __name__ == "__main__":
    fetch_and_save_data()
