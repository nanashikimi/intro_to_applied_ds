import kagglehub
from pathlib import Path
import shutil

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

download_path = kagglehub.dataset_download("rassiem/monthly-car-sales")
csv_files = list(Path(download_path).glob("*.csv"))
if not csv_files:
    raise FileNotFoundError("CSV file not found in downloaded dataset")
target_path = DATA_DIR / "raw.csv"
shutil.copy(csv_files[0], target_path)
print(f"Dataset saved to: {target_path}")