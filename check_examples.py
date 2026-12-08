from pathlib import Path

import numpy as np
import pandas as pd
from scipy.cluster.vq import kmeans2


ROOT = Path(__file__).parent


def check_sales():
    sales = pd.read_csv(ROOT / "sales.csv", parse_dates=["OrderDate"])
    assert sales["OrderID"].is_unique
    assert sales["Discount"].between(0, 1).all()
    totals = sales[["Sales", "Profit"]].sum()
    regions = sales.groupby("Region")["Sales"].sum()
    categories = sales.groupby("Category")["Sales"].sum()
    profit_by_month = sales.groupby(sales["OrderDate"].dt.to_period("M"))["Profit"].sum()
    assert totals.to_dict() == {"Sales": 4300, "Profit": 537}, totals.to_dict()
    assert regions.sum() == categories.sum() == totals["Sales"]
    assert profit_by_month.sum() == totals["Profit"]
    print(f"Total sales: {totals['Sales']}. Total profit: {totals['Profit']}.")
    print(f"Average discount: {sales['Discount'].mean():.2%}.")
    print("Region sales shares:", (regions / totals["Sales"]).round(4).to_dict())
    print("Category sales shares:", (categories / totals["Sales"]).round(4).to_dict())
    assert profit_by_month.to_list() == [148, 178, 211]
    print("Profit by month:", dict(zip(profit_by_month.index.astype(str), profit_by_month)))


def check_activity():
    activity = pd.read_csv(ROOT / "health_activity_data.csv")
    pressure = activity.pop("Blood_Pressure").str.extract(r"^(\d+)/(\d+)$")
    activity[["Systolic_BP", "Diastolic_BP"]] = pressure.astype(int)
    activity["Age_Group"] = pd.cut(
        activity["Age"], [17, 35, 55, np.inf], labels=["18–35", "36–55", "56+"],
    )
    activity["Alcohol_Group"] = pd.cut(
        activity["Alcohol_Consumption_per_Week"], [-1, 0, 3, 6, np.inf],
        labels=["0", "1–3", "4–6", "7+"],
    )
    assert activity["Age_Group"].notna().all() and activity["Alcohol_Group"].notna().all()
    assert activity.loc[activity["Age"].eq(35), "Age_Group"].iloc[0] == "18–35"
    assert activity.loc[activity["Age"].eq(56), "Age_Group"].iloc[0] == "56+"
    assert activity.loc[activity["Alcohol_Consumption_per_Week"].eq(0), "Alcohol_Group"].eq("0").all()

    features = ["BMI", "Daily_Steps", "Calories_Intake", "Hours_of_Sleep", "Heart_Rate", "Exercise_Hours_per_Week"]
    values = activity[features].to_numpy()
    scaled = (values - values.mean(axis=0)) / values.std(axis=0)
    initial_centers = scaled[[0, 4, 8, 12]]
    _, labels = kmeans2(scaled, initial_centers, minit="matrix", iter=30, missing="raise")
    activity["Cluster"] = labels + 1
    assert activity["Cluster"].nunique() == 4
    print("Average BMI by age group and gender:")
    print(activity.groupby(["Age_Group", "Gender"], observed=True)["BMI"].mean().round(2))
    print("Average heart rate and systolic pressure by smoking status:")
    print(activity.groupby("Smoker")[["Heart_Rate", "Systolic_BP"]].mean().round(2))
    print("Average heart rate and systolic pressure by alcohol group:")
    print(activity.groupby("Alcohol_Group", observed=True)[["Heart_Rate", "Systolic_BP"]].mean().round(2))
    print(f"Sleep and daily steps correlation: {activity['Hours_of_Sleep'].corr(activity['Daily_Steps']):.2f}")
    print("Four illustrative activity clusters:")
    print(activity.groupby("Cluster")[features].mean().round(2))


if __name__ == "__main__":
    check_sales()
    check_activity()
