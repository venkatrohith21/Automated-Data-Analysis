from services.profiling.external.ydata import YdataProfiler
# from services.profiling.external.dataprep import DataprepProfiler

class ExternalManager:
    def __init__(self, filepath):
        self.ydata_profiler = YdataProfiler(filepath)
        # self.dataprep_profiler = DataprepProfiler(filepath)