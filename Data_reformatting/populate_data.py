import pandas as pd
import os
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class Populate_Data:

    def __init__(self):
        self.path = Path(os.path.dirname(os.path.realpath(__file__)))

    def populate(self, year_raw_data, dict_process_data):

        path_master = self.path
        path_data = str(path_master.parent) + "\\Data"

        # Iterate through the dictionary
        for iso3 in dict_process_data.keys():
            df_data_temp = dict_process_data[iso3].copy()

            folder = path_data + "\\" + iso3
            # Check whether the specified path exists or not
            isExist = os.path.exists(folder)
            if not isExist:
                # Create a new directory because it does not exist
                os.makedirs(folder)

            # Save the data into the folder
            print(f"Saving data for {iso3}")
            if iso3 == "nonOECD":
                name_iso = iso3
            else:
                name_iso = iso3.lower()
            file_name = f"IEA_WEB_{year_raw_data}_{name_iso}.csv"
            df_data_temp.to_csv(folder + "\\" + file_name, index=False)







