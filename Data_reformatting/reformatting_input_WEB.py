import pandas as pd
import os
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class Data_Reformatting:

    def __init__(self):
        self.path = Path(os.path.dirname(os.path.realpath(__file__)))

    def read_template_data(self):

        path_flow_mapping = str(self.path) + "\\Mapping\\flow_mapping.csv"
        path_product_mapping = str(self.path) + "\\Mapping\\product_mapping.csv"
        path_old_structure = str(self.path) + "\\Mapping\\old_structure.csv"

        df_map_product = pd.read_csv(path_product_mapping)
        df_map_flow = pd.read_csv(path_flow_mapping)
        df_old = pd.read_csv(path_old_structure)

        return df_map_product, df_map_flow, df_old


    def reformat(self, df_new, df_map_product_original, df_map_flow_original, df_old_original):

        # Processing new data format
        df_new_temp = df_new.copy()
        df_map_product = df_map_product_original.copy()
        df_map_flow = df_map_flow_original.copy()
        df_old = df_old_original.copy()

        l_columns_drop = ["STRUCTURE",
                          "STRUCTURE_ID",
                          "STRUCTURE_NAME",
                          "ACTION",
                          "COUNTRY",
                          "Country/Region",
                          "ENERGY_BALANCE_FLOW",
                          "ENERGY_PRODUCT",
                          "FREQUENCY",
                          "Frequency",
                          "MEASURE",
                          "Balance measure",
                          "TIME_PERIOD",
                          "Time Period",
                          "Observation value",
                          "QUALIFIER",
                          "Qualifier",
                          "UNIT",
                          "Unit",
                          "CONF_STATUS",
                          "Confidential Status",
                          "DECIMALS",
                          "Decimals"]

        df_new_temp.drop(l_columns_drop, axis=1, inplace=True)

        # Convert mapping to dictionary
        mapping_product_dict = dict(zip(df_map_product["New_Format"], df_map_product["Old_Format"]))
        mapping_flow_dict = dict(zip(df_map_flow["New_Format"], df_map_flow["Old_Format"]))

        # Apply mapping
        df_new_temp["Product"] = df_new_temp["Product"].map(mapping_product_dict)
        df_new_temp["Flow"] = df_new_temp["Flow"].map(mapping_flow_dict)
        df_new_temp.rename(columns={'Flow': 'Flow type'}, inplace=True)

        # Extract relevant columns from old format
        old_columns = df_old.columns.tolist()

        # Pivot new data to match old format
        # pivot_df = df_new_temp.pivot_table(index=['Flow type'],columns='Product',values='OBS_VALUE',aggfunc='sum').reset_index()
        pivot_df = df_new_temp.pivot_table(index=['Flow type'], columns='Product', values='OBS_VALUE').reset_index()

        # Rename columns to match old format where possible
        column_mapping = {col: col for col in pivot_df.columns if col in old_columns}
        pivot_df.rename(columns=column_mapping, inplace=True)

        # Ensure all expected columns exist
        for col in old_columns:
            if col not in pivot_df.columns:
                pivot_df[col] = 100000  # Fill missing columns with zeros

        # Reorder columns to match old format
        pivot_df = pivot_df[old_columns]
        try:
            # Reorder index to match old format
            pivot_df.set_index("Flow type", inplace=True)
        except:
            print("hola")

        df_old.set_index("Flow type", inplace=True)
        pivot_df = pivot_df.reindex(df_old.index)
        pivot_df.reset_index(drop=False, inplace=True)

        return pivot_df

        # # Save the reformatted file
        # pivot_df.to_csv(f"IEA_WEB_{year}_wld.csv", index=False)