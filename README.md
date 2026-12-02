# Automobile Sales during Recession and Non-Recession Periods

Coursework for CISC7204 Data Science and Data Visualization, Class B, Assignment 02 (Module 5 Final Project).

Author: MC642401 HUANG LINJIE

## Problem

XYZAutomotives wants to understand how its sales, advertising, pricing, and the wider economy behave during recessions compared with normal periods. The analysis answers a set of visual questions for 1980 to 2023: how average sales move over time, whether advertising tracks sales, which vehicle types lose the most, how GDP, consumer confidence, vehicle price, unemployment, and seasonality relate to sales, and where advertising money goes in a downturn.

## Data source and usage

The file data/automobile-sales.csv contains 2,112 monthly records and 15 columns covering 1980 to 2023, with five vehicle types: SuperMiniCar, SmallFamilyCar, MediumFamilyCar, ExecutiveCar, and Sports. Variables include year, month, a recession flag, consumer confidence, seasonality weight, price, advertising expenditure, competition, GDP, growth rate, unemployment rate, sales, vehicle type, and city.

This is the synthetic teaching dataset distributed with the IBM Skills Network lab for this module, used here for coursework. It contains no personal or restricted records. The notebook retains the original lab template and copyright notice; the completed plots, written interpretations, and dashboard are the student's own work.

## Methods

Part 1 uses pandas for grouping and aggregation, Matplotlib and Seaborn for visualisation, and folium is available for the optional map task.

- Line chart of mean automobile sales by year with recession years annotated.
- Line chart comparing sales and advertising expenditure in non-recession months.
- Seaborn bar charts of mean sales by recession status, and by vehicle type within each status.
- Subplots of GDP across recession and non-recession periods.
- Bubble plot of month against sales, sized by seasonality weight.
- Scatter plots of consumer confidence against sales, and vehicle price against sales, during recessions.
- Pie charts of advertising expenditure split by recession status and by vehicle type during recessions.
- Seaborn line plot of unemployment rate against sales for each vehicle type during recessions.

Part 2 is a Plotly Dash dashboard in dashboard/dashboard.py with a report-type dropdown, a year selector, and output panels for yearly and recession-period statistics.

## Key findings

Across the full period, mean monthly sales are 3,680 in non-recession months and 1,382 in recession months, so a downturn is associated with roughly a 62 percent drop. Executive cars and sports cars fall furthest, while supermini cars hold up best.

Advertising is not counter-cyclical. Non-recession months account for about 5.03 million in total advertising expenditure against 1.05 million in recession months. Within recessions, spending concentrates on the cheaper segments: supermini, small family, and medium family cars together take about 72 percent of the reduced budget, while executive and sports cars receive the least.

During recessions, higher consumer confidence coincides with higher sales and higher vehicle prices coincide with lower sales. Sales decline as unemployment rises, with the steepest drops once unemployment passes about three percent. GDP is lower and more volatile in recessions, and seasonality lifts sales in April and December rather than shifting the annual total.

## Limitation

The dataset is synthetic and already aggregated by month and vehicle type, so the patterns are illustrative teaching examples rather than measured market behaviour. Every claim here is descriptive: no model separates the effect of recessions from price, confidence, and unemployment acting together, and the visual comparisons use unweighted means across months.

## Repository structure

```
assignment-02-automobile-sales/
├── README.md
├── automobile_sales_visualisation.ipynb
├── data/
│   └── automobile-sales.csv
├── dashboard/
│   └── dashboard.py
└── figures/
    ├── Lab01_01_Automobile_Sales_Data_Preparation.png
    ├── Lab01_02_Line_Automobile_Sales_During_Recession.png
    ├── Lab01_03_Line_Non_Recession_Sales_and_Advertising.png
    ├── Lab01_04_Bar_Recession_Vehicle_Type_Sales.png
    ├── Lab01_05_Subplots_GDP_Recession_Comparison.png
    ├── Lab01_06_Bubble_Seasonality_Impact_on_Automobile_Sales.png
    ├── Lab01_07_Scatter_Consumer_Confidence_and_Vehicle_Price_Sales.png
    ├── Lab01_08_Pie_Advertising_Expenditure_Analysis.png
    └── Lab01_09_Line_Unemployment_Vehicle_Type_Sales.png
```

## How to run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pandas numpy matplotlib seaborn jupyter
jupyter notebook automobile_sales_visualisation.ipynb
```

The notebook downloads the CSV from the lab URL in its import cell. The archived copy in data/ is provided so the plots can be reproduced without that request; point the read_csv call at data/automobile-sales.csv to use it.

For the dashboard:

```bash
python -m pip install pandas plotly dash
cd dashboard
python dashboard.py
```

Then open the local address printed in the terminal. The script expects automobile-sales.csv in the working directory, so copy it into dashboard/ or adjust the path.
