# Project: News Topic Text Mining

## Overview
This project is designed to fetch and process the "20 Newsgroups" dataset, a standard dataset for text classification and clustering in machine learning. It currently consists of a script to retrieve the data via `scikit-learn` and export it to a CSV format for further analysis.

## Technology Stack
- **Language:** Python 3.12+
- **Key Libraries:**
  - `scikit-learn`: Used for fetching the dataset (`fetch_20newsgroups`).
  - `pandas`: Used for data manipulation and CSV export.

## Setup and Installation

1.  **Environment:** The project uses a virtual environment located in `.venv`.
    *   To activate (Linux/macOS): `source .venv/bin/activate`
    *   To activate (Windows): `.venv\Scripts\activate`

2.  **Dependencies:**
    Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Fetching Data
The main script `fetch_dataset.py` downloads the 20 Newsgroups dataset (removing headers, footers, and quotes to ensure clean text) and saves it locally.

To run the script:
```bash
python fetch_dataset.py
```

### Output
- The processed data is saved to `data/20_newsgroups.csv`.
- **Columns:**
  - `text`: The content of the newsgroup post.
  - `target`: The numerical label of the category.
  - `target_name`: The string name of the category (e.g., `rec.autos`, `sci.space`).

## Project Structure
- `fetch_dataset.py`: Main entry point script for data retrieval.
- `requirements.txt`: Python package dependencies.
- `data/`: Directory where the output CSV is stored.
- `.venv/`: Python virtual environment.
