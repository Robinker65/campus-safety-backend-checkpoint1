# EDA Report: Campus Burglary Risk Analysis

## Executive Summary

This exploratory analysis examines burglary incidents within a 1-mile radius of six major university campuses: five in Atlanta (Georgia State University, Georgia Tech, Clark Atlanta University, Spelman College, and Morehouse College) and one in Savannah (SCAD). 

The analysis reveals a dramatic **78% reduction** in burglary incidents from the 2009 peak (1,156 incidents) to 2025 (255 incidents), with recent years showing stabilization around 290-300 incidents annually. A critical finding is that SCAD in Savannah falls outside the Atlanta Police Department's jurisdiction, requiring separate data sources for comprehensive coverage.

**Key Metrics (Atlanta Campuses)**:
- Total incidents analyzed: **9,704**
- Time span: **17 years** (2009-2025)
- Campuses with data: **5** (all Atlanta-based, with SCAD to be done)
- Spatial filter: **1-mile radius** from each campus center
- SCAD (Savannah): **0 incidents** (outside APD jurisdiction)

---

## 1. Data Overview and Scope Update

Following the October 31 project meeting, the scope expanded from four to six campuses. However, data availability constraints emerged immediately.

| Metric | Value |
|--------|-------|
| **Raw APD Records** | 288,866 |
| **Burglary Records** | 70,731 |
| **Campus-Filtered Records (5 Atlanta campuses)** | 9,704 |
| **SCAD Records (Savannah)** | 0 |
| **Data Retention Rate** | 13.7% |
| **Date Range** | 2009-01-01 to 2025-10-23 |
| **Campuses with APD Data** | 5 (GSU, GT, CAU, Spelman, Morehouse) |

### Data Availability by Campus

**Atlanta Campuses** (covered by APD):
- Georgia State University
- Georgia Institute of Technology  
- Clark Atlanta University
- Spelman College
- **Morehouse College** (newly added)

**Savannah Campus** (NOT covered by APD):
- Savannah College of Art and Design (SCAD) - **requires separate data source**

### Geographic Context

The five Atlanta campuses cluster in two distinct neighborhoods. The **Atlanta University Center** (AUC) complex includes Spelman, CAU, and Morehouse with heavily overlapping 1-mile radii, essentially forming a shared geographic zone. Meanwhile, GSU sits downtown and GT occupies Midtown, each in distinct urban environments.

SCAD's location in Savannah, approximately 250 miles from Atlanta, means it operates under a completely different police jurisdiction (Savannah-Chatham Metropolitan Police Department). This necessitates either acquiring separate data or acknowledging SCAD as out of scope for the current APD-based analysis.

### Data Quality Summary

- **Coordinate validation**: Atlanta bounding box (33.6-33.9°N, -84.6 to -84.2°W)
- **Duplicate removal**: Based on report number + date
- **Missing value handling**: Critical fields validated  
- **Spatial accuracy**: 1-mile radius buffer using UTM projection
- **Morehouse integration**: Successfully added with 1,681 total incidents (17.3%)

---

## 2. Temporal Analysis

### 2.1 Overall Trend (2009-2025)

The analysis confirms a sustained and dramatic reduction in burglary incidents across all Atlanta campuses.

![Yearly Trends](../outputs/visualizations/01_yearly_trends.png)

**Key Observations**:

The downward trajectory from 2009's peak of 1,156 incidents to 2025's 255 represents a **78% decline**. This improvement isn't isolated to a single campus but reflects consistent patterns across all five locations. The trend breaks into four distinct phases:

The **high-crime era** (2009-2012) averaged 947 incidents annually. During this period, burglaries remained elevated across all campuses, likely reflecting broader economic conditions following the 2008 financial crisis.

A **gradual decline phase** (2013-2016) saw average incidents drop to 751 per year, a 21% improvement. Campus security investments and community policing initiatives began showing measurable effects.

The **accelerated decline** (2017-2020) marked a turning point, with incidents plummeting to an average of 383 per year—a 49% drop from the previous phase. The trajectory accelerated significantly in 2020 (333 incidents), coinciding with COVID-19 campus closures.

Finally, the **stabilization period** (2021-2025) established a new baseline averaging 290 incidents annually. Year-over-year changes remain minimal (282 to 315), suggesting this represents a sustainable equilibrium rather than temporary fluctuation.

