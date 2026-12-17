from src.data_cleaning import load_data, clean_data, save_clean_data
from src.analysis import (
    dept_performance,
    top_employees,
    bottom_employees,
    monthly_growth,
    generate_insight,
)
from src.visualization import plot_dept_sales, plot_monthly_trend, plot_heatmap

df = load_data("data/raw/sales_data.csv")

df = clean_data(df)
save_clean_data(df, "data/processed/cleaned_sales.csv")

print("Department Performance")
print(dept_performance(df))

print("\nTop Employee")
print(top_employees(df))

print("\nBottom Employees")
print(bottom_employees(df))

print("\nMonthly Growth")
print(monthly_growth(df))

print("\nBusiness insight")
print(generate_insight(df))

plot_heatmap(df)
plot_monthly_trend(df)
plot_dept_sales(df)

print("\nProgram Executed...")