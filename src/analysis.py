import pandas as pd


def dept_performance(df):
    return df.groupby("Dept")["Sales"].sum()


def top_employees(df):
    return df.groupby("Name")["Sales"].sum().sort_values(ascending=False)


def monthly_trend(df):
    return df.groupby("Month")["Sales"].sum()


def correlation(df):
    return df.corr(numeric_only=True)


def total_sales(df):
    return df["Sales"].sum()


def average_sales(df):
    return df["Sales"].mean()


def highest_sales(df):
    return df["Sales"].max()


def lowest_sales(df):
    return df["Sales"].min()


def bottom_employees(df):
    return df.groupby("Name")["Sales"].sum().sort_values().head(5)


def department_month_heatmap(df):
    return pd.pivot_table(
        df, values="Sales", index="Dept", columns="Month", aggfunc="sum"
    )


def monthly_sales(df):
    return df.groupby("Month")["Sales"].sum()


def monthly_growth(df):
    monthly = monthly_sales(df)
    return monthly.pct_change() * 100


def generate_insight(df):
    top_emp = df.groupby("Name")["Sales"].sum().idxmax()
    top_dept = df.groupby("Dept")["Sales"].sum().idxmax()
    best_month = df.groupby("Month")["Sales"].sum().idxmax()

    return {
        "Top Employee": top_emp,
        "Top Departments": top_dept,
        "Best Month": best_month,
    }