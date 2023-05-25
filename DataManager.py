# ////////////////////////////////
# -------Requiered Libraries------
# ////////////////////////////////
import pandas as pd
import numpy as np
import os
# from Country import Country
from sys import exit
from CreateMemoFossils import CreateMemoFossils

# ////////////////////////////////
# ---------Import Classes---------
# ////////////////////////////////

# c = Country()
mF = CreateMemoFossils()

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class DataManager:

    # Initialize with the current path
    def __init__(self):

        TARGET_PATH = os.path.dirname(
            os.path.realpath(__file__)) + "\\IEA_2021_WEB_csv\\Data"
        self.path = TARGET_PATH

    # ////////////////////////////////
    # ---Read CSV and Correct type----
    # ////////////////////////////////

    def import_data(self, country, country_code, year):

        try:
            country = country.title()    
            df = pd.read_csv(self.path + "\\" + country_code + "\\" + f"IEA_2021_WEB_{year}_{country_code}.csv",
                             index_col=0,
                             skipinitialspace=True)

        except:
            print(f"No energy balance files found for {country}.")
            # exit()

        for column in df.columns:
            df[column] = df[column].apply(self.change_dtype)

        df = mF.create_memo_fossils(df)

        # Remove spaces in index
        index_array = df.index.values
        for i, e in enumerate(index_array):
            index_array[i] = e.strip()

        df = df.reset_index(drop=True)
        tmp = pd.DataFrame(index_array, columns=["FLOW"])
        df = pd.concat([df, tmp], axis=1)
        df.set_index("FLOW", inplace=True, drop=True)
        
        # Fill nan with 0's
        df = df.fillna(0)

        return df

    # ////////////////////////////////
    # --------Correct Df dtype--------
    # ////////////////////////////////

    def change_dtype(self, x):
        try:
            return float(x)
        except:
            return np.nan

    # ////////////////////////////////
    # ---------Attributes------------
    # ////////////////////////////////

    def get_attributes(self, dataframe):

        dataframe["year"] = dataframe["Balance"].apply(lambda x: x.year)
        dataframe["units"] = dataframe["Balance"].apply(lambda x: x.units)
        dataframe["tfec_total"] = dataframe["Balance"].apply(
            lambda x: x.tfec_total)
        dataframe["tfec_all_re"] = dataframe["Balance"].apply(
            lambda x: x.tfec_all_re)
        dataframe["tfec_modern_re"] = dataframe["Balance"].apply(
            lambda x: x.tfec_modern_re)
        dataframe["tfec_nuclear"] = dataframe["Balance"].apply(
            lambda x: x.tfec_nuclear)
        dataframe["share_all_re"] = dataframe["Balance"].apply(
            lambda x: x.share_all_re)
        dataframe["share_modern_re"] = dataframe["Balance"].apply(
            lambda x: x.share_modern_re)
        dataframe["share_fossils"] = dataframe["Balance"].apply(
            lambda x: x.share_fossils)
        dataframe["share_nuclear"] = dataframe["Balance"].apply(
            lambda x: x.share_nuclear)
        dataframe["tfec_elec_bio"] = dataframe["Balance"].apply(
            lambda x: x.tfec_elec_bio)
        dataframe["tfec_elec_hydro"] = dataframe["Balance"].apply(
            lambda x: x.tfec_elec_hydro)
        dataframe["tfec_elec_geo"] = dataframe["Balance"].apply(
            lambda x: x.tfec_elec_geo)
        dataframe["tfec_elec_ocean"] = dataframe["Balance"].apply(
            lambda x: x.tfec_elec_ocean)
        dataframe["tfec_elec_pv"] = dataframe["Balance"].apply(
            lambda x: x.tfec_elec_pv)
        dataframe["tfec_elec_wind"] = dataframe["Balance"].apply(
            lambda x: x.tfec_elec_wind)
        dataframe["country"] = dataframe["Balance"].apply(
            lambda x: x.country_name)
        dataframe["population"] = dataframe["Balance"].apply(
            lambda x: x.country_popu)
        dataframe["gdp"] = dataframe["Balance"].apply(lambda x: x.country_GDP)

        return dataframe
