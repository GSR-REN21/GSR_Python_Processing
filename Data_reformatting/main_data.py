import pandas as pd
import os
from pathlib import Path
from datetime import datetime
import warnings

from process_raw_data import Process_Raw_Data
from populate_data import Populate_Data

warnings.filterwarnings('ignore')

if __name__ == "__main__":
    start_time = datetime.now()
    print(" ------------------   RENWeB   --------------------")
    print(" ------------ World Energy Balances ---------------")
    print(" ------------ Processing Input Data ---------------")
    print(" --------------       REN21        ----------------")
    print(f"Starting time        : {start_time}")

    # Variables
    year_raw_data = 2024
    # l_files = ["other_non_OECD_Africa.csv",
    #            "OECD_Europe.csv",
    #            "OECD_Asia_Oceania.csv",
    #            "OECD_Americas.csv",
    #            "non_OECD_Middle_East.csv",
    #            "non_OECD_Europe_Eurasia.csv",
    #            "non_OECD_Asia_Oceania.csv",
    #            "non_OECD_Americas.csv",
    #            "non_OECD_Africa.csv",
    #            "EU_G.csv"]

    l_files = ["OECD_Europe.csv",
               "OECD_Asia_Oceania.csv",
               "OECD_Americas.csv",
               "non_OECD_Europe_Eurasia.csv",
               "non_OECD_Asia_Oceania.csv",
               "non_OECD_Americas.csv",
               "non_OECD_Africa.csv",
               "EU_G.csv"]

    # Objects
    print(f"Processing year      : {year_raw_data}")
    print("---------------------------------------------------")
    print("Processing raw data...")
    obj_process_raw_data = Process_Raw_Data()
    # Process new format
    df_countries_names_iso = obj_process_raw_data.read_countries_RENWeB()
    print("---------------------------------------------------")
    print("Reformatting data for RENWeB...")
    dict_process_data = obj_process_raw_data.process(year_raw_data, l_files, df_countries_names_iso)
    print("---------------------------------------------------")
    print("Populating data...")
    obj_populate_data = Populate_Data()
    obj_populate_data.populate(year_raw_data, dict_process_data)
    print("---------------------------------------------------")
    print(f"Success...")
    print("---------------------------------------------------")
    end_time = datetime.now()
    print(f"Time finished        : {end_time}")
    print('Duration             : {}'.format(end_time - start_time))


