from services.profiling import InnoProfiler
import pandas as pd
import numpy as np
from scipy.stats.mstats import gmean

class InnoManipulator:

    def __init__(self, profiler: InnoProfiler):
        # Normalize attributes to support both internal and external profilers
        self.profiler = profiler
        self.data = profiler.data
        self.numerical_columns = getattr(profiler, 'numerical_columns', getattr(profiler, 'numeric_columns', []))
        self.categorical_columns = getattr(profiler, 'categorical_columns', [])
        self.datetime_columns = getattr(profiler, 'datetime_columns', [])

    def manipulate_numerical_column(self, column):
        print(f"[INFO] Missing values in numerical column '{column}' can be filled using:")
        print("1. Mean (Default)\n2. Median\n3. Geometric Mean")
        while True:
            try:
                choice = input("Choose 1/2/3 (Enter for default mean): ").strip()
                choice = int(choice) if choice else 1

                if choice == 1:
                    self.data[column].fillna(self.data[column].mean(), inplace=True)
                elif choice == 2:
                    self.data[column].fillna(self.data[column].median(), inplace=True)
                elif choice == 3:
                    self.data[column].fillna(gmean(self.data[column][self.data[column] > 0]), inplace=True)
                else:
                    self.data[column].fillna(self.data[column].mean(), inplace=True)
                break
            except Exception as e:
                print("[ERROR] Invalid choice!", e)

    def manipulate_categorical_column(self, column):
        print(f"[INFO] Missing values in categorical column '{column}' can be filled using Mode (Default)")
        while True:
            try:
                choice = input("Press Enter to use Mode: ").strip()
                self.data[column].fillna(self.data[column].mode()[0], inplace=True)
                break
            except Exception as e:
                print("[ERROR] Could not fill missing values!", e)

    def manipulate_datetime_columns(self):
        if not self.datetime_columns:
            return
        print(f"[INFO] Found datetime columns: {self.datetime_columns}")
        choice = input("Convert all to proper datetime? (Y/N): ").strip().lower()
        if choice == 'y':
            for col in self.datetime_columns:
                try:
                    self.data[col] = pd.to_datetime(self.data[col])
                    print(f"[SUCCESS] Converted '{col}' to datetime.")
                except Exception:
                    print(f"[WARN] Could not convert '{col}' to datetime.")

    def handle_duplicates(self):
        dup_count = self.data.duplicated().sum()
        if dup_count == 0:
            print("[INFO] No duplicate rows found.")
            return
        print(f"[WARN] Found {dup_count} duplicate rows.")
        print("1. Remove duplicates (Default)\n2. Keep duplicates")
        while True:
            try:
                choice = input("Choose 1/2 (Enter = 1): ").strip()
                choice = int(choice) if choice else 1
                if choice == 1:
                    before = len(self.data)
                    self.data.drop_duplicates(inplace=True)
                    after = len(self.data)
                    print(f"[SUCCESS] Removed {before - after} duplicates. Remaining rows: {after}")
                    break
                elif choice == 2:
                    print("[INFO] Keeping all duplicates as is.")
                    break
                else:
                    print("[ERROR] Only 1 or 2 allowed.")
            except Exception as e:
                print("[ERROR] Invalid input!", e)

    def manipulate(self):
        # Fill missing values
        for col in self.numerical_columns:
            if self.data[col].isna().sum():
                self.manipulate_numerical_column(col)
        for col in self.categorical_columns:
            if self.data[col].isna().sum():
                self.manipulate_categorical_column(col)
        
        # Handle datetime columns
        self.manipulate_datetime_columns()
        
        # Handle duplicates
        self.handle_duplicates()

# from services.profiling import InnoProfiler
# from scipy.stats.mstats import gmean
# from services.profiling.internal import inno

# import numpy as np
# import pandas as pd

# class InnoManipulator:
    
#     def __init__(self,inno_profiler : InnoProfiler):
#         self.inno_profiler = inno_profiler
    
#     def manipute_numerical_column(self,column):
#         print(f"[INFO] Missing values of the numerical column {column} can be filled using following")
#         print("1. Mean\n2.Median\3.Geomean")
#         status = True
#         while status:
#             try:
#                 choice = int(input("Please choose 1/2/3 (Press enter to default (mean))"))
#                 if choice == 1:
#                     self.inno_profiler.data[column].fillna(self.inno_profiler.data[column].mean(),inplace=True)
#                 elif choice == 2:
#                     self.inno_profiler.data[column].fillna(self.inno_profiler.data[column].median(),inplace=True)
#                 elif choice == 3:
#                     self.inno_profiler.data[column].fillna(gmean(self.inno_profiler.data[column].apply(lambda x:np.nan if x<=0 else x).dropna()))
#                 else:
#                     self.inno_profiler.data[column].fillna(self.inno_profiler.data[column].mean(),inplace=True)

#                 status = False

#             except Exception as e:
#                 print("Invalid choice!!")

