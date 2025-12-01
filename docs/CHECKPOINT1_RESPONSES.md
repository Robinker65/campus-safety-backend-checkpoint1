## Part 2: Data Collection & EDA

### Dataset Lineage and Operations

Our dataset originates from the Atlanta Police Department's Open Data Portal, spanning 2009 through October 2025. We started with 288,866 raw incident records across three files representing different time periods and crime categories. The 2009-2020 data came in a combined format with three crime types, while the 2021-2025 period split burglary and larceny into separate files. This structural difference required careful standardization during ingestion.

The transformation pipeline applies several sequential operations. First, we standardize column names across the different file formats—the older data uses "Report Number" while newer data uses "IncidentNumber", for example. We then parse dates, handling multiple timestamp formats, and convert coordinates from Web Mercator projection to standard latitude/longitude. The spatial filtering step creates 1-mile radius buffers around each of our five Atlanta campuses and performs geometric intersection to identify relevant incidents. Finally, we extract temporal features like day of week, month, and year, and assign each incident to its nearest campus.

After this pipeline, we retain 9,704 burglary incidents from an initial 70,731 burglary records. This 13.7% retention rate might seem aggressive, but it precisely targets our goal—we're modeling campus-area crime, not citywide patterns. The spatial filter ensures every incident in our analysis falls within actionable distance of at least one campus.

### Dataset Metadata

Our final ML-ready dataset contains 9,704 burglary incidents with the following characteristics. Temporally, it spans January 1, 2009 through October 23, 2025—nearly 17 years of consistent reporting. Spatially, it covers five Atlanta university campuses: Georgia State, Georgia Tech, Clark Atlanta, Spelman, and Morehouse. Each incident includes geographic coordinates (latitude/longitude), timestamp information, and campus assignment based on proximity.

The data splits naturally into two regimes. The historical period (2009-2020) contains 8,252 incidents averaging 687 per year, while the recent period (2021-2025) contains 1,452 incidents averaging 290 per year. This 58% reduction between periods represents a fundamental shift in the risk landscape that our models must account for.

Key metadata fields include: incident report number (unique identifier), occurred date (primary temporal key), crime category (burglary focus), geographic coordinates, nearest campus code, distance to nearest campus center, year/month/week temporal components, day of week, and weekend indicator. We've intentionally kept the feature set minimal at this stage—complex feature engineering comes in Sprint 2.

### Data Quality and Transformations

Data quality presented several challenges requiring systematic solutions. Missing coordinates appeared in approximately 2% of records—we dropped these since geolocation is fundamental to our spatial analysis. Duplicate reports (same incident number and date) accounted for less than 0.5% and were removed keeping the first occurrence. Invalid coordinates showing (0,0) or falling outside Atlanta's geographic bounds (33.6-33.9°N, -84.6 to -84.2°W) were filtered out, removing roughly 87% of the original burglary records—though most of these fell outside campus areas anyway.

The coordinate system transformation deserves special attention. The 2009-2020 data uses Web Mercator projection (EPSG:3857) with x,y coordinates in meters, while 2021-2025 data provides direct latitude/longitude (EPSG:4326). We convert everything to WGS84 lat/lon for consistency, then briefly transform to UTM Zone 16N (EPSG:32616) for accurate distance calculations before converting back. This projection juggling ensures our 1-mile radius is truly 1 mile, not a distorted ellipse.

Date handling also required normalization. The newer data provides both "ReportDate" and "OccurredFromDate"—we use OccurredFromDate when available as it better represents when the crime actually happened versus when someone reported it. Time zones aren't explicitly marked but we assume all timestamps are local Atlanta time.

### EDA: Distributions and Patterns

The temporal distribution reveals four distinct phases. From 2009-2012, we see elevated incident levels averaging 947 per year—this represents the high-crime era. Then 2013-2016 shows gradual decline to 751 per year. The 2017-2020 period accelerates the decline dramatically, dropping to 383 per year average. Finally, 2021-2025 establishes a stable new baseline around 290 per year with remarkably low variance (standard deviation of just 15.5 compared to 289.9 historically).

