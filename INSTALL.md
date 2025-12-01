# Installation Guide

## Quick Start (Minimal Dependencies)

The project has been set up with scripts that work with minimal dependencies. You can start exploring the data immediately:

```bash
# Quick data exploration (no geopandas required)
python scripts/00_quick_data_exploration.py

# Generate visualizations (matplotlib only)
python scripts/03_quick_visualizations.py
```

## Full Installation

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Option 1: Basic Installation (Current Working Setup)

Currently working packages:
```bash
pip install pandas numpy matplotlib python-dotenv
```

### Option 2: Full Installation (For Complete Functionality)

If you encounter SSL certificate issues with pip, try one of these solutions:

#### Solution A: Use trusted hosts
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

#### Solution B: Disable SSL verification (not recommended for production)
```bash
pip install --trusted-host pypi.python.org --trusted-host pypi.org --trusted-host files.pythonhosted.org geopandas shapely seaborn scikit-learn xgboost
```

#### Solution C: Fix SSL certificates (macOS)
```bash
# Install certificates for Python
/Applications/Python\ 3.11/Install\ Certificates.command

# Then try normal installation
pip install -r requirements.txt
```

#### Solution D: Use conda (alternative)
```bash
# Create conda environment
conda create -n campus-safety python=3.11
conda activate campus-safety

# Install packages via conda
conda install -c conda-forge geopandas pandas numpy matplotlib seaborn scikit-learn xgboost fastapi uvicorn
```

### Verify Installation

```bash
# Test basic imports
python -c "import pandas, numpy, matplotlib; print('Basic packages OK')"

# Test geospatial (if installed)
python -c "import geopandas, shapely; print('Geospatial packages OK')"
```

## Project Setup

1. Clone the repository (if not already done)
```bash
cd /Users/liam/Desktop/campus-safety-backend
```

2. Create environment file
```bash
cp .env.example .env
# Edit .env with your configuration if needed
```

3. Verify data files
```bash
ls -lh data/raw/APD/
# Should see three CSV files
```

4. Run initial data processing
```bash
python scripts/00_quick_data_exploration.py
```

5. Generate visualizations
```bash
python scripts/03_quick_visualizations.py
# Check outputs/visualizations/ for results
```

## Current Status

### ✅ Working Without Additional Installation
- Data loading and exploration
- Data cleaning and spatial filtering
- Basic visualizations
- Summary statistics

### 🔧 Requires Full Installation
- Complete spatial analysis with geopandas (`scripts/01_data_processing.py`)
- Advanced EDA (`scripts/02_exploratory_analysis.py`)
- Model training (when implemented)
- API development (when implemented)

## Troubleshooting

### SSL Certificate Error

If you see:
```
[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed
```

**For macOS users**:
1. Run the certificate installation script that comes with Python
2. Or reinstall Python from python.org

**For all users**:
- Use the `--trusted-host` flags shown above
- Or use conda instead of pip

### Import Errors

If you get `ModuleNotFoundError`:
1. Check you're in the correct directory
2. Verify Python version: `python --version` (should be 3.11+)
3. Try installing specific package: `pip install <package-name>`

### Memory Issues

If scripts run out of memory:
- Process data in chunks (modify scripts to use `chunksize` parameter)
- Use `dtype` specification to reduce memory usage
- Close other applications

## Development Setup

For contributing to the project:

```bash
# Install development dependencies
pip install black flake8 pytest jupyter

# Format code
black src/ scripts/

# Run linter
flake8 src/ scripts/

# Start Jupyter for notebooks
jupyter notebook
```

## Database Setup (Optional for Now)

PostgreSQL with PostGIS will be needed for Sprint 3+:

### Using Docker
```bash
docker run --name campus-safety-db \
  -e POSTGRES_PASSWORD=mysecretpassword \
  -e POSTGRES_DB=campus_safety \
  -p 5432:5432 \
  -d postgis/postgis:14-3.3
```

### Using Supabase
1. Create account at supabase.com
2. Create new project
3. Enable PostGIS extension
4. Update `.env` with connection string

## Next Steps

After installation:
1. Review `README.md` for project overview
2. Check `docs/checkpoint.md` for current progress
3. See `docs/ARCHITECTURE.md` for technical details
4. Run the quick start scripts to verify everything works

## Support

For issues:
1. Check this guide first
2. Review error messages carefully
3. Search GitHub issues
4. Contact team via Slack

