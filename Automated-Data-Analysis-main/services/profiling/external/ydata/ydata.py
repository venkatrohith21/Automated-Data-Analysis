import ydata_profiling as yp
import pandas as pd
import os


class YdataProfiler:
    def __init__(self, file_path: str,
                 output_dir=r"C:\Users\HOME\Innomatics-448\DataAnalysis\assets\output"):

        self.data = pd.read_csv(file_path)
        self.output_dir = output_dir

        os.makedirs(self.output_dir, exist_ok=True)

        self.categorical_columns = []
        self.numeric_columns = []
        self.datetime_columns = []
        self.boolean_columns = []


    def analyze(self, save_html=True, report_name="ydata_report.html"):
        profile = yp.ProfileReport(self.data, explorative=True)
        self.report = profile.get_description()

        if save_html:
            report_path = os.path.join(self.output_dir, report_name)
            profile.to_file(report_path)
            print(f"\nHTML report saved to: {report_path}\n")

        variables = self.report.variables  
        
        # TUD0-
        for col_name, col_info in variables.items():
            col_type = col_info["type"]

            if col_type == "Categorical":
                self.categorical_columns.append(col_name)

            elif col_type == "Numeric":
                self.numeric_columns.append(col_name)

            elif col_type == "DateTime":
                self.datetime_columns.append(col_name)

            elif col_type == "Boolean":
                self.boolean_columns.append(col_name)

        
        self.basic_details = self.report.table
        print("No of rows:", self.basic_details["n"])
        print("No of columns:", self.basic_details["n_var"])
        print("Missing cells:", self.basic_details["n_cells_missing"])
        print("Duplicate rows:", self.basic_details["n_duplicates"])
        print("Dataset Memory Size (MB):", round(self.basic_details["memory_size"] / (1024**2), 3))
        
        print("\nColumn Categorization:")
        print("Categorical Columns:", self.categorical_columns)
        print("Numeric Columns:", self.numeric_columns)
        print("Datetime Columns:", self.datetime_columns)
        print("Boolean Columns:", self.boolean_columns)

        # TUDO
        print("\nMissing Values per Column:")
        missing_vals = self.data.isna().sum()
        print(missing_vals)
        
        if len(self.numeric_columns) > 0:
            print("\nCorrelation Matrix (Numeric Columns):")
            print(self.data[self.numeric_columns].corr())

        
        if len(self.numeric_columns) > 0:
            print("\nNumeric Columns Summary:")
            print(self.data[self.numeric_columns].describe())

        
        if len(self.categorical_columns) > 0:
            print("\nCategorical Columns Top Value Counts:")
            for col in self.categorical_columns:
                print(f"\n--- {col} ---")
                print(self.data[col].value_counts().head(10))

        print("\nAnalysis Completed.")
