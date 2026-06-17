import argparse
import sys
import os

sys.path.append(r"C:\Users\HOME\Innomatics-448\DataAnalysis")

from utils import FileUtils
from services.profiling import ProfileManager
from services.analyzing import AnalyzeManager
from services.manipulation import ManipulateManager

def main(input_file: str):
    pm = ProfileManager(input_file)

    if pm.profiler.data.empty:
        print("Data is empty!")

    am = AnalyzeManager(pm.profiler)
    am.analyzer.analyze()

    mm = ManipulateManager(pm.profiler)
    mm.manipulator.manipulate()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Data Analysis")
    parser.add_argument(
        "--input_file",
        help="Please provide data file",
        default=r"C:\Users\HOME\Innomatics-448\DataAnalysis\assets\My_Uber_Drives_2016.csv"
    )
    args = parser.parse_args()
    main(args.input_file)
    
    