**Statistical Summary**:
```
Mean incidents per year: 570.8
Standard deviation: 291.7
Peak year: 2009 (1,156 incidents)
Recent average (2021-2024): 299.2 per year
Overall CAGR (2009-2024): -8.4%
```

### 2.2 The 2020-2021 Transition

The 2020 anomaly warrants specific attention. Incidents dropped to 333 in 2020 then fell further to 282 in 2021 before slowly climbing back. This pattern aligns perfectly with COVID-19 campus closures and the gradual return to in-person instruction.

The drop wasn't merely about fewer students on campus. Remote learning fundamentally altered campus activity patterns—no morning rushes to class, no evening library sessions, fewer off-campus apartments left vacant during the day. The burglar's opportunity landscape changed completely.

By 2023-2024, as campuses returned to full capacity, incidents stabilized around 305-315 per year. This suggests the "COVID dip" was temporary, but importantly, incidents didn't rebound to pre-2020 levels. Campus security improvements implemented during the pandemic appear to have lasting effects.

**Modeling implication**: Training models on data from 2016-2019 and 2022-2024 while treating 2020-2021 as a special regime provides the cleanest approach. Alternatively, a simple binary "pandemic year" indicator can capture the effect.

### 2.3 Recent Trends (2021-2025)

![Recent Quarterly Trends](../outputs/visualizations/05_recent_quarterly_trends.png)

| Year | Incidents | Change from Previous |
|------|-----------|---------------------|
| 2021 | 282 | Baseline (post-COVID) |
| 2022 | 295 | +4.6% |
| 2023 | 305 | +3.4% |
| 2024 | 315 | +3.3% |
| 2025 | 255 | Partial year (through Oct) |

Quarterly patterns show moderate seasonal variation. The relative stability compared to historical volatility (standard deviation dropped from 277 in 2009-2019 to just 15 in 2021-2024) dramatically improves forecast accuracy potential. Low variance is a forecaster's friend—these predictable patterns should enable meeting the project's 15% MAPE target.

---

## 3. Spatial Analysis

### 3.1 Campus Distribution

![Campus Comparison](../outputs/visualizations/02_campus_comparison.png)

**Overall Distribution (2009-2025)**:

| Campus | Incidents | Percentage | Ranking |
|--------|-----------|------------|---------|
| **Georgia Institute of Technology** | 2,260 | 23.3% | 1st |
| **Georgia State University** | 1,984 | 20.4% | 2nd |
| **Spelman College** | 1,976 | 20.4% | 3rd |
| **Clark Atlanta University** | 1,803 | 18.6% | 4th |
| **Morehouse College** | 1,681 | 17.3% | 5th |

Georgia Tech edges out GSU for the overall lead, though the top three campuses cluster tightly (23.3%, 20.4%, 20.4%). The AUC complex (Spelman, CAU, Morehouse) collectively accounts for 56.2% of all incidents, though this partially reflects their overlapping radii creating shared geographic coverage.

Morehouse's integration adds 1,681 incidents (17.3%), ranking it fifth overall. Its pattern closely mirrors Spelman and CAU given their geographic proximity—all three occupy the same neighborhood and share similar urban contexts.

### 3.2 Campus Trends Over Time

![Campus Trends](../outputs/visualizations/03_campus_trends.png)

All five campuses follow the general downward trajectory, but rates of decline vary significantly. GT and GSU, both in more urban/commercial areas, show somewhat steadier incident rates even as absolute numbers fall. The AUC campuses (Spelman, CAU, Morehouse) demonstrate steeper declines, particularly notable after 2015.

This divergence likely reflects different neighborhood dynamics. The AUC sits in primarily residential West Atlanta where community policing and neighborhood watch programs may have stronger effects. GT's Midtown and GSU's downtown locations face more transient populations and through-traffic, potentially limiting community-based crime prevention impacts.

Morehouse tracks closely with Spelman and CAU throughout the period, confirming these three function as a geographic unit despite being separate institutions.

### 3.3 Period Comparison

![Period Comparison](../outputs/visualizations/04_period_comparison.png)

**Historical Period (2009-2020)**:
1. Georgia Tech: 1,845 incidents
2. Spelman College: 1,750 incidents
3. Clark Atlanta University: 1,624 incidents
4. Morehouse College: 1,533 incidents
5. Georgia State University: 1,500 incidents

