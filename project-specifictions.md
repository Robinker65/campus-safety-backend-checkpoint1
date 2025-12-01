## Background

Burglary and burglary-related crimes occur frequently around major college campuses in Atlanta, posing significant safety concerns for students. Despite the availability of crime statistics, universities currently lack predictive tools capable of forecasting high-risk periods and emerging crime hotspots. This project aims to address that gap by developing a data-driven solution that combines spatiotemporal analysis, machine learning, and GIS-based visualization to help students, university administrators, and local stakeholders make safer and more informed decisions.

The project focuses on four primary campuses in Atlanta:

- **Georgia State University (GSU)**
- **Georgia Institute of Technology (Georgia Tech)**
- **Clark Atlanta University (CAU)**
- **Spelman College**

The key objectives of the project are to:

1. **Forecast weekly burglary risk** for each campus.
2. **Identify spatial hotspot areas** within a confirmed one-mile radius of each campus, based on official campus boundary polygons.
3. **Deliver actionable insights through an interactive dashboard**, enabling users to understand crime patterns and anticipate potential risks.

Success for this project is defined by the following measurable targets:

- Accurately capturing **≥ 70% of actual burglary incidents within predicted hotspot zones**.
- Achieving **≥ 70% accuracy** in predicting high-risk weeks for each campus.
- Maintaining **< 15% MAPE (Mean Absolute Percentage Error)** for weekly burglary forecasts.

To accomplish this, the project adopts a **CRISP-DM inspired approach executed through four structured sprints**:

1. **Business & Data Understanding**
2. **Data Preparation & Feature Engineering**
3. **Modeling & Evaluation**
4. **Deployment & Dashboard Delivery**

The technical stack includes a backend-driven **Lambda-style architecture**, with batch and on-demand machine learning inference, a PostgreSQL + PostGIS spatial database, and a Python-based data and model pipeline. Deployment will utilize Render (for hosting the backend), Render Cron + Prefect (for scheduling), and REST APIs to serve predictions and hotspot data to the dashboard.

The backend system plays a central role in enabling the data, model, and inference infrastructure necessary for the interactive dashboard and real-time insights.

# Backend – Full Scope of Work

## 1. Purpose and Scope

The backend is responsible for building the full data and model pipeline required to support the project’s objectives of forecasting weekly burglary risk and identifying spatial hotspots within a one-mile radius of each campus.  
This includes data ingestion, storage, transformation, feature engineering, model training, batch and on-demand inference, APIs, and deployment.

This scope strictly aligns with the project requirements and deliverables defined in the internal documents.

---

## 2. Data Sources (Confirmed)

### Primary Source (for modeling and pipeline)

- **Atlanta Police Department Open Data Portal (APD)**  
  Provides offense type, timestamp, and geographic coordinates.
  
  **Available Datasets**:
  - `2009-2020-3-categories.csv`: 265,557 records
    - Contains three crime types: BURGLARY, LARCENY-FROM VEHICLE, LARCENY-NON VEHICLE
    - Coordinates in Web Mercator projection (EPSG:3857)
    - Columns: Report Number, Report Date, Day Occurred, Occur Time, Zone, Location, Crime Type, ObjectId, x, y
  
  - `2021-2025-Burglary.csv`: 8,090 records
    - Burglary/Breaking & Entering offenses only
    - Coordinates in WGS84 (latitude/longitude)
    - Enhanced metadata: NIBRS codes, location types, neighborhood names, beats, districts
    - Columns: OBJECTID, IncidentNumber, ReportDate, OccurredFromDate, OccurredToDate, Day_of_the_week, 
               NIBRS_Offense, StreetAddress, LocationType, Longitude, Latitude, Zone_int, BEAT_Text, 
               DISTRICT, NPU, NhoodName, x, y
  
  - `2021-2025-All-Other_larceny.csv`: 15,219 records
    - All Other Larceny offenses (NIBRS Code 23H)
    - Same schema as 2021-2025 Burglary data
  
  **Data Mapping**:
  - **Primary focus**: Burglary crimes (NIBRS Code 220)
  - **For 2009-2020 data**: Extract records where `Crime Type` contains "BURGLARY"
  - **For 2009-2020 data**: Other crimes (LARCENY-*) are mapped to "larceny" category
  - **For 2021-2025 data**: Use separate Burglary and Larceny files
  
### Secondary Sources (for cross-validation and contextual discrepancy analysis)

- **U.S. Department of Education (DOE) – Campus Safety & Security (CSS)**
- **Annual Campus Safety Reports** from:
  - Georgia State University  
  - Georgia Tech  
  - Clark Atlanta University  
  - Spelman College  

> These secondary sources are used only for comparison, validation, and reporting — not for core model training.

### Campus Location Data

Campus coordinates (WGS84) for 1-mile radius spatial filtering:
- **Georgia State University**: 33.75357, -84.3859
- **Georgia Institute of Technology**: 33.77233, -84.39456
- **Clark Atlanta University**: 33.74898, -84.41239
- **Spelman College**: 33.74507, -84.41134

**Spatial Filtering Method**:
- Create 1-mile (1609.34 meters) buffer around each campus center
- Use UTM Zone 16N (EPSG:32616) projection for accurate distance calculation
- Filter incidents within buffer zones using spatial join
- Assign each incident to nearest campus

### Data Quality Notes

1. **Coordinate Systems**:
   - 2009-2020 data uses Web Mercator (x, y in meters)
   - 2021-2025 data uses WGS84 (latitude, longitude in decimal degrees)
   - Conversion function implemented to standardize to WGS84

