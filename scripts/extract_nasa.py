import json
from pathlib import Path
from datetime import datetime
import requests



DATA_DIR = Path(__file__).resolve().parent.parent / "data"/"raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

def extract_nasa_data():
    url="https://api.nasa.gov/planetary/apod"
    demo_key="8agdAO6jTtSDJ8tpD9N6KxgrD8rjKgKKjlqlVWpL"
    params={
        # Add necessary parameters for NASA API
        "api_key": demo_key,
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    filename = DATA_DIR / f"nasa_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filename.write_text(json.dumps(data, indent=2))
    print(f" Extracted NASA data and saved to {filename}")
    return data
if __name__ == "__main__":
    extract_nasa_data()