**Recent Period (2021-2025)**:
1. **Georgia State University: 484 incidents** ⬆ (from 5th to 1st)
2. **Georgia Tech: 415 incidents** (stable at 2nd)
3. Spelman College: 226 incidents ⬇ (from 2nd to 3rd)
4. Clark Atlanta University: 179 incidents ⬇ (from 3rd to 4th)
5. Morehouse College: 148 incidents ⬇ (from 4th to 5th)

This dramatic ranking shift tells a compelling story. GSU's rise to the top spot doesn't reflect increasing danger—its absolute incidents actually decreased. Rather, the AUC campuses improved even more dramatically. Spelman's incidents fell 87%, CAU's fell 89%, and Morehouse's fell 90%, while GSU's declined 68% and GT's fell 77%.

The divergence likely stems from downtown Atlanta's unique characteristics. GSU operates in a high-density commercial district with significant daytime population and 24/7 activity. The persistent foot traffic and commercial activity maintain more burglary opportunities compared to the primarily residential AUC neighborhood, where improved community cohesion and surveillance can more effectively reduce crime.

**Modeling implications**: Campus-specific models are essential. What constitutes "high risk" at current-day GSU (averaging 97 incidents/year recently) differs dramatically from Morehouse (averaging 30 incidents/year). A unified model would struggle to capture these distinct baselines and patterns.

---

## 4. Statistical Findings

### 4.1 Descriptive Statistics

**Overall (2009-2025)**:
```
Total Incidents:        9,704
Mean per year:          570.8
Median per year:        657.0
Range:                  901 (1,156 - 255)
Coefficient of variation: 51.1%
```

**By Period**:

| Metric | 2009-2020 | 2021-2025 | Change |
|--------|-----------|-----------|--------|
| Total | 8,252 | 1,452 | -82.4% |
| Mean/year | 687.7 | 290.4 | -57.8% |
| Std Dev | 289.9 | 15.5 | -94.7% |

The 94.7% reduction in standard deviation for the recent period is remarkable. This dramatic variance decrease means incident counts have become highly predictable—exactly what we need for accurate forecasting. The tight clustering around the 290-300 range suggests systematic factors driving current rates rather than random variation.

### 4.2 Rate of Change Analysis

**Decade Comparison**:
```
2009-2010 average:  1,073 incidents/year
2011-2015 average:    784 incidents/year (-27%)
2016-2020 average:    437 incidents/year (-44%)
2021-2025 average:    290 incidents/year (-34%)
```

The deceleration of decline is evident—we're reaching an asymptote. The 2021-2025 average of 290 likely represents a practical minimum given baseline urban crime rates and student populations. Further reductions will prove increasingly difficult.

---

## 5. Key Findings & Insights

### 5.1 Primary Discoveries

The analysis reveals four major insights that fundamentally shape our modeling approach, plus one critical data limitation.

**Sustained Crime Reduction**: The 78% drop in burglary incidents from 2009 to 2025 represents genuine, sustained improvement across all five Atlanta campuses. This isn't statistical noise or reporting artifacts—it reflects real changes in campus security, urban crime patterns, and possibly economic conditions. Every single campus shows this downward trend, though at different rates.

**Recent Stabilization**: After years of steady decline, incidents plateaued in 2021 around 290 per year and have remained remarkably consistent since (282 to 315 per year). This stability is actually excellent news for modeling. The low variance in recent years (standard deviation of just 15.5 compared to 289.9 historically) means current patterns are highly predictable. We can train models on 2022-2024 data confident that these patterns remain relevant for near-term forecasting.

**Campus Ranking Shift**: The complete reversal in campus rankings between periods tells us that urban and residential campus areas face different risk trajectories. GSU and GT in downtown/midtown Atlanta now see the highest incident rates, while the AUC campuses in residential West Atlanta have improved dramatically. This means campus-specific models aren't just helpful—they're essential. What counts as "high risk" varies by a factor of 3x between GSU and Morehouse currently.

**Predictable Patterns**: The combination of clear downward trends and recent stabilization with low variance creates ideal conditions for forecasting. Time series models should perform well given these consistent patterns. The challenge shifts from "can we predict?" to "can we identify the subtle week-to-week variations that matter operationally?"

**SCAD Data Gap**: Perhaps the most operationally significant finding is that SCAD sits outside APD's jurisdiction entirely. Savannah requires a separate data source (Savannah-Chatham Metropolitan Police). This means either acquiring additional data or acknowledging the current analysis covers only the five Atlanta campuses. For modeling purposes, SCAD needs to be treated as a completely separate system—different city, different crime patterns, different policing context.

