from utils import FileUtils
import pandas as pd
import numpy as np
from scipy.stats.mstats import gmean
import os
import math
from scipy.stats import (
    poisson,
    skew,
    kurtosis
)
class InnoProfiler:

    def __init__(self, file_path: str, out_dir=None):
        self.file_path = file_path
        self.data = pd.DataFrame()  # Initialize empty
        self.numerical_columns = []
        self.categorical_columns = []
        self.datetime_columns = []
        self.out_dir = out_dir or r"C:\Users\HOME\Innomatics-448\DataAnalysis\assets\output"

    def get_data(self):
        """Load dataset into memory."""
        if FileUtils.is_file_exist(self.file_path):
            self.data = FileUtils.read_data(self.file_path)
        else:
            raise FileNotFoundError(f"File not found: {self.file_path}")
        return self.data

    def identify_columns(self):
        """Identify numerical, categorical, and datetime columns."""
        self.numerical_columns = self.data.select_dtypes(include=['int64', 'float64']).columns.tolist()
        self.categorical_columns = self.data.select_dtypes(include=['object', 'category']).columns.tolist()
        self.get_datetime_columns()

    def get_basic_details(self):
        print(f"No of Rows: {self.data.shape[0]}")
        print(f"No of Columns: {self.data.shape[1]}")

        self.identify_columns()

        print("Numerical Columns:", self.numerical_columns)
        print("Categorical Columns:", self.categorical_columns)
        print("Datetime Columns:", self.datetime_columns)
        print("Sample Data:")
        print(self.data.head(5).to_markdown())

        self.basic_stats = {
            "No of Rows": self.data.shape[0],
            "No of Columns": self.data.shape[1],
            "No of Numerical Columns": len(self.numerical_columns),
            "No of Categorical Columns": len(self.categorical_columns),
            "No of Missing Rows": (self.data.isna().sum(axis=1) != 0).sum(),
            "No of Missing Columns": (self.data.T.isna().sum(axis=1) != 0).sum(),
            "No of Duplicate Rows": self.data.duplicated().sum(),
            "No of Duplicate Columns": self.data.T.duplicated().sum()
        }

        self.basic_stats_df = pd.DataFrame(self.basic_stats, index=["#"]).T
    
    def factorial(self,x):
        n=1 
        for i in range(2,x+1):
            n*=i
        return n
    def find_poisson_pmf(self,x,lambda_):
        return math.exp(x)*(lambda_**x/self.factorial(x))
    
    def get_poission_dist_analysis(self,column):
        real_time_values = self.data[column].fillna(self.data[column].mean()).unique()
        lambda_ = real_time_values.mean()
        theor_values = poisson.rvs(lambda_,size=len(real_time_values))
        # real_time_values_pmfs = []
        # real_time_values_cdfs = []
        # can be optimized using map and lambda
        # map(lambda x:find_poission_pmf,real_time_values)
        # for value in real_time_values:
        #     real_time_values_pmfs.append(poisson.pmf(value,lambda_))
        #     real_time_values_cdfs.append(poisson.cdf(value,lambda_))
        # We can use numpy vectorization
        self.numerical_columns_stats[column]["poisson_lambda"] = lambda_
        self.numerical_columns_stats[column]["real_time_values_pmfs"] = poisson.pmf(real_time_values,lambda_)
        self.numerical_columns_stats[column]["real_time_values_cdfs"] = poisson.cdf(real_time_values,lambda_)
        # theor_values_pmfs = []
        # theor_values_cdfs = []
        # for value in theor_values:
        #     theor_values_pmfs.append(poisson.pmf(value,lambda_))
        #     theor_values_cdfs.append(poisson.cdf(value,lambda_))
        self.numerical_columns_stats[column]["theor_values_poisson_pmfs"] = poisson.pmf(theor_values,lambda_)
        self.numerical_columns_stats[column]["theor_values_cdfs"] = poisson.cdf(theor_values,lambda_)
        self.numerical_columns_stats[column]["real_time_values_mean"] = real_time_values.mean()
        self.numerical_columns_stats[column]["real_time_values_std"] = real_time_values.std()
        self.numerical_columns_stats[column]["real_time_values_skew"] = skew(real_time_values)
        self.numerical_columns_stats[column]["real_time_values_kurtosis"] = kurtosis(real_time_values)

        self.numerical_columns_stats[column]["theor_values_mean"] = theor_values.mean()
        self.numerical_columns_stats[column]["theor_values_std"] = theor_values.std()
        self.numerical_columns_stats[column]["theor_values_skew"] = skew(theor_values)
        self.numerical_columns_stats[column]["theor_values_kurtosis"] = kurtosis(theor_values)


             
    def get_numerical_analysis(self):
        self.numerical_columns_stats = {}
        for column in self.numerical_columns:
            self.numerical_columns_stats[column] = {}
            series = self.data[column]
            self.numerical_columns_stats[column]["Mean"] = round(series.mean(), 2)
            self.numerical_columns_stats[column]["Median"] = round(series.median(), 2)
            self.numerical_columns_stats[column]["GeoMean"] = round(gmean(series[series > 0]), 2)
            self.numerical_columns_stats[column]["Std"] = round(series.std(), 2)
            self.numerical_columns_stats[column]["Variance"] = round(series.var(), 2)
            self.numerical_columns_stats[column]["Min"] = round(series.min())
            self.numerical_columns_stats[column]["Max"] = round(series.max())
            self.numerical_columns_stats[column]["Range"] = self.numerical_columns_stats[column]["Max"] - self.numerical_columns_stats[column]["Min"]
            self.numerical_columns_stats[column]["25%"] = series.quantile(0.25)
            self.numerical_columns_stats[column]["50%"] = series.quantile(0.5)
            self.numerical_columns_stats[column]["75%"] = series.quantile(0.75)

        self.numerical_stats_df = pd.DataFrame(self.numerical_columns_stats)
        print("Numerical Column Stats:")
        print(self.numerical_stats_df.to_markdown())

    def get_categorical_analysis(self):
        self.categorical_columns_stats = {}
        for column in self.categorical_columns:
            series = self.data[column]
            self.categorical_columns_stats[column] = {
                "Mode": series.mode().values[0],
                "Cardinality": series.nunique()
            }
        self.categorical_stats_df = pd.DataFrame(self.categorical_columns_stats)
        print("Categorical Column Stats:")
        print(self.categorical_stats_df.to_markdown())

    def get_datetime_columns(self):
        self.datetime_columns = []
        for col in self.data.columns:
            if col in self.numerical_columns or col in self.categorical_columns:
                continue
            try:
                # Use first 5 non-null values
                sample = self.data[col].dropna().head(5)
                if not sample.empty:
                    pd.to_datetime(sample, errors='raise', infer_datetime_format=True)
                    self.datetime_columns.append(col)
            except:
                continue

    def analyze(self):
        """Run full profiling analysis."""
        self.get_basic_details()
        self.get_numerical_analysis()
        self.get_categorical_analysis()
        self.export_to_excel()
        self.generate_html_report()

    def export_to_excel(self):
        os.makedirs(self.out_dir, exist_ok=True)
        excel_path = os.path.join(self.out_dir, "DataAnalysis.xlsx")
        with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
            self.basic_stats_df.to_excel(writer, sheet_name="BasicStats")
            self.numerical_stats_df.T.to_excel(writer, sheet_name="NumericalColumnStats")
            self.categorical_stats_df.T.to_excel(writer, sheet_name="CategoricalColumnStats")
        print(f"✅ Excel report saved ✅")

    def generate_html_report(self):
        """Generates an HTML report and saves it."""
        os.makedirs(self.out_dir, exist_ok=True)
        html_path = os.path.join(self.out_dir, "DataAnalysis.html")
        html = f"""
        <html>
        <head>
            <title>Data Analysis Report</title>
            <style>
                body {{ font-family: Arial; margin: 20px; background: #f9f9f9; }}
                h1,h2 {{ color:#2C3E50; }}
                table {{ border-collapse: collapse; width:100%; margin-bottom:25px; }}
                th,td {{ border:1px solid #ccc; padding:8px; text-align:center; }}
                th {{ background-color:#f2f2f2; }}
            </style>
        </head>
        <body>
            <h1>Data Analysis Report</h1>
            <h2>Basic Details</h2>
            {self.basic_stats_df.to_html(classes='data', border=0)}
            <h2>Numerical Column Stats</h2>
            {self.numerical_stats_df.T.to_html(classes='data', border=0)}
            <h2>Categorical Column Stats</h2>
            {self.categorical_stats_df.T.to_html(classes='data', border=0)}
        </body>
        </html>
        """
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"✅ HTML report saved DataAnalysis.html view in output ✅")
        
    def profile(self):
        return {
            "basic": self.basic_stats_df,
            "numerical": self.numerical_stats_df,
            "categorical": self.categorical_stats_df
        }