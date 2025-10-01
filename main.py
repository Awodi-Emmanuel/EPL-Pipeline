from extract import extract_data
from transform import transform_data
from load import load_data

def run_pipeline():
    """
    Run the full ETL pipeline:
    1. Extract data from API
    2. Transform data
    3. Load data into SQLite
    """
    print("📥 Extracting data...")
    raw_data = extract_data()

    print("Transforming data...")
    transformed = transform_data(raw_data, user_id=1)

    print("Loading data into SQLite database...")
    load_data(transformed)

    print("ETL Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()