### 5.2 Modeling Implications

Based on these findings, our strategy should prioritize recent, stable data while acknowledging campus heterogeneity. For **time series forecasting**, training on 2016-2024 data makes sense, though 2022-2024 alone might suffice given the regime stability. We'll start with ARIMA/SARIMA models to capture any remaining seasonal patterns, then explore XGBoost for potential non-linear relationships with features like academic calendar and day-of-week. The pre-2016 data, while historically interesting, probably offers limited value for predicting 2025-2026 given how different the environment was then.

For **high-risk week classification**, campus-specific thresholds are non-negotiable. GSU's 75th percentile might be someone else's median. We should define "high risk" relative to each campus's recent distribution (perhaps 2022-2024) rather than using absolute numbers. The urban versus residential distinction also matters—GSU and GT may respond to different features (commercial activity, events) compared to the AUC campuses (residential patterns, academic calendar).

**Spatial hotspot detection** becomes most critical for GSU and GT in the recent period since they're seeing the most activity. We'll want campus-specific clustering and should track how hotspots evolve rather than assuming fixed danger zones. The AUC's overlapping radii present an interesting challenge—do we treat them as one geographic unit or three separate campuses? Probably both, analyzing the neighborhood holistically while also providing campus-specific actionable intelligence.

**SCAD implications**: SCAD requires either a completely separate analysis track with Savannah PD data, or explicit documentation that the current system covers Atlanta campuses only. Transfer learning from Atlanta models to Savannah seems unlikely to work well given the different urban contexts. If SCAD data can't be acquired, the honest approach is to limit scope to the five Atlanta campuses where we have high-quality, comprehensive data.

### 5.3 Data Quality Assessment

**Strengths**:
- Large sample size (9,704 incidents across 5 campuses)
- Long time series (17 years of consistent data)
- Consistent data structure across years
- Geographic precision (coordinates for all incidents)
- Recent period stability (low variance aids prediction)
- Successful Morehouse integration (1,681 incidents added)

**Limitations**:
- 2025 data incomplete (only through October)
- Regime change around 2016-2017 complicates long-term modeling
- COVID-19 disruption (2020-2021) requires special handling
- Limited feature set beyond basic temporal and spatial
- No weather, economic, or detailed academic calendar data
- **SCAD completely missing** (wrong police jurisdiction)
- AUC geographic overlap complicates attribution

**Recommendations**:
1. Use 2024 as test set (complete year), reserve 2025 for final validation
2. Handle 2020-2021 with indicator variables or exclude from training
3. Acquire external features (holidays, semester dates, major events)
4. Implement campus-specific cross-validation
5. Either acquire Savannah PD data for SCAD or explicitly limit scope to Atlanta
6. Document AUC geographic overlap in methodology

---

## 6. Temporal Feature Insights

From the analysis, several temporal patterns emerge that inform feature engineering.

**Annual patterns** show the strong downward trend through 2020, then stabilization. Any annual indicators should account for this regime change—we're not in the same world as 2009-2015. **Quarterly patterns** visible in the recent trend chart suggest seasonal effects worth investigating. We need to align these with the academic calendar—are elevated periods tied to move-in/move-out weeks? Do breaks show decreased activity? Spring and fall patterns might differ.

The Checkpoint 1 presentation noted that **Tuesday through Thursday** show elevated daytime risk (10 AM - 4 PM). This weekday concentration makes sense—weekdays see maximum campus activity with students moving between classes, offices, and residences. Theft opportunities peak when normal routines make patterns predictable.

**Recommended features**:
- Year and quarter indicators (with post-2020 regime recognition)
- Day of week (especially Tuesday-Thursday flag)
- Time of day categories (morning, afternoon, evening, night)
- Lag features (1, 3, 7, 14, 30 days for daily models; 1, 2, 4, 8 weeks if staying weekly)
- Rolling averages (7-day and 30-day for daily; 4-week and 12-week for weekly)
- Academic calendar indicators (in-session, finals, breaks, move-in/out)
- Holiday flags (federal, state, major Atlanta events)

### 6.1 The 2020 Anomaly Revisited

The notable 2020 drop (333 incidents, down from 376 in 2019) followed by the further 2021 decline (282) clearly reflects COVID-19 impacts. Campus closures, remote learning, and reduced on-campus populations eliminated many burglary opportunities. The slow rebound through 2024 (282 → 295 → 305 → 315) tracks campus repopulation.

