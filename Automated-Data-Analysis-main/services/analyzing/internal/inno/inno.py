import os
import re
import pandas as pd
from openpyxl import load_workbook
from openpyxl.drawing.image import Image
from matplotlib import pyplot as plt
import multiprocessing as mp
from services.profiling import InnoProfiler


def safe_filename(name: str) -> str:
    """Replace invalid filename characters with underscores."""
    return re.sub(r'[\\/*?:"<>|]', "_", name)


class InnoAnalyzer:

    def __init__(self, inno_data: InnoProfiler):
        self.profiler_data = inno_data


    def plot_numerical_column(self, column):
        """Plot histogram for a numerical column and save it safely."""
        safe_col = safe_filename(column)
        save_path = os.path.join(self.profiler_data.out_dir, f"{safe_col}_hist.png")

        plt.figure()
        self.profiler_data.data[column].plot.hist(bins=10)
        plt.axvline(self.profiler_data.data[column].mean(), color="red", label="Mean")
        plt.axvline(self.profiler_data.data[column].median(), color="green", label="Median")
        plt.xlabel(f"{column} - Data")
        plt.ylabel("Frequency")
        plt.legend()
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()

    def plot_categorical_column(self, column):
        """Plot bar chart for a categorical column and save it safely."""
        safe_col = safe_filename(column)
        save_path = os.path.join(self.profiler_data.out_dir, f"{safe_col}_bar.png")

        plt.figure()
        self.profiler_data.data[column].value_counts().plot.bar()
        plt.xlabel(f"{column} - Data")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()

    

    def analyze_numerical_columns(self):
        """Analyze numerical + categorical columns and embed plots in Excel."""

       
        workbook_path = os.path.join(self.profiler_data.out_dir, "DataAnalysis.xlsx")
        self.workbook = load_workbook(workbook_path)

        numerical_sheet = self.workbook["NumericalColumnStats"]
        categorical_sheet = self.workbook["CategoricalColumnStats"]

      
        if not self.profiler_data.numerical_columns:
            print("No numerical columns found — skipping numerical plots.")
        if not self.profiler_data.categorical_columns:
            print("No categorical columns found — skipping categorical plots.")

        
        if self.profiler_data.numerical_columns:
            with mp.Pool(processes=max(1, mp.cpu_count() - 1)) as pool:
                pool.map(self.plot_numerical_column, self.profiler_data.numerical_columns)

        if self.profiler_data.categorical_columns:
            with mp.Pool(processes=max(1, mp.cpu_count() - 1)) as pool:
                pool.map(self.plot_categorical_column, self.profiler_data.categorical_columns)

      
        i = 2
        for column in self.profiler_data.numerical_columns:
            safe_col = safe_filename(column)
            img_path = os.path.join(self.profiler_data.out_dir, f"{safe_col}_hist.png")
            if os.path.exists(img_path):
                numerical_sheet.add_image(Image(img_path), f'K{i}')
            i += 30

        i = 2
        for column in self.profiler_data.categorical_columns:
            safe_col = safe_filename(column)
            img_path = os.path.join(self.profiler_data.out_dir, f"{safe_col}_bar.png")
            if os.path.exists(img_path):
                categorical_sheet.add_image(Image(img_path), f'K{i}')
            i += 30

        self.workbook.save(workbook_path)

   

    def analyze(self):
        try:
          
            self.profiler_data.profile()
            self.analyze_numerical_columns()

        except Exception as e:
            print(f"Error during analysis: {e}")
