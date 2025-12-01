What are we trying to solve? 
●Burglary related crimes frequently occur near college campuses, posing safety risks to students. 
●However, universities currently lack predictive tools to anticipate high-risk periods and emerging crime hotspots. 
●This project addresses that gap by building a data driven solution focused on Atlanta’s major campuses.
What exactly is our goal?
To design and implement a predictive modeling and visualization system that:
●Forecasts weekly burglary risk around major Atlanta campuses.

●Identifies spatial crime hotspots within a one-mile radius of each campus.

●Delivers actionable insights through an interactive dashboard to support proactive safety strategies.

How will we know we have reached our goal?

●Capture ≥70% of actual incidents within predicted hotspot zones.
●Achieve ≥70% accuracy in predicting high-risk weeks.
●Keep MAPE (Mean absolute percentage errors) below 15% for weekly burglary forecasts.

Sprint 1 : Business Understanding & EDA
-Define objectives and success criteria.
-Collect APD crime data and perform exploratory analysis time period.
-Compare DOE data
-Deliverables: EDA report +  modeling plan.
-Business & Data Understanding

Sprint 2 : Data Prep & Feature Engineering
-Clean and preprocess data (offense categories, dates, missing values).
-Filter to 1-mile campus zones and engineer temporal/spatial features.
-Deliverable: Final dataset and feature set for modeling.
-Data Prep

Sprint 3 : Modeling & Evaluation
-Forecast weekly crime counts near each campus using past data and trends.
-Classify “high-risk weeks” by predicting whether burglary levels will exceed a set threshold.
-Identify hotspot areas on a map using clustering and heatmaps.
-Deliverable: Predictive models, hotspot maps, and evaluation results.
-Modeling & Evaluation

Sprint 4 : Deployment & Dashboards
-Develop dashboard with forecasts, hotspots, and risk probabilities.
-Document workflow and prepare final presentation.
-Deliverable: Dashboard, GitHub repo, final report.
-Deployment
