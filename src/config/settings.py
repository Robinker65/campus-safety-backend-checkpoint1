"""
Configuration settings for the campus safety backend system.
"""
import os
from pathlib import Path
from typing import Dict, List, Tuple
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent.parent

# Data paths
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed"
FEATURES_DATA_PATH = PROJECT_ROOT / "data" / "features"

# Output paths
MODEL_OUTPUT_PATH = PROJECT_ROOT / "outputs" / "models"
PREDICTIONS_OUTPUT_PATH = PROJECT_ROOT / "outputs" / "predictions"
VISUALIZATIONS_OUTPUT_PATH = PROJECT_ROOT / "outputs" / "visualizations"

# Log paths
LOG_PATH = PROJECT_ROOT / "logs"

# Ensure directories exist
for path in [PROCESSED_DATA_PATH, FEATURES_DATA_PATH, MODEL_OUTPUT_PATH, 
             PREDICTIONS_OUTPUT_PATH, VISUALIZATIONS_OUTPUT_PATH, LOG_PATH]:
    path.mkdir(parents=True, exist_ok=True)

# Database configuration
DATABASE_CONFIG = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "port": os.getenv("POSTGRES_PORT", "5432"),
    "database": os.getenv("POSTGRES_DB", "campus_safety"),
    "user": os.getenv("POSTGRES_USER", "user"),
    "password": os.getenv("POSTGRES_PASSWORD", "password"),
}

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql://{DATABASE_CONFIG['user']}:{DATABASE_CONFIG['password']}@"
    f"{DATABASE_CONFIG['host']}:{DATABASE_CONFIG['port']}/{DATABASE_CONFIG['database']}"
)

# Campus coordinates (lat, lon) and names
CAMPUSES: Dict[str, Dict[str, float]] = {
    "GSU": {
        "name": "Georgia State University",
        "latitude": 33.75357,
        "longitude": -84.3859,
        "city": "Atlanta",
    },
    "GT": {
        "name": "Georgia Institute of Technology",
        "latitude": 33.77233,
        "longitude": -84.39456,
        "city": "Atlanta",
    },
    "CAU": {
        "name": "Clark Atlanta University",
        "latitude": 33.74898,
        "longitude": -84.41239,
        "city": "Atlanta",
    },
    "SPELMAN": {
        "name": "Spelman College",
        "latitude": 33.74507,
        "longitude": -84.41134,
        "city": "Atlanta",
    },
    "MOREHOUSE": {
        "name": "Morehouse College",
        "latitude": 33.7462,
        "longitude": -84.41512,
        "city": "Atlanta",
    },
    "SCAD": {
        "name": "Savannah College of Art and Design",
        "latitude": 32.07298,
        "longitude": -81.09386,
        "city": "Savannah",
    },
}

# Atlanta campuses (excluding SCAD which is in Savannah)
ATLANTA_CAMPUSES = ["GSU", "GT", "CAU", "SPELMAN", "MOREHOUSE"]

# Spatial analysis configuration
CAMPUS_RADIUS_MILES = 1.0
CAMPUS_RADIUS_METERS = CAMPUS_RADIUS_MILES * 1609.34  # Convert miles to meters

# Crime type mapping
CRIME_TYPE_MAPPING = {
    # Primary target: Burglary
    "burglary": ["BURGLARY", "Burglary/Breaking & Entering"],
    
    # Larceny types (from 2009-2020 data)
    "larceny": [
        "LARCENY-FROM VEHICLE",
        "LARCENY-NON VEHICLE",
        "LARCENY",
        "All Other Larceny",
    ],
}

# Data file configuration
DATA_FILES = {
    "apd_2009_2020": RAW_DATA_PATH / "APD" / "2009-2020-3-categories.csv",
    "apd_2021_2025_burglary": RAW_DATA_PATH / "APD" / "2021-2025-Burglary.csv",
    "apd_2021_2025_larceny": RAW_DATA_PATH / "APD" / "2021-2025-All-Other_larceny.csv",
}

# Date range configuration
TRAINING_START_DATE = "2009-01-01"
TRAINING_END_DATE = "2024-12-31"
TEST_START_DATE = "2025-01-01"

# Model configuration
MODEL_CONFIG = {
    "test_size": 0.2,
    "validation_size": 0.2,
    "random_state": 42,
    "forecast_weeks": 4,  # Number of weeks to forecast ahead
}

# Success metrics thresholds
SUCCESS_METRICS = {
    "hotspot_coverage": 0.70,  # ≥70% of incidents in predicted hotspots
    "high_risk_accuracy": 0.70,  # ≥70% accuracy for high-risk week prediction
    "mape_threshold": 0.15,  # <15% MAPE for weekly forecasts
}

# API configuration
API_CONFIG = {
    "host": os.getenv("API_HOST", "0.0.0.0"),
    "port": int(os.getenv("API_PORT", "8000")),
    "reload": os.getenv("API_RELOAD", "True").lower() == "true",
}

# Logging configuration
LOG_CONFIG = {
    "level": os.getenv("LOG_LEVEL", "INFO"),
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "date_format": "%Y-%m-%d %H:%M:%S",
}

# W&B configuration
WANDB_CONFIG = {
    "project": os.getenv("WANDB_PROJECT", "campus-safety-backend"),
    "entity": os.getenv("WANDB_ENTITY", None),
    "api_key": os.getenv("WANDB_API_KEY", None),
}