#     def manipulate_categorical_column(self,column):
#         print(f"[INFO] Missing values of the categorical column {column} can be filled using following")
#         print("1. Mode (Default: Mode)")
#         status = True
#         while status:
#             try:
#                 choice = int(input("Please choose 1 (Press enter to default (mode))"))
#                 if choice == 1:
#                     self.inno_profiler.data[column].fillna(self.inno_profiler.data[column].mode(),inplace=True)
#                 else:
#                     self.inno_profiler.data[column].fillna(self.inno_profiler.data[column].mode(),inplace=True)

#                 status = False

#             except Exception as e:
#                 print("Invalid choice!!")

#     def manipulate(self):
#         for column in self.inno_profiler.numerical_columns + self.inno_profiler.categorical_columns:
#             missing_values = self.inno_profiler.data[column].isna().sum()
#             if missing_values:
#                 print(f"[WARN] Found a missing column {column} and no missing values are {missing_values}")
#                 if column in self.inno_profiler.numerical_columns:
#                     self.manipute_numerical_column(column)

#                 if column in self.inno_profiler.categorical_columns:
#                     self.manipulate_categorical_column(column)
#         self.manipulate_date_time()
#         # Write logic for finding duplicate rows and ask user either to discard or keep
    
#     def manipulate_date_time(self):
#         if self.inno_profiler.datetime_columns:
#             print(f"[INFO] -  Found datetime columns : {self.inno_profiler.datetime_columns}")
#             choice = input(f"Do you want me to typecast to datetime..?(Y/N)")
#             if choice.lower() == "y":
#                 for column in self.inno_profiler.datetime_columns:
#                     try:
#                         self.inno_profiler.data[column] = pd.to_datetime(self.inno_profiler.data[column])
#                         print(f"[INFO] - column {column} is converted to datetime")
#                     except Exception as e:
#                         print(f"[WARN] - Issue found while converting column {column} to datetime")
#         # Write logic for finding duplicate rows and ask user either to discard or keep
#         self.handle_duplicates()

#     def handle_duplicates(self):
#         df = self.inno_profiler.data
#         duplicate_count = df.duplicated().sum()

#         if duplicate_count > 0:
#             print(f"[WARN] Found {duplicate_count} duplicate rows in the dataset.")
#             print("Options:")
#             print("1. Discard duplicate rows (keep first occurrence)")
#             print("2. Keep duplicate rows (no change)")

#             while True:
#                 try:
#                     choice = input("Please choose 1/2 (Press Enter to default = 1): ").strip()
#                     choice = int(choice) if choice else 1

#                     if choice == 1:
#                         before_rows = len(df)
#                         df.drop_duplicates(inplace=True)
#                         after_rows = len(df)
#                         print(f"[SUCCESS] Removed {before_rows - after_rows} duplicate rows. Remaining rows: {after_rows}")
#                         break

#                     elif choice == 2:
#                         print("[INFO] Duplicates retained. No rows were removed.")
#                         break

#                     else:
#                         print("[ERROR] Invalid option. Please enter 1 or 2.")

#                 except Exception as e:
#                     print(f"Invalid input! Error: {e}")
#         else:
#             print("[INFO] No duplicate rows found in the dataset.")
            
#     def manipulate_date_time(self):
#         if not self.inno_profiler.datetime_columns:
#             return

#         print(f"[INFO] Found datetime columns: {self.inno_profiler.datetime_columns}")
#         choice = input("Convert all to proper datetime? (Y/N): ").strip()

#         if choice.lower() == "y":
#             for column in self.inno_profiler.datetime_columns:
#                 try:
#                     self.inno_profiler.data[column] = pd.to_datetime(
#                         self.inno_profiler.data[column])
#                     print(f"[SUCCESS] Converted '{column}' to datetime.")
#                 except Exception:
#                     print(f"[WARN] Could not convert column '{column}' to datetime.")
                    
                    
#     def handle_duplicates(self):
#         df = self.inno_profiler.data
#         duplicate_count = df.duplicated().sum()

#         if duplicate_count == 0:
#             print("[INFO] No duplicate rows found.")
#             return

#         print(f"[WARN] Found {duplicate_count} duplicate rows.")
#         print("1. Remove duplicates (Default)")
#         print("2. Keep duplicates")

#         while True:
#             try:
#                 choice = input("Choose 1/2 (Press Enter = 1): ").strip()
#                 choice = int(choice) if choice else 1

#                 if choice == 1:
#                     before = len(df)
#                     df.drop_duplicates(inplace=True)
#                     after = len(df)
#                     print(f"[SUCCESS] Removed {before - after} duplicates. Remaining rows: {after}")
#                     break

#                 elif choice == 2:
#                     print("[INFO] Keeping all duplicates as is.")
#                     break

#                 else:
#                     print("[ERROR] Invalid option. Only 1 or 2 allowed.")

#             except Exception as e:
#                 print("[ERROR] Invalid input!", e)