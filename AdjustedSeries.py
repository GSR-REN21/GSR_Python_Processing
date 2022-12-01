# -*- coding: utf-8 -*-
"""
Created on Wed Feb 23 20:11:42 2022

@author: Nicolas Achury
"""

import pandas as pd
import os

class AdjustedSeries():
    
    def calculate(self, df_raw_series, df_adjustment_factors, year):
        
        
        # /////////////////////////////////////////////////////////
        # -----------------Adjustment factors ---------------
        # /////////////////////////////////////////////////////////        
        
        a_hydro = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Hydropower']
        a_geo = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Geothermal']
        a_solarpv = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Solar PV']
        a_csp = df_adjustment_factors[f"1 - Adjustment factor {year}"]['CSP']
        a_ocean = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Ocean'] 
        a_wind = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Wind']
        a_biopower = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Biopower']
        a_nuclear = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Nuclear']
        
        
        # /////////////////////////////////////////////////////////
        # -----------------Calculate adjusted series ---------------
        # /////////////////////////////////////////////////////////

        """ Consumption ratio to be added to account for the fact that some countries are large electricity exporters """
        consumption_ratio = df_raw_series[year]['Electricity consumption'] / df_raw_series[year][
            'Total final consumption']

        tfec = df_raw_series[year]['Total final consumption'] - df_raw_series[year]['Non-energy use']
        tfec_nuclear = df_raw_series[year]['Electricity Output (GWh) - Nuclear']*3.6*a_nuclear
        tfec_trad_biomass = df_raw_series[year]['Traditional Biomass (TJ)']
        tfec_elec_renew_hydro = df_raw_series[year]['Electricity Output (GWh) - Hydropower']*3.6*a_hydro
        tfec_elec_renew_geo = df_raw_series[year]['Electricity Output (GWh) - Geothermal']*3.6*a_geo
        tfec_elec_renew_pv = df_raw_series[year]['Electricity Output (GWh) - Solar PV']*3.6*a_solarpv
        tfec_elec_renew_csp = df_raw_series[year]['Electricity Output (GWh) - CSP']*3.6*a_csp
        tfec_elec_renew_ocean = df_raw_series[year]['Electricity Output (GWh) - Ocean']*3.6*a_ocean
        tfec_elec_renew_wind = df_raw_series[year]['Electricity Output (GWh) - Wind']*3.6*a_wind
        tfec_elec_renew_biopower = df_raw_series[year]['Electricity Output (GWh) - Biopower']*3.6*a_biopower
        tfec_bioheat_indus = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture']
        tfec_heat_solar = df_raw_series[year]['Modern renewable heat (TJ) - Solar heat']
        tfec_heat_geo = df_raw_series[year]['Modern renewable heat (TJ) - Geothermal heat']
        tfec_heat_other_renew = df_raw_series[year]['Heat consumption (from heat plants) - Renewable']
        tfec_biofuel_transp = df_raw_series[year]['Biofuels transport']

        

        
        tfec_elec_renew = (tfec_elec_renew_hydro + tfec_elec_renew_geo + tfec_elec_renew_pv + \
                          tfec_elec_renew_csp + tfec_elec_renew_ocean + tfec_elec_renew_wind + \
                          tfec_elec_renew_biopower)

               
        tfec_renewable = tfec_elec_renew + df_raw_series[year]['Total final consumption - Renewable'] + \
                         df_raw_series[year]['Heat consumption (from heat plants) - Renewable']
                         
        tfec_renew_share = tfec_renewable/tfec
        
        a = tfec_heat_solar + tfec_heat_geo + tfec_heat_other_renew + tfec_biofuel_transp
        tfec_bioheat_build = tfec_renewable-tfec_trad_biomass-tfec_elec_renew-tfec_bioheat_indus - a
        
        tfec_heat_renew = tfec_bioheat_indus + tfec_bioheat_build + tfec_heat_solar + tfec_heat_geo + tfec_heat_other_renew
        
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

    def build(self,df_raw_series, df_adjustment_factors, year):
        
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

        adjusted_values = self.calculate(df_raw_series, df_adjustment_factors, year)
        data = {"Variable": adjusted_variables, year: adjusted_values}
        df_series = pd.DataFrame(data)
        df_series.set_index("Variable", drop=True, inplace=True)
    

        return df_series
 
  
        
# if __name__ == "__main__":
    
#     from RawSeries import RawSeries
#     from ProcessedSeries import ProcessedSeries
#     from DataManager import DataManager
#     from HeatBio import HeatBio
#     from ElectricityUseAdjustment import ElectricityUseAdjustment
    
    
#     d = DataManager()
#     r_s = RawSeries()
#     p_s = ProcessedSeries()
#     h_b = HeatBio()
#     e_a = ElectricityUseAdjustment()
#     a_d = AdjustedSeries()
    
#     y = 2019
#     country_code = "wld"
#     nonOECD_code = "nonOECD"

#     # Import world and nonOECD dataframes
#     df = d.import_data(country_code, y)
#     df_nonOECD = d.import_data(nonOECD_code, y)
    
    
#     # Build Heat and Bio
#     df_heat_bio = h_b.build(df, df_nonOECD, y)
#     # Build Raw Series
#     df_raw = r_s.build(df, df_nonOECD, df_heat_bio, y)
#     # Build Processed series
#     df_pross = p_s.build(df_raw, y)
    
#     #////////////////
#     adjustments = e_a.build_adjustment_factors(df, y)
    
#     hola = a_d.build(df_raw, adjustments, y)
     
    
    
    
    
    
    

        
    