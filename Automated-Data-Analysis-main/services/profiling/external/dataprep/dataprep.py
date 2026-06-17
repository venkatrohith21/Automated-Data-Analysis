# import pandas as pd
# import numpy as np
# import os

# from dataprep.clean import clean_dates, clean_headers, clean_mixed_types, clean_bool
# from dataprep.clean import clean_missing, clean_duplicates, clean_categories
# from dataprep.eda import create_report


# class DataprepProfiler:
#     def __init__(self, file_path: str,
#                  output_dir=r"C:\Users\HOME\Innomatics-448\DataAnalysis\assets\output"):

#         self.file_path = file_path
#         self.data = pd.read_csv(file_path)
#         self.output_dir = output_dir
#         os.makedirs(self.output_dir, exist_ok=True)

#         self.numeric_columns = []
#         self.categorical_columns = []
#         self.datetime_columns = []
#         self.boolean_columns = []

  
#     def detect_column_types(self):
#         df = self.data

#         for col in df.columns:

#             if pd.api.types.is_numeric_dtype(df[col]):
#                 self.numeric_columns.append(col)

#             elif pd.api.types.is_bool_dtype(df[col]):
#                 self.boolean_columns.append(col)

#             elif pd.api.types.is_datetime64_any_dtype(df[col]):
#                 self.datetime_columns.append(col)

#             elif pd.api.types.is_string_dtype(df[col]):
#                 self.categorical_columns.append(col)

#             else:
#                 self.categorical_columns.append(col)

#         print("\n=== Column Type Detection ===")
#         print("Numeric:", self.numeric_columns)
#         print("Categorical:", self.categorical_columns)
#         print("Datetime:", self.datetime_columns)
#         print("Boolean:", self.boolean_columns)

    
#     def clean_headers(self):
#         print("\n=== Cleaning Headers ===")
#         self.data = clean_headers(self.data)

#     def clean_mixed_types(self):
#         print("\n=== Fixing Mixed Types ===")
#         for col in self.data.columns:
#             self.data = clean_mixed_types(self.data, col)

#     def clean_missing(self):
#         print("\n=== Cleaning Missing Values ===")
#         self.data = clean_missing(self.data)

#     def clean_duplicates(self):
#         print("\n=== Removing Duplicates ===")
#         self.data = clean_duplicates(self.data)

#     def clean_bool_columns(self):
#         print("\n=== Cleaning Boolean Columns ===")
#         for col in self.boolean_columns:
#             self.data = clean_bool(self.data, col)

#     def clean_categories(self):
#         print("\n=== Cleaning Categorical Columns ===")
#         for col in self.categorical_columns:
#             self.data = clean_categories(self.data, col)

#     def clean_dates(self):
#         print("\n=== Cleaning Datetime Columns ===")
#         for col in self.datetime_columns:
#             self.data = clean_dates(self.data, col)

#     def generate_html_report(self, report_name="dataprep_report.html"):
#         print("\n=== Generating HTML EDA Report ===")

#         report = create_report(self.data)

#         full_path = os.path.join(self.output_dir, report_name)
#         report.save(full_path)

#         print(f"Report saved: {full_path}")


#     def prepare(self):


#         self.detect_column_types()
#         self.clean_headers()
#         self.clean_mixed_types()
#         self.clean_missing()
#         self.clean_duplicates()
#         self.clean_bool_columns()
#         self.clean_categories()
#         self.clean_dates()


#         return self.data
