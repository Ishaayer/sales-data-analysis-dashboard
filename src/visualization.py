import seaborn as sns
import matplotlib.pyplot as plt
def plot_dept_sales(df):
    sns.barplot(x="Dept",y="Sales",data=df)
    plt.title("Department Sales")
    plt.savefig("output/plots/dept_sales.png")
    plt.clf()

def plot_monthly_trend(df):
    sns.lineplot(x="Month",y="Sales",data=df)
    plt.title("Monthly Sales Trend")
    plt.savefig("output/plots/monthly_tredn.png")
    plt.clf()

def plot_heatmap(df):
    sns.heatmap(df.corr(numeric_only=True), annot=True)
    plt.title("Correlation trend")
    plt.savefig("output/plots/heatmap.png")
    plt.clf()
 