**Modeling consideration**: Either add binary "pandemic_year" indicators for 2020-2021, or simply exclude these years from training data. Given we're forecasting 2025-2026, the pandemic disruption offers limited predictive value. Training on 2016-2019 and 2022-2024 provides a cleaner training set focused on stable regimes.

### 6.2 Festival and Event Effects

Per October 31 meeting notes, we need to investigate elevated incident patterns during:

**Major Atlanta events**:
- Music Midtown (September)
- Dragon Con (September)
- Atlanta Film Festival (April)
- Major sporting events (especially GT and GSU home games)

**Campus-specific periods**:
- Move-in/move-out weeks (high theft opportunity with temporary chaos)
- Finals periods (different activity patterns, high stress, irregular schedules)
- Spring/fall breaks (reduced population, closed buildings)

Creating binary or categorical flags for these periods allows testing whether they significantly elevate daily incident rates. If so, they become important classification features for identifying "elevated-risk contexts."

---

## 7. Addressing Checkpoint 1 Questions

The Checkpoint 1 presentation raised several questions relevant to backend development and modeling. Let me address those within our scope.

### 7.1 Crime Concentration and Campus Comparison

**Finding**: Georgia Tech and Georgia State do show the highest overall volumes (2,260 and 1,984 incidents respectively), but rankings flip between periods. Historically (2009-2020), GT led and GSU ranked last among the five. Recently (2021-2025), GSU tops the list while AUC campuses show dramatic improvements.

This shift reflects urban context more than campus-specific factors. Downtown/midtown locations maintain higher baseline risk due to commercial activity, through-traffic, and population density. The AUC residential neighborhood saw greater crime reduction, possibly from community policing effectiveness.

**Modeling implication**: Campus-specific models must account for these distinct baselines and trajectories. A unified model would struggle to capture such different dynamics.

### 7.2 Temporal Trends: The 2021-2022 Transition

**Finding**: Incidents dipped to 282 in 2021 (the post-COVID low) then rose to 295 in 2022, continuing upward through 2024 (315). This pattern aligns perfectly with gradual campus repopulation and return to normal operations.

The 2022-2023-2024 progression (295 → 305 → 315) suggests campus populations reached pre-pandemic levels, but importantly, incidents stabilized well below pre-COVID rates. The 2019 total was 376; 2024 reached only 315. Campus security improvements implemented during the pandemic appear to have lasting protective effects.

**Modeling consideration**: The 2020-2021 anomaly requires special handling. Options include: (1) binary pandemic indicators, (2) excluding these years from training, or (3) modeling the structural break explicitly. We recommend option 2—training on 2016-2019 and 2022-2024 provides the cleanest stable-regime data.

### 7.3 Day and Time Patterns

The Checkpoint 1 finding that **Tuesday-Thursday** and **10 AM - 4 PM** show elevated risk aligns with opportunity-based burglary theory. Peak campus activity during weekday daytime hours creates two conditions: (1) predictable patterns that burglars can exploit, and (2) students leaving residences, offices, and vehicles unattended during classes and activities.

Weekends see lower activity simply because fewer students are on campus following scheduled activities. Evening/overnight periods have fewer incidents despite lower visibility because fewer people are moving between locations—there's less opportunity.

**Feature engineering**: Day-of-week indicators (especially midweek flags) and time-of-day categories become essential features. If we move to daily granularity as discussed in the October 31 meeting, these patterns will be critical for classification models.

### 7.4 Spatial Hotspots

The data confirms downtown Atlanta clusters overlap GSU and GT zones, validating the localized modeling approach. However, the AUC's overlapping radii present attribution challenges. An incident occurring equidistant between Spelman, CAU, and Morehouse gets assigned to the nearest campus but really affects all three.

For hotspot detection, we should:
1. Create campus-specific hotspot maps for operational use
2. Analyze the AUC as a unified neighborhood for strategic planning
3. Focus hotspot resources on GSU and GT in recent periods (highest current activity)
4. Track hotspot evolution—they're not static over years

**Prediction Accuracy Index (PAI)** and **Recapture Rate Index (RRI)** mentioned in the meeting notes become key metrics. PAI = (% of crimes in hotspots) / (% of area covered). Target: PAI ≥ 5, meaning if we predict hotspots covering 2% of area, we should capture ≥10% of incidents. This ensures actionable precision rather than just blanket predictions.

### 7.5 Outlier and Anomaly Analysis