2. **Date Handling**:
   - 2009-2020: `Report Date` field
   - 2021-2025: `OccurredFromDate` (preferred) and `ReportDate` fields
   - All dates normalized to `occurred_date` field

3. **Data Validation**:
   - Atlanta geographic bounds: 33.6-33.9° latitude, -84.6 to -84.2° longitude
   - Records outside bounds are filtered out
   - Invalid coordinates (0,0) or missing coordinates removed
   - Duplicate reports (by report_number + date) are removed

4. **Test Set Configuration**:
   - **Training Data**: 2009-2024 (for model development)
   - **Test Data**: 2025 (for final model evaluation)
   - Note: 2025 data is partial (through October), consider using 2024 as test set

---

## 3. Technical Architecture Responsibilities

Backend is responsible for implementing the following architecture components:

- **ETL Pipeline**: Extract, clean, transform APD data, incorporate DOE/Campus reports for validation.
- **Database Layer**: Structured storage using PostgreSQL + PostGIS.
- **Lambda Architecture (Backend-Side)**:
  - Batch layer for scheduled model training and predictions
  - On-demand inference pathway for “evergreen” capability
- **Model Serving Layer**: Provide batch-generated and on-demand predictions.
- **REST API Layer** for Dashboard and external use.
- **Deployment & Scheduling** using Render + Render Cron + Prefect.

---

## 4. Backend Responsibilities by Phase (Sprint-Aligned)

### Sprint 1 – Business & Data Understanding (Backend Tasks)

#### 1.1 Data Acquisition & Access Setup

- Connect to APD Open Data Portal API/endpoint.
- Retrieve initial raw offense data for the defined crime categories (burglary-related offenses).
- Collect DOE and Campus Annual Reports for cross-validation use.

#### 1.2 Data Exploration Support

- Conduct initial exploratory data extraction for EDA.
- Provide EDA datasets and summary tables to team for further analysis.

**Deliverables (Backend-related):**

- Initial APD raw dataset extract
- Structured sample dataset for EDA

---

### Sprint 2 – Data Preparation & Feature Engineering

#### 2.1 Database and Data Model Setup

- Create PostgreSQL + PostGIS database.
- Design and implement the following database tables:
  - `incidents_raw`
  - `incidents_clean`
  - `campus_boundaries`
  - `features_weekly`
  - `model_predictions` (batch & on-demand results)

#### 2.2 Spatial Data Integration

- Load **official campus polygon boundaries** into PostGIS.
- Apply 1-mile spatial filtering using polygon-based boundaries.

#### 2.3 Data Cleaning and Standardization

- Normalize offense category labels, timestamps, coordinate formats, and missing values.

#### 2.4 Feature Engineering

- Create temporal features (e.g., week number, semester/holiday flags, lag and rolling statistics).
- Create spatial features for hotspot analysis.
- Store final feature set into `features_weekly`.

**Deliverables:**

- Cleaned and standardized datasets
- Final modeling-ready feature table (`features_weekly`)

---

### Sprint 3 – Modeling & Evaluation

#### 3.1 Model Development

- Train weekly burglary forecasting models using historical APD data.
- Build high-risk week classification model.
- Perform spatial clustering for hotspot identification.

#### 3.2 Evaluation

- Evaluate models using regression and classification metrics.
- Validate hotspot accuracy using coverage metrics.

#### 3.3 Experiment Tracking

- Track experiments, models, and evaluation results using Weights & Biases (W&B).

**Deliverables:**

- Trained models and evaluation results
- Stored predictions for batch inference
- Initial hotspot spatial outputs

---

### Sprint 4 – Deployment & Model Serving

#### 4.1 Lambda-Style Serving Implementation (Hybrid)

Backend must implement both:

- **Batch Inference** (scheduled weekly)
- **On-Demand Inference** via API for selected campus/week

#### 4.2 API Development

Provide the following endpoints (JSON or GeoJSON):

| Endpoint | Description |
|----------|---------------|
| `/api/risk/week` | Weekly risk score & classification |
| `/api/hotspots` | GeoJSON hotspot areas for given campus/week |
| `/api/metrics/latest` | Latest model performance metrics |
| `/api/predict` | On-demand inference endpoint |

#### 4.3 Deployment & Scheduling

- Deploy backend services on Render.
- Configure Render Cron + Prefect for scheduled ETL, batch inference, and data refresh.

**Deliverables:**

- Fully deployed backend system
- API accessible for Dashboard
- Automated batch and on-demand pipeline

---

## 5. Cross-Cutting Backend Responsibilities

| Category | Responsibilities |
|----------|------------------|
| Data Governance | Versioning, schema control, and data consistency checks |
| Code Quality | Modularized code, reusable components, linting, type hints |
| Logging & Monitoring | System logging, model performance tracking |
| Data Validation Support | Enable Testing role to validate data accuracy and schema |

---

## 6. Out-of-Scope for Backend

The backend does not own:

- UX/UI design or dashboard visuals
- Writing the full project report (Documentation owns this), except for backend-specific sections
- Manual high-risk classification thresholds (must be defined jointly before implementation)

---

## 7. Final Backend Deliverables Checklist (End-of-Project)

- ✅ Complete ETL pipeline with automated refresh
- ✅ Cleaned, standardized, and spatially filtered APD dataset
- ✅ Feature store for temporal and spatial modeling
- ✅ Trained forecasting and classification models
- ✅ Hotspot clustering results & storage
- ✅ Batch + on-demand inference system
- ✅ REST API for dashboard integration
- ✅ Fully deployed backend with scheduling and monitoring