This variance reduction is perhaps our most important finding for modeling purposes. In the recent period, year-to-year incident counts cluster tightly between 282 and 315. Such predictability creates excellent conditions for time series forecasting. The coefficient of variation dropped from 42% (2009-2020) to just 5% (2021-2025), meaning recent patterns are highly consistent and therefore highly predictable.

Campus distribution shows interesting spatial heterogeneity. Georgia Tech leads overall with 2,260 incidents (23.3%), followed closely by Georgia State (1,984, 20.4%) and Spelman (1,976, 20.4%). However, this overall ranking masks a dramatic reversal between periods. Historically (2009-2020), Georgia Tech led while Georgia State ranked last among the five. Recently (2021-2025), Georgia State jumped to first place while the Atlanta University Center campuses (Spelman, Clark Atlanta, Morehouse) improved substantially more than the downtown/midtown campuses.

The AUC's geographic clustering creates an interesting analytical challenge. Spelman, Clark Atlanta, and Morehouse sit within a mile of each other, meaning their 1-mile radii overlap significantly. An incident occurring at the intersection of their zones gets assigned to the nearest campus, but it really affects all three. This suggests we should analyze the AUC both as individual campuses (for operational specifics) and as a unified neighborhood (for understanding broader dynamics).

Day of week analysis confirms the Checkpoint 1 finding that Tuesday through Thursday show elevated risk, particularly during the 10 AM to 4 PM window. This makes perfect sense from an opportunity perspective—peak campus activity during weekday business hours means maximum movement of students between classes, maximum unattended residences and vehicles, and maximum opportunities for theft. Weekends see lower incidents simply because fewer students follow scheduled activities that create predictable absence patterns.

### Feature-Target Relationships

Our primary target for forecasting models is weekly (or daily, pending final decision) incident count per campus. For classification, it's binary high-risk versus normal-risk designation. The temporal features show strong relationships with the target. Year shows a clear negative trend (crime decreasing over time). Month shows moderate variation with slight peaks in certain months. Day of week shows the Tuesday-Thursday elevation. Quarter shows some seasonal patterns worth investigating further.

Spatial features also relate strongly to the target. Campus code itself is highly predictive—GSU's recent average (97 incidents/year) differs dramatically from Morehouse's (30 incidents/year). Distance to campus center likely matters too, though we haven't yet tested this relationship rigorously. We expect incidents to cluster closer to campus cores where student density peaks.

The COVID-19 period (2020-2021) stands out as a temporal anomaly with strong negative relationship to incident counts. This suggests we need either indicator variables or training set exclusion to handle this structural break. The relationship isn't linear—2020 shows a modest drop, 2021 shows a deeper drop, then 2022-2024 shows gradual recovery. Simple year trends won't capture this non-monotonic pattern.

---

## Part 3: Initial Modeling Approach

### Model Selection Strategy

We're approaching this as three interconnected problems requiring different model families. For **time series forecasting** of weekly or daily incident counts, we'll start with ARIMA/SARIMA as our baseline. These classical methods work well for data with clear trends and potential seasonality, and they're interpretable enough to explain to non-technical stakeholders. We'll then explore XGBoost regressors which can capture non-linear relationships between features like day-of-week, holidays, and academic calendar events. If our daily time series shows sufficient length and patterns, we might test LSTM networks, though with only 6,000 daily observations across five campuses, we'd need careful regularization.

For **high-risk classification** (predicting whether a given week exceeds some threshold), we'll begin with logistic regression as an interpretable baseline, then move to ensemble methods. Random Forest and XGBoost classifiers should capture the complex interactions between temporal and spatial features. The key challenge here is defining "high-risk" in a campus-specific way—GSU's 75th percentile differs dramatically from Morehouse's.

For **spatial hotspot detection**, we'll use clustering and density estimation rather than supervised learning since we're identifying patterns rather than predicting labels. DBSCAN clustering should identify geographic concentrations of incidents, while kernel density estimation provides smooth probability surfaces we can visualize as heatmaps. The Getis-Ord Gi* statistic will help identify statistically significant hotspots versus random clustering.

