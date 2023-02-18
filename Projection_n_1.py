# -*- coding: utf-8 -*-
"""
Created on Mon Feb 13 18:40:46 2023

@author: Nicolas Achury
"""

import pandas as pd
import os
import sys

class Projection:
    
    def __init__(self):
        
        self.path = os.path.dirname(os.path.realpath(__file__))
    
    def read_projection_data(self):
        
        try:
            sh = "Projection_n_1"
            df_data_projection = pd.read_excel(self.path + "\\IEA_2021_WEB_csv\\Additional_Data\\World\\Projection_n_1.xlsx", sheet_name = sh)
            df_data_projection.set_index("Variable", inplace=True)
        except:
            print(f"Error Projection N+1 - {sh} tab no found on the file Projection_n_1, or the file is open")
            print("Exit")
            sys.exit()
        return df_data_projection
    
    def check_data(self, df_data_projection, stop_year, country_code):
        
        
        
        l_names = list(df_data_projection.columns)
        l_names = [str(i) for i in l_names]
        
    
        if (str(stop_year+1) not in l_names):
            print(f"Error Projection N+1 - world additional data for the year {stop_year+1} not found")
            print("Exit")
            sys.exit()

        if df_data_projection[stop_year+1].isnull().values.any():
            print(f"Error Projection N+1 - empty values for world additional data for the year {stop_year+1}")
            print("Exit")
            sys.exit()
            
        if country_code != "wld":
            print(f"Error Projection N+1 - Projection values can only be created for World data")
            print("Exit")
            sys.exit()
            
            
    def create_projection(self, df_adj_series, df_raw, df_data_projection, df_adjustment_factors, stop_year):
        
        # Adjustment factors
        a_hydro = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Hydropower']
        a_geo = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Geothermal']
        a_solarpv = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Solar PV']
        a_csp = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['CSP']
        a_ocean = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Ocean'] 
        a_wind = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Wind']
        a_biopower = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Biopower']
        a_nuclear = df_adjustment_factors[f"1 - Adjustment factor {stop_year}"]['Nuclear']
        
        # Variables calculation
        df_adj_series_t = df_adj_series.copy()
        df_raw_t = df_raw.copy()
        df_data_projection_t = df_data_projection.copy()
        df_data_projection_t = df_data_projection_t[[stop_year+1]]
        
        # TFEC
        b = df_data_projection_t[stop_year+1]["Total final consumption"]
        a = df_raw_t[stop_year]['Total final consumption']
        growth_rate = (b-a)/a
        tfec = (df_raw_t[stop_year]['Total final consumption'] - df_raw_t[stop_year]['Non-energy use'])*(1+growth_rate)
        # Nuclear
        tfec_nuclear = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Nuclear"]*3.6*a_nuclear
        # Traditional Biomass
        tfec_trad_biomass = df_data_projection[stop_year+1]["Traditional Biomass (TJ)"]
        
        # Renewables
        tfec_elec_renew_hydro = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Hydropower"]*3.6*a_hydro
        tfec_elec_renew_geo = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Geothermal"]*3.6*a_geo
        tfec_elec_renew_pv = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Solar PV"]*3.6*a_solarpv
        tfec_elec_renew_csp = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-CSP"]*3.6*a_csp
        tfec_elec_renew_ocean = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Ocean"]*3.6*a_ocean
        tfec_elec_renew_wind = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Wind"]*3.6*a_wind
        tfec_elec_renew_biopower = df_data_projection[stop_year+1]["Electricity OUTPUT (GWh)-Biopower"]*3.6*a_biopower
        
        
        tfec_elec_renew = (tfec_elec_renew_hydro + tfec_elec_renew_geo + tfec_elec_renew_pv + \
                          tfec_elec_renew_csp + tfec_elec_renew_ocean + tfec_elec_renew_wind + \
                          tfec_elec_renew_biopower)

        tfec_bioheat_indus = df_data_projection[stop_year+1]["Modern renewable heat (TJ)-Bioenergy used in industry + agriculture"]
        tfec_bioheat_build = df_data_projection[stop_year+1]["Modern renewable heat (TJ)-Bioenergy used in buildings"]
        
        tfec_heat_solar = df_data_projection[stop_year+1]["Modern renewable heat (TJ)-Solar heat"]
        tfec_heat_geo = df_data_projection[stop_year+1]["Modern renewable heat (TJ)-Geothermal heat"]
        
        tfc_heat_projection = df_data_projection[stop_year+1]["Heat consumption (from heat plants)"]
        tfc_heat_renew = df_raw[stop_year]['Heat consumption (from heat plants) - Renewable']
        tfc_heat = df_raw[stop_year]['Heat consumption (from heat plants)']
        tfec_heat_other_renew = tfc_heat_projection*(tfc_heat_renew/tfc_heat)
        
        tfec_heat_renew = tfec_bioheat_indus + tfec_bioheat_build + tfec_heat_solar + tfec_heat_geo + tfec_heat_other_renew
        
        tfec_biofuel_transp = df_data_projection[stop_year+1]["Biofuels used in transport"]
        
        tfec_renewable = tfec_trad_biomass + tfec_elec_renew + tfec_heat_renew + tfec_biofuel_transp
        
        tfec_renew_share = tfec_renewable/tfec
        
        tfec_fossil = tfec - tfec_nuclear - tfec_renewable
        
        # List of calculated values
        adjusted_values = [tfec,
                           tfec_fossil,
                           tfec_nuclear,
                           tfec_renewable,
                           tfec_renew_share,
                           tfec_trad_biomass,
                           tfec_elec_renew,
                           tfec_elec_renew_hydro,
                           tfec_elec_renew_geo,
                           tfec_elec_renew_pv,
                           tfec_elec_renew_csp,
                           tfec_elec_renew_ocean,
                           tfec_elec_renew_wind,
                           tfec_elec_renew_biopower,
                           tfec_heat_renew,
                           tfec_bioheat_indus,
                           tfec_bioheat_build,
                           tfec_heat_solar,
                           tfec_heat_geo,
                           tfec_heat_other_renew,
                           tfec_biofuel_transp]
        
        return adjusted_values


    def build(self, df_adj_series, df_raw, df_data_projection, df_adjustment_factors, stop_year):

        
        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////

        adjusted_variables = ['TFEC (TJ)',
                               'TFEC (TJ) - Fossil',
                               'TFEC (TJ) - Nuclear',
                               'TFEC (TJ) - Renewable',
                               'TFEC (TJ) - Renewable - Share(%)',
                               'TFEC (TJ) - Traditional biomass',
                               'TFEC (TJ) - Electricity - Renewable',
                               'TFEC (TJ) - Electricity - Hydropower',
                               'TFEC (TJ) - Electricity - Geothermal',
                               'TFEC (TJ) - Electricity - Solar PV',
                               'TFEC (TJ) - Electricity - CSP',
                               'TFEC (TJ) - Electricity - Ocean',
                               'TFEC (TJ) - Electricity - Wind',
                               'TFEC (TJ) - Electricity - Biopower',
                               'TFEC (TJ) - Heat - Renewable',
                               'TFEC (TJ) - Heat - Bioheat industry',
                               'TFEC (TJ) - Heat - Bioheat buildings',
                               'TFEC (TJ) - Heat - Solar',
                               'TFEC (TJ) - Heat - Geothermal',
                               'TFEC (TJ) - Heat - Other renewable heat',
                               'TFEC (TJ) - Biofuels transport']

        adjusted_values = self.create_projection(df_adj_series, df_raw, df_data_projection, df_adjustment_factors, stop_year)
        data = {"Variable": adjusted_variables, stop_year+1: adjusted_values}
        df_series = pd.DataFrame(data)
        df_series.set_index("Variable", drop=True, inplace=True)

        return df_series
        
        
        
        
        
        
            
        
        
        
            
        