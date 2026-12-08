# Power BI Sales and Activity Analysis

The [POWER BI ASSIGNMENT (1).pbix](POWER%20BI%20ASSIGNMENT%20%281%29.pbix) contains ten assignment pages. Use the sample data and measures below to rebuild the sales visuals and reproduce the activity calculations.

## Build the sales report

1. In Power BI Desktop, import [sales.csv](sales.csv) as Sales. Set OrderDate to Date, Sales and Profit to decimal numbers, and Discount to a decimal number formatted as a percentage.
2. Add the formulas in [measures.dax](measures.dax) as separate measures. Format the three percentage measures and Average Discount as percentages.
3. Add the visuals below. To sort the trend across years, add a Month Start date column with DATE(YEAR(Sales[OrderDate]), MONTH(Sales[OrderDate]), 1) and sort the axis chronologically.

| Visual | Fields |
| --- | --- |
| KPI cards | Total Sales, Total Profit, Average Discount |
| Clustered bar | SubCategory and Total Sales |
| Regional donut | Region and Total Sales, with Region Sales % as a tooltip |
| Monthly line | Month Start and Total Profit |
| Waterfall | SubCategory and Total Profit |
| Slicer | Region |
| Category share table | Category and Category Sales % |

The full dataset totals 4,300 in sales and 537 in profit. Select South and confirm Tables shows a loss in the waterfall. Clear the slicer and check that the region and category shares each sum to 100% in their respective visuals.

## Reproduce the activity exercise

[health_activity_data.csv](health_activity_data.csv) contains 16 synthetic records for the activity exercise. The checker parses blood pressure, uses the age and consumption bins shown in the assignment, summarizes the groups and runs a four-cluster demonstration on standardized features. Cluster numbers are labels for the synthetic records.

~~~sh
python -m pip install -r requirements.txt
python check_examples.py
~~~

For the activity visuals in Power BI, import the CSV as Activity. In Power Query, split Blood_Pressure at the slash and rename the two outputs Systolic_BP and Diastolic_BP. Set both to whole number. Apply [activity_columns.dax](activity_columns.dax) to create the age and consumption labels. Use Daily_Steps and Hours_of_Sleep in a scatter chart, Age_Group and Gender with average BMI in a clustered chart, and Smoker or Alcohol_Group with average Heart_Rate and Systolic_BP in comparison charts.