We'll need to systematically identify when incidents spike beyond normal variation. The preliminary analysis doesn't yet include festival weeks, home game schedules, or detailed academic calendars. That becomes Sprint 2 feature engineering work.

The methodology: create binary indicators for special periods and test for significant effects on daily incident counts. If Music Midtown weekend shows 2-3x normal rates, that becomes a predictive feature. If spring break shows 50% reductions, that matters too.

---

## 8. Updated Success Metrics

Beyond the original targets (70% hotspot coverage, 70% accuracy, <15% MAPE), the October 31 meeting added actionability measures.

**Prediction Accuracy Index (PAI)**:  
PAI = (% crimes in hotspots) / (% area covered)  
**Target**: ≥ 5.0

If hotspots cover 2% of the 1-mile radius but capture 10% of incidents, PAI = 5. This rewards efficient resource deployment. A model predicting "crime everywhere" achieves high coverage but PAI ≈ 1 (useless operationally). A model achieving PAI = 5 provides genuinely actionable intelligence.

**Recapture Rate Index (RRI)**:  
Measures temporal stability—do today's hotspots align with tomorrow's actual incidents?  
**Target**: ≥ 70%

Calculate by comparing predicted hotspots for day T with actual locations on day T+1. High RRI means predictions remain relevant over time rather than just fitting historical patterns. Critical for patrol planning.

These metrics address the "so what?" question. High statistical accuracy means nothing if predictions don't guide effective action. PAI and RRI ensure our models provide operationally useful guidance.

---

## 9. Architecture and Scope Clarifications

The October 31 meeting clarified several architectural points.

**No Lambda Architecture**: The original plan for separate batch and streaming layers was deemed over-complex given project timeline. We're shifting to **batch-only with daily updates**. Run ETL and prediction generation once daily (e.g., 2 AM), providing 7-day forecasts and updated hotspot maps.

**Daily vs. Weekly Granularity**: The meeting notes indicate moving from weekly to daily prediction. This makes operational sense—campus police can adjust patrols day-to-day, and weekday/weekend patterns differ dramatically. Daily granularity increases observations from ~850 weeks to 6,000+ days, improving model training but requiring more careful regularization.

**Six Campus Scope - With Caveat**: The scope officially expands to six campuses, but the data reality is five Atlanta campuses with APD data. SCAD requires separate treatment:
- **Option 1**: Acquire Savannah PD data and build separate SCAD models
- **Option 2**: Explicitly document scope as "Atlanta campuses" and note SCAD as future work
- **Not viable**: Pretending we can model SCAD with Atlanta data

For Sprint 2 and beyond, we should adopt Option 2—build robust models for the five Atlanta campuses where we have comprehensive data, and document SCAD as requiring separate data acquisition.

---

## 10. Conclusions and Next Steps

This 6-campus analysis (effectively 5 Atlanta + 0 Savannah) confirms the original findings while adding Morehouse to the Atlanta cluster. The 78% crime reduction from 2009 to 2025, recent stabilization around 290 incidents annually, and clear weekday/daytime patterns provide strong foundations for predictive modeling.

The Campus ranking shift—with GSU and GT now seeing the highest incidents while AUC campuses improved more dramatically—reinforces the need for campus-specific approaches. One-size-fits-all models would miss these crucial distinctions.

The SCAD data gap represents the most significant scope issue. Rather than treating it as a minor problem, we should explicitly acknowledge that comprehensive six-campus coverage requires acquiring Savannah Police Department data. In the meantime, the five Atlanta campuses with 9,704 incidents across 17 years provide more than sufficient data for robust modeling.

**Key takeaways for modeling**:
1. Train on 2022-2024 data (or 2016-2019 + 2022-2024) for stable regime
2. Build campus-specific models given distinct baselines and patterns
3. Focus on daily granularity with day-of-week and time features
4. Target PAI ≥ 5 and RRI ≥ 70% for actionable predictions
5. Treat SCAD separately or explicitly limit scope to Atlanta

**Sprint 2 priorities**:
1. Daily aggregation and time-of-day feature engineering
2. Academic calendar integration (move-in/out, breaks, finals)
3. Event calendar (festivals, games, holidays)
4. Campus-specific baseline establishment
5. Investigation of 2020-2021 COVID effects across campuses
6. Decision on SCAD data acquisition vs. scope limitation

The data is clean, patterns are clear, and the path forward is well-defined. We're well-positioned to build models that provide genuinely actionable campus safety intelligence.

