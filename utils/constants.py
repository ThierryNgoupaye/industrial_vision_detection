from pathlib import Path


# This module lives in <project_root>/utils/.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data/raw/mvtec_anomaly_detection"
