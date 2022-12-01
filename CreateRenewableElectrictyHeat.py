# -*- coding: utf-8 -*-
"""
Created on Sun May  8 15:56:37 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from os.path import exists
import sys
import numpy as np

class CreateRenewableElectrictyHeat:
            
    def build(self, start_year, stop_year, country, share_renew_elec, df_data):
        
        self.path = os.path.dirname(os.path.realpath(__file__)) + "\\IEA_2021_WEB_csv\\Additional_Data\\" + f"\\Electricity_Heat_Countries_{stop_year}.csv"
        self.start_year = start_year
        self.stop_year = stop_year
        self.country = country.title()
        self.share_renew_elec = share_renew_elec
        self.growth = 0.052
        self.share_elec_heat = 0.042      
        
        file_exists = exists(self.path)
        if not file_exists:
            print(f"The file specifying the info for Electricty for Heat in {self.stop_year} does not exist")
            sys.exit()
        else:
            df = pd.read_csv(self.path)
            if self.country == "World":
                renew_elec_heat_build = np.inf
            else:
                df = df[df["Country"] == self.country]
                if df.shape[0]==0:
                    elec_heat = ((11.8/100)*(df_data["Heat"]["Residential"] + df_data["Heat"]["Commercial and public services"]))/1000 # This value should be in PJ
                    renew_elec_heat_build = elec_heat*self.share_renew_elec
                    print(f"No information for Electricty for Heat for {self.country} - Calculation following with methodology")
                    # sys.exit()
                else:
                    renew_elec_heat_build = df.iloc[0,1]*self.share_renew_elec
                    
                    
            l = [renew_elec_heat_build]
            n_years = self.stop_year - self.start_year
            for i in range (1, n_years +1):
                d = l[i-1]*(1-self.growth)
                l.append(d)
        
            dict_data = {}
            i = 0
            for y in range(self.stop_year, self.start_year-1, -1):
                dict_data[str(y)] = [l[i]]
                i+=1
            
            df_data = pd.DataFrame.from_dict(dict_data)
            df_data["Variable"] = "Renewable electricity for heat - Buildings"
            df_data.set_index(["Variable"], inplace=True)
            
            return df_data
            
    def build_industry_buildings(self, country, df_renew_elec_heat_build, df, df_adj_series, df_raw, year):
        
        
        country = country.title()
        renew_elec_adj_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]["Electricity consumption"]
        industry_heat_demand = df["Heat"]["Industry"]
        renew_elec_industry = industry_heat_demand*self.share_elec_heat*renew_elec_adj_share/1000
        dict_indus = {str(year): [renew_elec_industry]}
        df_renew_elec_heat_indus = pd.DataFrame.from_dict(dict_indus)
        df_renew_elec_heat_indus["Variable"] = "Renewable electricity for heat - Industry"
        df_renew_elec_heat_indus.set_index(["Variable"], inplace=True)    
        df_renew_elec_heat_build_industry = pd.concat([df_renew_elec_heat_indus, df_renew_elec_heat_build]) 
        
        return df_renew_elec_heat_build_industry
        

    