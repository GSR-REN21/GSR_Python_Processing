# ////////////////////////////////
# -------Requiered Libraries------
# ////////////////////////////////
import pandas as pd
import numpy as np
import os
from pathlib import Path
from sys import exit
from CreateMemoFossils import CreateMemoFossils

# ////////////////////////////////
# ---------Import Classes---------
# ////////////////////////////////

mF = CreateMemoFossils()

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class DataManager:

    # Initialize with the current path
    def __init__(self):

        # Path for data
        p = Path(os.path.dirname(os.path.realpath(__file__)))
        TARGET_PATH = str(p.parent)  + "\\Data"
        
        # Path for user interface
        self.path = TARGET_PATH
        self.path_gui = str(p.parent) + "\\RENWeB.xlsm"
    
    # ////////////////////////////////
    # -----Read input parameters------
    # ////////////////////////////////
    
    def read_input_parameters(self):
        
        # Read input parameters
        try:
            sh = "Input_Parameters"
            df_input_parameters = pd.read_excel(self.path_gui, sheet_name = sh)
            # Remove unwanted data
            df_input_parameters.drop(df_input_parameters.columns[0], axis=1, inplace=True)
            # Select always the columns with data
            df_input_parameters = df_input_parameters[df_input_parameters.columns[0:2]]
            # Drop remaining nans
            df_input_parameters.dropna(inplace=True)
            
            return df_input_parameters
            
        except:
            print(f"Input Parameters excel file - tab:{sh} does not exist or is open")
            exit()
            
            
    # ///////////////////////////////////////
    # -----Read regional classification------
    # ///////////////////////////////////////
            
    def read_regional_clasification(self):
        
        # Read input parameters
        try:
            sh = "Regional_Data"
            df_regional_clasi = pd.read_excel(self.path_gui, sheet_name = sh)
            # Remove unwanted data
            df_regional_clasi.drop(df_regional_clasi.index[0], axis=0, inplace=True)
            df_regional_clasi.columns = df_regional_clasi.loc[1]
            df_regional_clasi.drop(df_regional_clasi.index[0], axis=0, inplace=True)
            df_regional_clasi.reset_index(drop=True, inplace=True)
            return df_regional_clasi
            
        except:
            print(f"Input Parameters excel file - tab:{sh} does not exist or is open")
            exit()        
            
            
    # ////////////////////////////////
    # -----Read projection------
    # ////////////////////////////////
            
    def read_projection(self):
        
        # Read input parameters
        try:
            sh = "Projection_n_1"
            df_data_projection = pd.read_excel(self.path_gui, sheet_name = sh)
            # Remove unwanted data
            df_data_projection.drop(df_data_projection.index[0], axis=0, inplace=True)
            df_data_projection.columns = df_data_projection.loc[1]
            df_data_projection.drop(df_data_projection.index[0], axis=0, inplace=True)
            df_data_projection.reset_index(drop=True, inplace=True)
            df_data_projection.set_index("Variable", inplace=True)
            l_columns = []
            for c in df_data_projection.columns:
                try:
                    n = int(c)
                except:
                    n = c
                l_columns.append(n)
            
            df_data_projection.columns = l_columns
            return df_data_projection
            
        except:
            print(f"Input Parameters excel file - tab:{sh} does not exist or is open")
            exit()        
            
    
    
    # ////////////////////////////////
    # -----Read Summary Metrics------
    # ////////////////////////////////
    
    def read_metrics(self):
    
        # Read selected metrics
        try:
            sh = "Summary_Metrics"
            df_metrics = pd.read_excel(self.path_gui, sheet_name = sh)
            
            # Remove unwanted data   
            df_metrics = df_metrics[df_metrics.columns[0:2]]
            df_metrics.dropna(inplace=True)
            df_metrics.columns = df_metrics.iloc[0]
            df_metrics.drop(1, inplace=True)
            df_metrics.reset_index(drop=True, inplace=True)
            return df_metrics
            
        except:
            print(f"Input Parameters excel file - tab:{sh} does not exist or is open")
            exit() 
    
  
    # ///////////////////////////////////////////////////
    # -----Read electricity for heat country level------
    # ///////////////////////////////////////////////////
    
    def read_electricity_heat_country(self):
        
        try:
            sh = "Electricity_Heat_Country"
            df_elec_heat_country = pd.read_excel(self.path_gui, sheet_name = sh)
            # Remove unwanted data
            df_elec_heat_country.drop(df_elec_heat_country.index[0], axis=0, inplace=True)
            df_elec_heat_country.columns = df_elec_heat_country.loc[1]
            df_elec_heat_country.drop(df_elec_heat_country.index[0], axis=0, inplace=True)
            df_elec_heat_country.reset_index(drop=True, inplace=True)
            l_columns = []
            for c in df_elec_heat_country.columns:
                try:
                    n = int(c)
                except:
                    n = c
                l_columns.append(n)
            df_elec_heat_country.columns = l_columns
            df_elec_heat_country.drop("Units", axis=1, inplace=True)
            
            return df_elec_heat_country
            
        except:
            print(f"Input Parameters excel file - tab:{sh} does not exist or is open")
            exit()     
        

    # ///////////////////////////////////////////////////
    # -----Read renewable electricity for heat world------
    # ///////////////////////////////////////////////////
    
    
    def read_electricity_heat_world(self):
        
        try:
            sh = "Electricity_Heat_World"
            df_elec_heat_world = pd.read_excel(self.path_gui, sheet_name = sh)
            # Remove unwanted data
            df_elec_heat_world.drop(df_elec_heat_world.index[0], axis=0, inplace=True)
            df_elec_heat_world.columns = df_elec_heat_world.loc[1]
            df_elec_heat_world.drop(df_elec_heat_world.index[0], axis=0, inplace=True)
            df_elec_heat_world.reset_index(drop=True, inplace=True)
            l_columns = []
            for c in df_elec_heat_world.columns:
                try:
                    n = int(c)
                    n = str(n)
                except:
                    n = c
                l_columns.append(n)
            df_elec_heat_world.columns = l_columns
            df_elec_heat_world.drop("Units", axis=1, inplace=True)
            df_elec_heat_world.set_index("Variable", inplace=True)
            
            return df_elec_heat_world
            
        except:
            print(f"Input Parameters excel file - tab:{sh} does not exist or is open")
            exit()     
    
    
    
    # ////////////////////////////////
    # ---Read CSV and Correct type----
    # ////////////////////////////////

    def import_data(self, country, country_code, year):

        try:
            country = country.title()    
            df = pd.read_csv(self.path + "\\" + country_code + "\\" + f"IEA_WEB_{year}_{country_code}.csv",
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
