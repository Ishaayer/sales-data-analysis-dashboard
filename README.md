# Sales Data Analysis & Visualization Dashboard

## About the Project

This project focuses on analyzing sales data using Python and presenting the results through visualizations and an interactive Streamlit dashboard.

It includes data cleaning, exploratory data analysis, sales performance analysis, and graphical representation of important business insights.

## Features

- Data cleaning and preprocessing using Pandas.
- Sales analysis and summary statistics.
- Employee performance analysis.
- Monthly sales trend analysis.
- Top employee identification.
- Monthly sales growth calculation.
- Department-wise sales comparison.
- Interactive dashboard using Streamlit.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

## Project Structure

```text
evening_project/
│
├── data/
│   ├── raw/
│   │   └── sales_data.csv
│   └── processed/
│       └── cleaned_sales.csv
│
├── output/
│   └── plots/
│       ├── dept_sales.png
│       ├── heatmap.png
│       └── monthly_tredn.png
│
├── src/
│   ├── analysis.py
│   ├── data_cleaning.py
│   └── visualization.py
│
├── main.py
├── streamlit_app.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Ishaayer/sales-data-analysis-dashboard.git
```

2. Navigate to the project directory:

```bash
cd sales-data-analysis-dashboard
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

First, run the main Python script to clean the data and generate the analysis outputs:

```bash
python main.py
```

Then launch the Streamlit dashboard:

```bash
streamlit run streamlit_app.py
```

The dashboard will open in your web browser.

## Project Outputs

The project generates visualizations for:

- Department-wise sales.
- Monthly sales trends.
- Department-wise monthly sales heatmap.

## Author

**Isha Ayer**

GitHub: [Ishaayer](https://github.com/Ishaayer)