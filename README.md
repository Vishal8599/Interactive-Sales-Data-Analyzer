# Sales Data Analyzer

An interactive Streamlit dashboard to clean, analyze and visualize sales data.

## Features
- Accepts CSV and Excel (.xlsx/.xls) uploads
- Cleans duplicates and missing values (numeric -> mean, text -> 'Unknown')
- Interactive sidebar filters (Category, Date range)
- KPIs and Plotly charts (Sales over time, Sales by category)

## Run locally
1. Create a virtual environment (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux / macOS
   venv\Scripts\activate   # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Sample data
A sample CSV and Excel file are included in the `data/` folder.