### Computing Requirements

Our computing needs remain modest given the dataset size and model complexity. The 9,704 incidents fit comfortably in memory on any modern laptop. Training ARIMA models on ~850 weekly observations takes seconds. XGBoost models on similar sized datasets train in under a minute on a standard MacBook. Even if we move to daily granularity (6,000 observations), we're still in the "trains on a laptop" regime.

The spatial operations require more care. Creating 1-mile buffers and performing spatial joins across 70,000+ incidents originally took several minutes without optimization. We've already addressed this by filtering first, but future iterations with more sophisticated spatial features might benefit from GeoPandas's spatial indexing or PostGIS queries. For now, local development machines suffice.

Model training for our first prototypes should complete in under 5 minutes total—30 seconds for ARIMA, 2 minutes for XGBoost with cross-validation, maybe 2 minutes for spatial clustering. We'll run 10-15 experiments initially: testing ARIMA vs SARIMA, trying different XGBoost hyperparameters, comparing daily versus weekly aggregation. Total compute time: perhaps 30-60 minutes for the initial experimental suite. This is entirely manageable on local machines before we even consider cloud resources.

### Accuracy Metrics and Loss Functions

For **regression** (forecasting incident counts), we'll use Mean Absolute Percentage Error (MAPE) as our primary metric since the project specification targets MAPE < 15%. MAPE has the advantage of being scale-independent, so we can compare across campuses with different incident rates. We'll also track RMSE (Root Mean Squared Error) and MAE (Mean Absolute Error) for completeness. The loss function for XGBoost will be squared error initially, though we might explore quantile regression to generate prediction intervals.

For **classification** (high-risk week identification), accuracy serves as our primary metric given the 70% target. We'll also track precision, recall, and F1-score to understand false positive versus false negative tradeoffs. From an operational perspective, false negatives (missing a high-risk week) seem more costly than false positives (over-alerting), so we might optimize for recall. The loss function will be log loss (cross-entropy) for both logistic regression and XGBoost classifier.

For **spatial hotspots**, we'll use the newly introduced Prediction Accuracy Index (PAI) and Recapture Rate Index (RRI). PAI measures efficiency—if our hotspots cover 2% of area but capture 10% of crimes, we achieve PAI = 5, meeting the target of ≥5. RRI measures temporal stability by checking whether today's predicted hotspots align with tomorrow's actual incidents. Target RRI ≥ 70% ensures predictions remain operationally relevant over time.

Traditional hotspot coverage (≥70% of incidents within predicted zones) remains important, but PAI adds the crucial constraint that we can't just predict "crime everywhere" to achieve high coverage.

### Baseline Results: What to Expect

We haven't yet trained formal models (that's Sprint 3), but we can set reasonable baseline expectations based on the data characteristics. For time series forecasting, a naive baseline of "next week will match last week" would achieve roughly 15-20% MAPE on the stable recent period given the low variance. A seasonal naive model ("next week will match the same week last year") might achieve 12-15% MAPE. These set the bar—our ARIMA and XGBoost models need to beat these simple benchmarks.

For classification, a frequency-based baseline ("high-risk if last week was high-risk") would achieve around 60-65% accuracy given the temporal autocorrelation in the data. A campus-specific baseline that accounts for different risk levels might reach 65-70%. Our target of 70% is achievable but not trivial—it requires capturing the day-of-week and seasonal patterns we've identified in EDA.

For spatial hotspots, a simple approach of using last month's incident locations as next month's predicted hotspots would likely achieve 50-60% coverage but with PAI around 2-3 (inefficient). We need to achieve 70% coverage with PAI ≥ 5, which means our hotspots must be tightly concentrated rather than spread across large areas.

We'll log all experiments in Weights & Biases, tracking hyperparameters, training/validation metrics, and computational time. The dashboard will show learning curves, parameter importance, and model comparisons. For the Checkpoint 1 presentation, we'll have screenshots showing at minimum 5-10 experiments comparing ARIMA variants, XGBoost configurations, and spatial clustering parameters.

---

