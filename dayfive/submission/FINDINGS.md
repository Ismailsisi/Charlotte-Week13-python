# Student: Ismail Aliyu Umar

# Repository PR URL:[Paste your GitHub Pull Request URL]

# synthetic_well_daily.csv (fictional data – not actual wells)

# Observation 1

From the Oil Production Trend chart, I noticed that oil production generally dropped in both wells between September 1 and October 11, 2026. WELL-NORTH started at around 800 barrels per day and dropped to about 580 barrels per day. WELL-SOUTH also decreased from around 580 to 425 barrels per day. I also noticed a sharp drop in WELL-SOUTH production around September 30 to October 2.

# Observation 2

Looking at the Pressure Trend chart, I noticed that pressure decreased in both wells over the same period. WELL-NORTH went from approximately 3,300 psi to 2,970 psi, while WELL-SOUTH decreased from approximately 2,900 psi to 2,540 psi.

# Limitation

The dataset contains fictional data, so the dashboard cannot tell us exactly what is happening in real oil wells. It only helps us practise analysing and visualising well performance. We also cannot use the dashboard to determine the actual reasons behind changes in production, pressure or downtime. The downtime hours are simulated and should not be treated as validated NPT classifications because they have not been confirmed with actual operational records.

# Explain my code

I worked on the `load\\\_and\\\_clean()` and `make\\\_dashboard()` functions.

The `load_and_clean()` function loads the dataset and checks that the required columns are available. This helps make sure the dataset has the information needed before analysis.

The `make\\\_dashboard()` function creates the charts. I arranged them in a 2-by-2 layout so that I could view oil production, pressure, downtime and the correlation heatmap together. This makes it easier to compare the different measurements.


#Reproduce

*Command run:

 ```bash

(python code/assessment\\\_starter.py --input data/synthetic\\\_well\\\_daily.csv --output-dir outputs)

*Output files created: `outputs/well_health_dashboard.png`

`outputs/well_health_dashboard.pdf`