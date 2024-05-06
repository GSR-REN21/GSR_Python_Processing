# -*- coding: utf-8 -*-
"""
Created on Tue May  3 20:34:05 2022

@author: Nicolas Achury
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

class EndUse:
    
    def calculate(self, df, df_raw_series, adj_series, df_sector_disconnected_additional_data, df_heat_bio, year):
        
        self.data = df
        self.adj_series = adj_series[year]
        
  
        
        tfec_buildings = self.data["Total"]["Residential"] + self.data["Total"]["Commercial and public services"]
        tfec_industry = self.data["Total"]["Industry"]
        tfec_agriculture = self.data["Total"]["Agriculture/forestry"] + self.data["Total"]["Fishing"]
        tfec_transport = self.data["Total"]["Transport"]
        tfec = tfec_buildings + tfec_industry + tfec_agriculture + tfec_transport
              
        share_tfec_buildings = tfec_buildings/tfec
        share_tfec_industry = tfec_industry/tfec
        share_tfec_agriculture = tfec_agriculture/tfec
        share_tfec_transport = tfec_transport/tfec
        
        
        # //////// Builings //////////
        
        bio_heat_build = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy buildings']
        
        a = self.data["Electricity"]["Residential"]
        b = self.data["Electricity"]["Commercial and public services"]
        renew_elec_adj_share = self.adj_series['TFEC (TJ) - Electricity - Renewable']/df_raw_series[year]["Electricity consumption"]
        renew_elec_build = (a+b)*renew_elec_adj_share
        
        a = self.data["Solar thermal"]["Residential"]
        b = self.data["Solar thermal"]["Commercial and public services"] 
        solar_heat_build = (a+b)
        
        a = self.data["Geothermal"]["Residential"]
        b = self.data["Geothermal"]["Commercial and public services"] 
        geo_build = (a+b)
        
        a = self.data["Heat"]["Residential"]
        b = self.data["Heat"]["Commercial and public services"]
        renew_heat_prod_share = df_raw_series[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        renew_heat_build = (a+b)*renew_heat_prod_share
        
        renew_build = bio_heat_build + renew_elec_build + solar_heat_build + geo_build + renew_heat_build
        share_renew_build = renew_build/tfec_buildings
        
        
        # //////// Industry //////////
        
        bio_heat_industry = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture - Renewable direct ']
        
        a = self.data["Electricity"]["Industry"]
        # b = self.data["Electricity"]["Agriculture/forestry"]
        # c = self.data["Electricity"]["Fishing"]
        b = 0 
        c = 0
        renew_elec_industry = (a+b+c)*renew_elec_adj_share
        
        a = self.data["Solar thermal"]["Industry"]
        # b = self.data["Solar thermal"]["Agriculture/forestry"]
        # c = self.data["Solar thermal"]["Fishing"]
        b = 0 
        c = 0
        solar_heat_industry = (a+b+c)
        
        a = self.data["Geothermal"]["Industry"]
        # b = self.data["Geothermal"]["Agriculture/forestry"]
        # c = self.data["Geothermal"]["Fishing"]
        b = 0 
        c = 0
        geo_industry = (a+b+c)
        
        
        a = self.data["Heat"]["Industry"]
        # b = self.data["Heat"]["Agriculture/forestry"]
        # c = self.data["Heat"]["Fishing"]
        b = 0 
        c = 0
        renew_heat_industry = (a+b+c)*renew_heat_prod_share
        
        renew_industry = bio_heat_industry + renew_elec_industry + solar_heat_industry + geo_industry + renew_heat_industry
        share_renew_industry = renew_industry/tfec_industry
        
        
        # //////// Agriculture //////////
        
        # bio_heat_industry = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture - Renewable direct ']
        
        bio_heat_agri = df_heat_bio[year]['Agriculture (TJ) - Total renewable direct use'] + df_heat_bio[year]['Fishing (TJ) - Total renewable direct use']
        
        a = 0
        b = self.data["Electricity"]["Agriculture/forestry"]
        c = self.data["Electricity"]["Fishing"]
        renew_elec_agriculture = (a+b+c)*renew_elec_adj_share
        
        a = 0
        b = self.data["Solar thermal"]["Agriculture/forestry"]
        c = self.data["Solar thermal"]["Fishing"]
        solar_heat_agriculture = (a+b+c)
        
        a = 0
        b = self.data["Geothermal"]["Agriculture/forestry"]
        c = self.data["Geothermal"]["Fishing"]  
        geo_agriculture = (a+b+c)
        
        
        a = 0
        b = self.data["Heat"]["Agriculture/forestry"]
        c = self.data["Heat"]["Fishing"]  
        renew_heat_agriculture = (a+b+c)*renew_heat_prod_share
        
        renew_agriculture = bio_heat_agri + renew_elec_agriculture + solar_heat_agriculture + geo_agriculture + renew_heat_agriculture
        # renew_agriculture = renew_elec_agriculture + solar_heat_agriculture + geo_agriculture + renew_heat_agriculture
        share_renew_agriculture = renew_agriculture/tfec_agriculture
        
        
        
        # //////// Transport //////////
        
        a = df_sector_disconnected_additional_data[year]["Biofuels Transport"]
        b = df_sector_disconnected_additional_data[year]['Electricity Transport']
        renew_transport = a + (b*renew_elec_adj_share)
        share_renew_transport = renew_transport/tfec_transport
        
        
        values_end_sector_tfec = [tfec_buildings,
                                  tfec_industry,
                                  tfec_agriculture,
                                  tfec_transport]
                                  
        values_end_sector_tfec_share = [share_tfec_buildings,
                                        share_tfec_industry,
                                        share_tfec_agriculture,
                                        share_tfec_transport]
        
        
        values_end_sector_renew_share = [share_renew_build,
                                         share_renew_industry,
                                         share_renew_agriculture, 
                                         share_renew_transport]
        
        return values_end_sector_tfec, values_end_sector_tfec_share, values_end_sector_renew_share
        
        

    def build(self, df, df_raw_series, adj_series, df_sector_disconnected_additional_data, df_heat_bio, year):
        
        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////
        
        variables_end_sector_tfec = ["TFEC (TJ) - Buildings",
                                     "TFEC (TJ) - Industry",
                                     "TFEC (TJ) - Agriculture",
                                     "TFEC (TJ) - Transport"]


        variables_end_sector_tfec_share = ["Share (%) - TFEC - Buildings",
                                           "Share (%) - TFEC - Industry",
                                           "Share (%) - TFEC - Agriculture",
                                           "Share (%) - TFEC - Transport"]

        variables_end_sector_renew_share = ["Share (%) - TFEC - Buildings - Renewable",
                                            "Share (%) - TFEC - Industry - Renewable",
                                            "Share (%) - TFEC - Agriculture - Renewable",
                                            "Share (%) - TFEC - Transport - Renewable"]


        values_end_sector_tfec, values_end_sector_tfec_share, values_end_sector_renew_share = self.calculate(df, df_raw_series, adj_series, df_sector_disconnected_additional_data, df_heat_bio, year)
        
      
        data1 = {"Variable": variables_end_sector_tfec, year: values_end_sector_tfec}
        data2 = {"Variable": variables_end_sector_tfec_share, year: values_end_sector_tfec_share}
        data3 = {"Variable": variables_end_sector_renew_share, year: values_end_sector_renew_share}
        
        df_series_1 = pd.DataFrame(data1)
        df_series_2 = pd.DataFrame(data2)
        df_series_3 = pd.DataFrame(data3)
        
        df_series_1.set_index("Variable", drop=True, inplace=True)
        df_series_2.set_index("Variable", drop=True, inplace=True)
        df_series_3.set_index("Variable", drop=True, inplace=True)

        return df_series_1, df_series_2, df_series_3
                