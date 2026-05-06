
from extract import load_excel
from transform import transform_data
from load import save_json

def run_pipeline():
    df = load_excel("data/raw/sample.xlsx")
    data = transform_data(df)
    save_json(data, "data/processed/report.json")

if __name__ == "__main__":
    run_pipeline()
