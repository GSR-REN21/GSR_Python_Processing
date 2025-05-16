import pandas as pd
import os
from pathlib import Path
from datetime import datetime
from reformatting_input_WEB import Data_Reformatting
import warnings
warnings.filterwarnings('ignore')

class Process_Raw_Data:

    def __init__(self):
        self.path = Path(os.path.dirname(os.path.realpath(__file__)))

    def read_countries_RENWeB(self):

        # Path for GUI
        path_master = self.path
        path_gui = str(path_master.parent) + "\\RENWeB.xlsm"
        # Read data from the GUI
        sh = "Regional_Data"
        df_countries_names_iso = pd.read_excel(path_gui, sheet_name=sh, header = 2)
        df_countries_names_iso = df_countries_names_iso[["Country", "ISO3"]]
        df_countries_names_iso.dropna(inplace=True)

        return df_countries_names_iso

    def process(self, year_raw_data, l_files, df_countries_names_iso):

        # Create object for data reformatting
        obj_reformatting_web = Data_Reformatting()
        df_map_product, df_map_flow, df_old = obj_reformatting_web.read_template_data()

        # Define paths
        father_path = os.path.dirname(self.path) + "\\Raw_Data\\" + str(year_raw_data)
        # Define an empty dataframe to concatenate data
        df_raw_data = pd.DataFrame()
        for file in l_files:
            try:
                df_temp = pd.read_csv(father_path + f"\\{file}")
                df_raw_data = pd.concat([df_raw_data, df_temp], axis=0)
            except:
                print(f"Error - Missing file: {file}. Please check the file name or the folder of the file")

        # Process each country defined in the RENWeB

        dict_process_data = dict()
        for country in df_countries_names_iso["Country"]:
            # Get ISO3 code from the DataFrame
            iso3 = df_countries_names_iso[df_countries_names_iso["Country"] == country]["ISO3"].values[0]
            # Filter out the selected country
            df_raw_temp = df_raw_data[df_raw_data["Country/Region"] == country].copy()
            df_raw_temp.reset_index(drop=True, inplace=True)
            if df_raw_temp.empty:
                print(f"Missing country: {country}. Please check the country name")
            else:
                # Reformat the dataframe
                print("Processing country: " + country)
                df_process_data = obj_reformatting_web.reformat(df_raw_temp, df_map_product, df_map_flow, df_old)
                dict_process_data[iso3] = df_process_data

        return dict_process_data
