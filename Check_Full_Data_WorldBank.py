# -*- coding: utf-8 -*-
"""
Created on Mon Jun  5 19:08:46 2023

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Requiered Libraries------
# ////////////////////////////////
import pandas as pd
import numpy as np
import os



class Check_Full_Data_WorldBank:

    # Initialize with the current path
    def __init__(self):

        TARGET_PATH = os.path.dirname(os.path.realpath(__file__)) + "\\IEA_2021_WEB_csv\\Data"
        self.path = TARGET_PATH
        
    def check_full_data(self, country_name, df_econo_para_def, df_incomplete_countries):
        
        # Check whether the df has empty cells
        # Empty cells mean that the WB doesn't have all data from the country
        flag_nan = df_econo_para_def.isnull().values.any()

        if flag_nan:
            df_incomplete_countries.loc[country_name] = [country_name]
            
        return df_incomplete_countries
            
        
        
        
