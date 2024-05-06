# -*- coding: utf-8 -*-
"""
Created on Mon May 16 19:50:06 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from pathlib import Path
import warnings
from datetime import datetime
warnings.filterwarnings('ignore')


class Industry:
    
    def __init__(self):
        
        
        p = Path(os.path.dirname(os.path.realpath(__file__)))
        self.path = str(p.parent)
        self.black = '#000000'
        self.white = '#FFFFFF'        
        self.blue_d = "#02889E"
        self.blue_l = "#81CFE1"
        self.blue_l_l = "#4F80BD"
        self.red = "#D14648"
        self.green = "#01A93E"
        self.yellow = "#FFBD02"
        self.grey = "#7F7F7F"
        self.orange = "#EA7B1A"
        self.purple = "#64487D"
        

    def calculate_industry_consump (self, df, df_sector_disconnected, sector_disconnected_additional_data, df_raw_series, adj_series, year, df_heat_bio):
        
        tfec_industry = df["Total"]["Industry"]
        
        # Deleting the double counting
        renew_share = adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw_series[year]['Electricity consumption']
        factor = (df["Electricity"]["Industry"]) / (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"] + df["Electricity"]["Industry"])
        
        renew_ele_industry_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000*factor # values in exajoules
        tfec_elec_for_heat_industry = renew_ele_industry_heat/renew_share
        tfec_industry_elec = df["Electricity"]["Industry"] - tfec_elec_for_heat_industry
    
    
        tfec_heat_indus = df["Total"]["Industry"] - df["Electricity"]["Industry"]
        factor = (df["Electricity"]["Industry"]) / (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"] + df["Electricity"]["Industry"])
        renew_power_heat = sector_disconnected_additional_data[year]['Renewable Electricity Industry']*1000*factor/df_sector_disconnected[year]['Share (%) - TFEC - Electricity - Renewable']

        tfec_heat_industry = tfec_heat_indus + renew_power_heat
        
        # //// Renewables ////
        
        renew_elec_adj_share = adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw_series[year]["Electricity consumption"]
        renew_heat_prod_share = df_raw_series[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']

        # incorrect - this is wrong        
        # bio_heat_industry = df_heat_bio[year]['Industry (TJ) - Total renewable direct use']
        
        # Correction
        bio_heat_industry = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture - Renewable direct ']
        

        a = df["Electricity"]["Industry"]
        b = 0
        c = 0
        renew_elec_industry = (a+b+c)*renew_elec_adj_share
        
        a = df["Solar thermal"]["Industry"]
        b = 0
        c = 0
        solar_heat_industry = (a+b+c)
        
        a = df["Geothermal"]["Industry"]
        b = 0
        c = 0
        geo_industry = (a+b+c)

        a = df["Heat"]["Industry"]
        b = 0
        c = 0
        renew_heat_industry = (a+b+c)*renew_heat_prod_share
        
        renew_industry = bio_heat_industry + renew_elec_industry + solar_heat_industry + geo_industry + renew_heat_industry
        
        fossil_industry = tfec_industry - renew_industry
        
        
        values_industry = [tfec_industry,
                           tfec_industry_elec,
                           tfec_heat_industry,
                           fossil_industry,
                           renew_industry]
                           
        
        industry_variables = ['TFEC (TJ) - Industry',
                              'TFEC (TJ) - Industry - Electricity',
                              'TFEC (TJ) - Industry - Heat',
                              'TFEC (TJ) - Industry - Fossil fuels',
                              'TFEC (TJ) - Industry - Renewable']


        data = {"Variable": industry_variables, year: values_industry}
        df_industry_consumption = pd.DataFrame(data)
        df_industry_consumption.set_index("Variable", drop=True, inplace=True)  
        
        return df_industry_consumption
        

    def calculate_industry_consump_shares(self, df, df_industry_consumption, df_adj_series, sector_disconnected_additional_data, df_raw, year, df_heat_bio):
        
        tfec_industry = df["Total"]["Industry"]

        share_fossil = df_industry_consumption[year]['TFEC (TJ) - Industry - Fossil fuels']/tfec_industry
        renew_industry = df_industry_consumption[year]['TFEC (TJ) - Industry - Renewable']
        share_renew = renew_industry/tfec_industry
        
        #renew_elec = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000 # values in exajoules
        renew_elec_adj_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable'] / df_raw[year]["Electricity consumption"]
        renew_elec = (df["Electricity"]["Industry"])*renew_elec_adj_share
        share_renew_elec = renew_elec/tfec_industry


        dhc_industry = df["Heat"]["Industry"]
        renew_dhc_industry = dhc_industry * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']

        direct_renew_industry = df_heat_bio[year]['Industry (TJ) - Total renewable direct use']
        direct_geo_industry = df_heat_bio[year]['Industry (TJ) - Geothermal direct use']
        direct_csp_industry = df_heat_bio[year]['Industry (TJ) - Solar thermal direct use']
        bioenergy_industry = direct_renew_industry - direct_geo_industry - direct_csp_industry

        bioenergy_industry_total = bioenergy_industry + renew_dhc_industry
        share_bioenergy = bioenergy_industry_total/tfec_industry
        
        
        solar_heat_industry = df["Solar thermal"]["Industry"]
        share_solar_heat = solar_heat_industry/tfec_industry
        
        geo_heat_industry = df["Geothermal"]["Industry"]
        share_geo_heat = geo_heat_industry/tfec_industry
        
        
        industry_shares_values = [share_fossil,
                                  share_renew,
                                  share_renew_elec,
                                  share_bioenergy,
                                  share_solar_heat,
                                  share_geo_heat] 
        
        industry_shares_variables = ['Share (%) - Industry TFEC - Fossil fuels',
                                     'Share (%) - Industry TFEC - Renewable',
                                     'Share (%) - Industry TFEC - Electricity - Renewable',
                                     'Share (%) - Industry TFEC - Modern Bioenergy',
                                     'Share (%) - Industry TFEC - Solar Heat',
                                     'Share (%) - Industry TFEC - Geothermal']
        
        
        data = {"Variable": industry_shares_variables, year: industry_shares_values}
        df_industry_shares = pd.DataFrame(data)
        df_industry_shares.set_index("Variable", drop=True, inplace=True)  
        
        return df_industry_shares
        

    def calculate_heat_industry (self, df, df_raw, df_adj_series, sector_disconnected_additional_data, year, df_heat_bio):
        
        tfec_industry = df["Total"]["Industry"]
        tfec_elec_industry = df["Electricity"]["Industry"]

        renew_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]['Electricity consumption']
        factor = (df["Electricity"]["Industry"]) / (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"] + df["Electricity"]["Industry"])
        renew_ele_industry_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000*factor # values in exajoules
        tfec_elec_for_heat_industry = renew_ele_industry_heat/renew_share
        non_renew_ele_industry_heat = tfec_elec_for_heat_industry - renew_ele_industry_heat
        tfec_heat_industry = tfec_industry - tfec_elec_industry + tfec_elec_for_heat_industry
        
        # Renewables
        dhc_ind = df["Heat"]["Industry"]
        renew_dhc_industry = (dhc_ind)*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']

        direct_renew_industry = df_heat_bio[year]['Industry (TJ) - Total renewable direct use']
        direct_geo_industry = df_heat_bio[year]['Industry (TJ) - Geothermal direct use']
        direct_csp_industry = df_heat_bio[year]['Industry (TJ) - Solar thermal direct use']
        bioenergy_industry = direct_renew_industry - direct_geo_industry - direct_csp_industry

        solar_heat_industry = df["Solar thermal"]["Industry"]
        geo_heat_industry = df["Geothermal"]["Industry"]
        direct_renew_industry = bioenergy_industry + solar_heat_industry + geo_heat_industry
        modern_renew_industry = renew_dhc_industry + direct_renew_industry + renew_ele_industry_heat
        
        # Fossils
        non_renew_elec_heat = tfec_elec_for_heat_industry - renew_ele_industry_heat
        direct_fossil = tfec_heat_industry - modern_renew_industry
        
        # Renew
        renew_heat_industry = tfec_heat_industry - direct_fossil

        dhc_industry = dhc_ind
        non_renew_dhc_industry = dhc_industry - renew_dhc_industry
        
        bioenergy_industry_dhc = bioenergy_industry + (renew_dhc_industry*0.95)
        
        heat_industry_values = [tfec_heat_industry,
                                direct_fossil,   
                                renew_heat_industry,
                                tfec_elec_for_heat_industry,
                                renew_ele_industry_heat,
                                non_renew_ele_industry_heat,
                                bioenergy_industry_dhc,
                                bioenergy_industry,
                                dhc_industry,
                                renew_dhc_industry,
                                non_renew_dhc_industry,
                                solar_heat_industry,
                                geo_heat_industry]
        
        heat_industry_variables = ['TFEC (TJ) - Industry - Heat',
                                   'TFEC (TJ) - Industry - Heat - Fossil fuels',
                                   'TFEC (TJ) - Industry - Heat - Renewable',
                                   'TFEC (TJ) - Industry - Heat - Elec',
                                   'TFEC (TJ) - Industry - Heat - Elec - Renewable',
                                   'TFEC (TJ) - Industry - Heat - Elec - Non-renewable',
                                   'TFEC (TJ) - Industry - Heat - Modern Bioenergy',
                                   'TFEC (TJ) - Industry - Heat - Modern Bioenergy (excl. District Heat)',
                                   'TFEC (TJ) - Industry - Heat - District Heat',
                                   'TFEC (TJ) - Industry - Heat - District Heat - Renewable',
                                   'TFEC (TJ) - Industry - Heat - District Heat - Non-renewable',
                                   'TFEC (TJ) - Industry - Heat - Solar heat',
                                   'TFEC (TJ) - Industry - Heat - Geothermal']

        data = {"Variable": heat_industry_variables, year: heat_industry_values}
        df_industry_heat = pd.DataFrame(data)
        df_industry_heat.set_index("Variable", drop=True, inplace=True)  
        
        return df_industry_heat
        
    
    def calculate_heat_industry_shares(self, df_industry_heat, year):

        df_heat_industry_shares = df_industry_heat.copy()
        list_names = df_heat_industry_shares.index
        l = []
        for i, value in enumerate(list_names):
            new_value = value.replace("(TJ)", "")
            l.append("Share (%) - " + new_value)
        
        df_heat_industry_shares.index = l
        heat_output = df_heat_industry_shares[year][0]
        l = [df_heat_industry_shares.index[0]]
        df_heat_industry_shares.drop(index = l, inplace=True)
        df_heat_industry_shares[year] = df_heat_industry_shares[year]/heat_output
        
        return df_heat_industry_shares
    
    
    def calculate_subsector_tfec(self,df, year):

        # Calculating individual consumptions
        tfec_mining_quarring = df["Total"]["Mining and quarrying"]
        tfec_paper_pulp = df["Total"]["Paper, pulp and printing"]
        tfec_chemical = df["Total"]["Chemical and petrochemical"]
        tfec_food_tobacco = df["Total"]["Food and tobacco"]
        tfec_iron_steel = df["Total"]["Iron and steel"]
        tfec_non_ferrous_metals = df["Total"]["Non-ferrous metals"]
        tfec_non_metallic_minerals = df["Total"]["Non-metallic minerals"]
        
        indi_tfec = [tfec_mining_quarring,
                     tfec_paper_pulp,
                     tfec_chemical,
                     tfec_food_tobacco,
                     tfec_iron_steel,
                     tfec_non_ferrous_metals, 
                     tfec_non_metallic_minerals]
        
        indi_tfec_variables = ['Industry TFEC - Mining and quarrying',
                                'Industry TFEC - Paper, pulp and printing',
                                'Industry TFEC - Chemical and petrochemical',
                                'Industry TFEC - Food and tobacco',
                                'Industry TFEC - Iron and steel',
                                'Industry TFEC - Non-ferrous metals',
                                'Industry TFEC - Non-metallic minerals']
     
                     
        data = {"Variable": indi_tfec_variables, year: indi_tfec}
        df_indi_tfec = pd.DataFrame(data)
        df_indi_tfec.set_index("Variable", drop=True, inplace=True)  
        
        return df_indi_tfec
        
        
        
    def calculate_individual_renew_shares(self, df, df_industry_consumption, df_industry_shares,  year):
        
        
        share_renew_electricity = df_industry_shares[year]['Share (%) - Industry TFEC - Electricity - Renewable']
        
        # Calculating required individual shares
        share_renew_mining_quarring = (df["Memo: Renewables"]["Mining and quarrying"] + (df["Electricity"]["Mining and quarrying"]*share_renew_electricity))/df["Total"]["Mining and quarrying"]
        share_renew_paper_pulp = (df["Memo: Renewables"]["Paper, pulp and printing"] + (df["Electricity"]["Paper, pulp and printing"]*share_renew_electricity))/df["Total"]["Paper, pulp and printing"]
        share_renew_chemical = (df["Memo: Renewables"]["Chemical and petrochemical"] + (df["Electricity"]["Chemical and petrochemical"]*share_renew_electricity))/df["Total"]["Chemical and petrochemical"]
        share_renew_food_tobacco = (df["Memo: Renewables"]["Food and tobacco"] + (df["Electricity"]["Food and tobacco"]*share_renew_electricity))/df["Total"]["Food and tobacco"]
        share_renew_iron_steel = (df["Memo: Renewables"]["Iron and steel"] + (df["Electricity"]["Iron and steel"]*share_renew_electricity))/df["Total"]["Iron and steel"]
        share_renew_non_ferrous_metals = (df["Memo: Renewables"]["Non-ferrous metals"] + (df["Electricity"]["Non-ferrous metals"]*share_renew_electricity))/df["Total"]["Non-ferrous metals"]
        share_renew_non_metallic_minerals = (df["Memo: Renewables"]["Non-metallic minerals"] + (df["Electricity"]["Non-metallic minerals"]*share_renew_electricity))/df["Total"]["Non-metallic minerals"]
        
        indi_renew_shares = [share_renew_mining_quarring,
                             share_renew_paper_pulp,
                             share_renew_chemical,
                             share_renew_food_tobacco,
                             share_renew_iron_steel,
                             share_renew_non_ferrous_metals,
                             share_renew_non_metallic_minerals]
        
        indi_renew_variables = ['Share (%) - Industry TFEC - Renewable - Mining and quarrying',
                                'Share (%) - Industry TFEC - Renewable - Paper, pulp and printing',
                                'Share (%) - Industry TFEC - Renewable - Chemical and petrochemical',
                                'Share (%) - Industry TFEC - Renewable - Food and tobacco',
                                'Share (%) - Industry TFEC - Renewable - Iron and steel',
                                'Share (%) - Industry TFEC - Renewable - Non-ferrous metals',
                                'Share (%) - Industry TFEC - Renewable - Non-metallic minerals']
     

        data = {"Variable": indi_renew_variables, year: indi_renew_shares}
        df_indi_renew_shares = pd.DataFrame(data)
        df_indi_renew_shares.set_index("Variable", drop=True, inplace=True)  
        
        return df_indi_renew_shares
    
    
    def calculate_individual_bioenergy_shares(self, df, df_raw, year):
        
               
        # Mining Quarrying
        direct_renew_mining_quarrying = df["Memo: Renewables"]["Mining and quarrying"]
        direct_geo_mining_quarrying = df["Geothermal"]["Mining and quarrying"]
        direct_csp_mining_quarrying = df["Solar thermal"]["Mining and quarrying"]
        
        bioenergy_mining_quarrying = direct_renew_mining_quarrying - direct_geo_mining_quarrying - direct_csp_mining_quarrying
        
        dhc_mining_quarrying = df["Heat"]["Mining and quarrying"]
        renew_dhc_mining_quarrying = dhc_mining_quarrying * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_mining_quarrying_total = bioenergy_mining_quarrying + renew_dhc_mining_quarrying
        
        # Paper pulp
        direct_renew_paper_pulp = df["Memo: Renewables"]["Paper, pulp and printing"]
        direct_geo_paper_pulp = df["Geothermal"]["Paper, pulp and printing"]
        direct_csp_paper_pulp = df["Solar thermal"]["Paper, pulp and printing"]
        
        bioenergy_paper_pulp = direct_renew_paper_pulp - direct_geo_paper_pulp - direct_csp_paper_pulp
        
        dhc_paper_pulp = df["Heat"]["Paper, pulp and printing"]
        renew_dhc_paper_pulp = dhc_paper_pulp * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_paper_pulp_total = bioenergy_paper_pulp + renew_dhc_paper_pulp
        
        
        # Chemical and petrochemical
        direct_renew_chemical = df["Memo: Renewables"]["Chemical and petrochemical"]
        direct_geo_chemical = df["Geothermal"]["Chemical and petrochemical"]
        direct_csp_chemical = df["Solar thermal"]["Chemical and petrochemical"]
        
        bioenergy_chemical = direct_renew_chemical - direct_geo_chemical - direct_csp_chemical
        
        dhc_chemical = df["Heat"]["Chemical and petrochemical"]
        renew_dhc_chemical = dhc_chemical * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_chemical_total = bioenergy_chemical + renew_dhc_chemical
        
        
        # Food and tobacco
        direct_renew_food_tob = df["Memo: Renewables"]["Food and tobacco"]
        direct_geo_food_tob = df["Geothermal"]["Food and tobacco"]
        direct_csp_food_tob = df["Solar thermal"]["Food and tobacco"]
        
        bioenergy_food_tob = direct_renew_food_tob - direct_geo_food_tob - direct_csp_food_tob
        
        dhc_food_tob = df["Heat"]["Food and tobacco"]
        renew_dhc_food_tob = dhc_food_tob * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_food_tob_total = bioenergy_food_tob + renew_dhc_food_tob


        # Iron and steel
        direct_renew_iron_steel = df["Memo: Renewables"]["Iron and steel"]
        direct_geo_iron_steel = df["Geothermal"]["Iron and steel"]
        direct_csp_iron_steel = df["Solar thermal"]["Iron and steel"]
        
        bioenergy_iron_steel = direct_renew_iron_steel - direct_geo_iron_steel - direct_csp_iron_steel
        
        dhc_iron_steel = df["Heat"]["Iron and steel"]
        renew_dhc_iron_steel = dhc_iron_steel * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_iron_steel_total = bioenergy_iron_steel + renew_dhc_iron_steel
        
        
        # Non-ferrous metals
        direct_renew_non_ferrous = df["Memo: Renewables"]["Non-ferrous metals"]
        direct_geo_non_ferrous = df["Geothermal"]["Non-ferrous metals"]
        direct_csp_non_ferrous = df["Solar thermal"]["Non-ferrous metals"]
        
        bioenergy_non_ferrous = direct_renew_non_ferrous - direct_geo_non_ferrous - direct_csp_non_ferrous
        
        dhc_non_ferrous = df["Heat"]["Non-ferrous metals"]
        renew_dhc_non_ferrous = dhc_non_ferrous * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_non_ferrous_total = bioenergy_non_ferrous + renew_dhc_non_ferrous
        
        
        # Non-metallic minerals
        direct_renew_non_metallic = df["Memo: Renewables"]["Non-metallic minerals"]
        direct_geo_non_metallic = df["Geothermal"]["Non-metallic minerals"]
        direct_csp_non_metallic = df["Solar thermal"]["Non-metallic minerals"]
        
        bioenergy_non_metallic = direct_renew_non_metallic - direct_geo_non_metallic - direct_csp_non_metallic
        
        dhc_non_metallic = df["Heat"]["Non-metallic minerals"]
        renew_dhc_non_metallic = dhc_non_metallic * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_non_metallic_total = bioenergy_non_metallic + renew_dhc_non_metallic
        
        
        indi_bioenergy_elec = [bioenergy_mining_quarrying_total,
                               bioenergy_paper_pulp_total,
                               bioenergy_chemical_total,
                               bioenergy_food_tob_total,
                               bioenergy_iron_steel_total,
                               bioenergy_non_ferrous_total,
                               bioenergy_non_metallic_total]
        
        
        indi_bioenergy_variables = ['Industry TFEC - Bioenergy - Mining and quarrying',
                                    'Industry TFEC - Bioenergy - Paper, pulp and printing',
                                    'Industry TFEC - Bioenergy - Chemical and petrochemical',
                                    'Industry TFEC - Bioenergy - Food and tobacco',
                                    'Industry TFEC - Bioenergy - Iron and steel',
                                    'Industry TFEC - Bioenergy - Non-ferrous metals',
                                    'Industry TFEC - Bioenergy - Non-metallic minerals']

        data = {"Variable": indi_bioenergy_variables, year: indi_bioenergy_elec}
        df_indi_bioenergy = pd.DataFrame(data)
        df_indi_bioenergy.set_index("Variable", drop=True, inplace=True)  
        
        return df_indi_bioenergy



    def calculate_individual_solar_heat(self, df, df_raw, year):
        
        # Mining Quarrying
        solar_heat_mining_quarrying = df["Solar thermal"]["Mining and quarrying"]
        # Paper, pulp and printing
        solar_heat_pulp_paper = df["Solar thermal"]["Paper, pulp and printing"]
        # Chemical and petrochemical
        solar_heat_chemical = df["Solar thermal"]["Chemical and petrochemical"]
        # Food and tobacco
        solar_heat_food_tob = df["Solar thermal"]["Food and tobacco"]
        # Iron and steel
        solar_heat_iron_steel = df["Solar thermal"]["Iron and steel"]
        # Non-ferrous metals
        solar_heat_non_ferrous = df["Solar thermal"]["Non-ferrous metals"]
        # Non-metallic minerals
        solar_heat_non_metallic = df["Solar thermal"]["Non-metallic minerals"]
        
        
        indi_solar_heat = [solar_heat_mining_quarrying,
                           solar_heat_pulp_paper,
                           solar_heat_chemical, 
                           solar_heat_food_tob,
                           solar_heat_iron_steel,
                           solar_heat_non_ferrous,
                           solar_heat_non_metallic]
        
        indi_solar_heat_variables = ['Industry TFEC - Solar Heat - Mining and quarrying',
                                    'Industry TFEC - Solar Heat - Paper, pulp and printing',
                                    'Industry TFEC - Solar Heat - Chemical and petrochemical',
                                    'Industry TFEC - Solar Heat - Food and tobacco',
                                    'Industry TFEC - Solar Heat - Iron and steel',
                                    'Industry TFEC - Solar Heat - Non-ferrous metals',
                                    'Industry TFEC - Solar Heat - Non-metallic minerals']

        data = {"Variable": indi_solar_heat_variables, year: indi_solar_heat}
        df_indi_solar_heat = pd.DataFrame(data)
        df_indi_solar_heat.set_index("Variable", drop=True, inplace=True)  
        
        return df_indi_solar_heat
        
    
    
    def calculate_individual_geothermal(self, df, df_raw, year):
        
        # Mining Quarrying
        geothermal_mining_quarrying = df["Geothermal"]["Mining and quarrying"]
        # Paper, pulp and printing
        geothermal_pulp_paper = df["Geothermal"]["Paper, pulp and printing"]
        # Chemical and petrochemical
        geothermal_chemical = df["Geothermal"]["Chemical and petrochemical"]
        # Food and tobacco
        geothermal_food_tob = df["Geothermal"]["Food and tobacco"]
        # Iron and steel
        geothermal_iron_steel = df["Geothermal"]["Iron and steel"]
        # Non-ferrous metals
        geothermal_non_ferrous = df["Geothermal"]["Non-ferrous metals"]
        # Non-metallic minerals
        geothermal_non_metallic = df["Geothermal"]["Non-metallic minerals"]
        
        
        indi_geothermal = [geothermal_mining_quarrying,
                           geothermal_pulp_paper,
                           geothermal_chemical, 
                           geothermal_food_tob,
                           geothermal_iron_steel,
                           geothermal_non_ferrous,
                           geothermal_non_metallic]
        
        indi_geothermal_variables = ['Industry TFEC - Geothermal - Mining and quarrying',
                                    'Industry TFEC - Geothermal - Paper, pulp and printing',
                                    'Industry TFEC - Geothermal - Chemical and petrochemical',
                                    'Industry TFEC - Geothermal - Food and tobacco',
                                    'Industry TFEC - Geothermal - Iron and steel',
                                    'Industry TFEC - Geothermal - Non-ferrous metals',
                                    'Industry TFEC - Geothermal - Non-metallic minerals']

        data = {"Variable": indi_geothermal_variables, year: indi_geothermal}
        df_indi_geothermal = pd.DataFrame(data)
        df_indi_geothermal.set_index("Variable", drop=True, inplace=True)  
        
        return df_indi_geothermal
        
    
    def calculate_individual_renew_electricity(self, df, df_industry_consumption, df_industry_shares,  year):

        share_renew_electricity = df_industry_shares[year]['Share (%) - Industry TFEC - Electricity - Renewable']
        
        # Calculating required individual shares
        renew_elec_mining_quarrying = (df["Electricity"]["Mining and quarrying"]*share_renew_electricity)
        renew_elec_paper_pulp = (df["Electricity"]["Paper, pulp and printing"]*share_renew_electricity)
        renew_elec_chemical = (df["Electricity"]["Chemical and petrochemical"]*share_renew_electricity)
        renew_elec_food_tobacco = (df["Electricity"]["Food and tobacco"]*share_renew_electricity)
        renew_elec_iron_steel = (df["Electricity"]["Iron and steel"]*share_renew_electricity)
        renew_elec_non_ferrous_metals = (df["Electricity"]["Non-ferrous metals"]*share_renew_electricity)
        renew_elec_non_metallic_minerals = (df["Electricity"]["Non-metallic minerals"]*share_renew_electricity)
        
        
        indi_renew_elec = [renew_elec_mining_quarrying,
                           renew_elec_paper_pulp,
                           renew_elec_chemical, 
                           renew_elec_food_tobacco,
                           renew_elec_iron_steel,
                           renew_elec_non_ferrous_metals,
                           renew_elec_non_metallic_minerals]
        
        indi_renew_elec_variables = ['Industry TFEC - Electricity - Renewable - Mining and quarrying',
                                     'Industry TFEC - Electricity - Renewable - Paper, pulp and printing',
                                     'Industry TFEC - Electricity - Renewable - Chemical and petrochemical',
                                     'Industry TFEC - Electricity - Renewable - Food and tobacco',
                                     'Industry TFEC - Electricity - Renewable - Iron and steel',
                                     'Industry TFEC - Electricity - Renewable - Non-ferrous metals',
                                     'Industry TFEC - Electricity - Renewable - Non-metallic minerals']
                           
                           
        data = {"Variable": indi_renew_elec_variables, year: indi_renew_elec}
        df_indi_renew_elec = pd.DataFrame(data)
        df_indi_renew_elec.set_index("Variable", drop=True, inplace=True)  
        
        return df_indi_renew_elec
    
    
        


    def create_excel(self, country_name, country_code, df_industry_consump_def, df_industry_shares_def, df_indi_tfec_def, df_indi_renew_elec_def, df_indi_renew_shares_def, df_indi_bioenergy_def, df_indi_solar_heat_def, df_indi_geothermal_def, df_industry_heat_def, df_industry_heat_shares_def):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        
        # Create Directory
        if country_name == "World":    
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Industry_{yearNow}_{country_code}.xlsx", engine='xlsxwriter')
        else:
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Industry_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Industry"
        column_offset = 0
        row_offset = 0
        worksheet = workbook.add_worksheet(sheet_name)
        writer.sheets[sheet_name] = worksheet
        
        # Defining the formats for specific cells
        title_format = self.cell_format(font, 28, self.black, self.white, True, None, 'left', False, "general")
        sub_title_format = self.cell_format(font, 16, self.black, self.white, True, None, 'left', False, "general")
        sub_sub_title_format = self.cell_format(font, 12, self.black, self.white, True, None, 'left', False, "general")
        empty_format = self.cell_format(font, 11, None, self.white, False, None, 'left', False, "general")
        number_format = self.cell_format(font, 11, self.black, self.white, False, True, 'left', False, "#,##0")
        percentage_format = self.cell_format(font, 11, self.black, self.white, False, True, 'left', False, "0.00%")
        
        consumption_format = self.cell_format(font, 11, self.white, self.blue_d, False, True, 'left', False, "general")
        consump_shares_format = self.cell_format(font, 11, self.white, self.blue_l, False, True, 'left', False, "general")
        consump_indi_renew_shares_format = self.cell_format(font, 11, self.white, self.blue_l_l, False, True, 'left', False, "general")
        
        consumption_heat_format = self.cell_format(font, 11, self.white, self.orange, False, True, 'left', False, "general")
        consump_heat_shares_format = self.cell_format(font, 11, self.white, self.yellow, False, True, 'left', False, "general")
        
        
        # Writting Title
        sheet_title = "INDUSTRY"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Heat Consumption
        sub_title = "Industry Consumption"
        row_industry_consump = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_industry_consump, column_offset, sub_title, workbook.add_format(sub_title_format))

        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_industry_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        

        # Writting df Industry Consumption
        space_sub_title_df = 1
        df_industry_consump_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_consump = df_industry_consump_def.shape[0]
        column_df_industry_consump = df_industry_consump_def.shape[1]
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_industry_consump,
                                     row_offset + 1 + column_df_industry_consump,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_industry_consump,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_format)})   
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_industry_consump + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Industry consumption shares
        
        space_sub_title_df = 1
        df_industry_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_shares = df_industry_shares_def.shape[0]
        column_df_industry_shares = df_industry_shares_def.shape[1]
        

        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_industry_shares,
                                     row_offset + 1 + column_df_industry_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_industry_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_shares_format)})  
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Individual Consumptions (TJ)"
        row_indi_tfec = row_shares + (row_df_industry_shares + 1) + space_sub_section #+1 df header
        worksheet.write(row_indi_tfec, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        # Writting df individual consumptions 
        space_sub_title_df = 1
        df_indi_tfec_def.to_excel(writer, sheet_name, startrow= row_indi_tfec + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_indi_tfec + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_indi_tfec = df_indi_tfec_def.shape[0]
        column_df_indi_tfec = df_indi_tfec_def.shape[1]
        
        worksheet.conditional_format(row_indi_tfec + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_indi_tfec + space_sub_title_df + row_df_indi_tfec,
                                     row_offset + 1 + column_df_indi_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_indi_tfec + 1 + space_sub_title_df,
                                     row_offset,
                                     row_indi_tfec + space_sub_title_df + row_df_indi_tfec,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_format)})
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Individual Renewable Electricity (TJ)"
        row_indi_renew_elec = row_indi_tfec + (row_df_indi_tfec + 1) + space_sub_section #+1 df header
        worksheet.write(row_indi_renew_elec, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
    
        # Writting df individual renewable shares 
        space_sub_title_df = 1
        df_indi_renew_elec_def.to_excel(writer, sheet_name, startrow= row_indi_renew_elec + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_indi_renew_elec + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_indi_renew_elec = df_indi_renew_elec_def.shape[0]
        column_df_indi_renew_elec = df_indi_renew_elec_def.shape[1]
        
        worksheet.conditional_format(row_indi_renew_elec + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_indi_renew_elec + space_sub_title_df + row_df_indi_renew_elec,
                                     row_offset + 1 + column_df_indi_renew_elec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_indi_renew_elec + 1 + space_sub_title_df,
                                     row_offset,
                                     row_indi_renew_elec + space_sub_title_df + row_df_indi_renew_elec,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_indi_renew_shares_format)})  
        
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Individual Renewable Energy Shares (%)"
        row_indi_shares = row_indi_renew_elec + (row_df_indi_renew_elec + 1) + space_sub_section #+1 df header
        worksheet.write(row_indi_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
    
        # Writting df individual renewable shares 
        space_sub_title_df = 1
        df_indi_renew_shares_def.to_excel(writer, sheet_name, startrow= row_indi_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_indi_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_indi_renew_shares = df_indi_renew_shares_def.shape[0]
        column_df_indi_renew_shares = df_indi_renew_shares_def.shape[1]
        
        worksheet.conditional_format(row_indi_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_indi_shares + space_sub_title_df + row_df_indi_renew_shares,
                                     row_offset + 1 + column_df_indi_renew_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_indi_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_indi_shares + space_sub_title_df + row_df_indi_renew_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_indi_renew_shares_format)})  
        
        
    
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Individual Bioenergy (TJ)"
        row_indi_bio = row_indi_shares + (row_df_indi_renew_shares + 1) + space_sub_section #+1 df header
        worksheet.write(row_indi_bio, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        # Writting df individual renewable shares 
        space_sub_title_df = 1
        df_indi_bioenergy_def.to_excel(writer, sheet_name, startrow= row_indi_bio + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_indi_bio + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_indi_bio = df_indi_bioenergy_def.shape[0]
        column_df_indi_bio = df_indi_bioenergy_def.shape[1]
        
        
        worksheet.conditional_format(row_indi_bio + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_indi_bio + space_sub_title_df + row_df_indi_bio,
                                     row_offset + 1 + column_df_indi_bio,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_indi_bio + 1 + space_sub_title_df,
                                     row_offset,
                                     row_indi_bio + space_sub_title_df + row_df_indi_bio,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_indi_renew_shares_format)})  
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Individual Solar Heat (TJ)"
        row_indi_solar_heat = row_indi_bio + (row_df_indi_bio + 1) + space_sub_section #+1 df header
        worksheet.write(row_indi_solar_heat, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df individual renewable shares 
        space_sub_title_df = 1
        df_indi_solar_heat_def.to_excel(writer, sheet_name, startrow= row_indi_solar_heat + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_indi_solar_heat + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_indi_solar_heat = df_indi_solar_heat_def.shape[0]
        column_df_indi_solar_heat = df_indi_solar_heat_def.shape[1]
        
        
        worksheet.conditional_format(row_indi_solar_heat + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_indi_solar_heat + space_sub_title_df + row_df_indi_solar_heat,
                                     row_offset + 1 + column_df_indi_solar_heat,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_indi_solar_heat + 1 + space_sub_title_df,
                                     row_offset,
                                     row_indi_solar_heat + space_sub_title_df + row_df_indi_solar_heat,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_indi_renew_shares_format)})  
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Individual Geothermal (TJ)"
        row_indi_geo = row_indi_solar_heat + (row_df_indi_solar_heat + 1) + space_sub_section #+1 df header
        worksheet.write(row_indi_geo, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df individual renewable shares 
        space_sub_title_df = 1
        df_indi_geothermal_def.to_excel(writer, sheet_name, startrow= row_indi_geo + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_indi_geo + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_indi_geo = df_indi_geothermal_def.shape[0]
        column_df_indi_geo = df_indi_geothermal_def.shape[1]
        
        
        worksheet.conditional_format(row_indi_geo + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_indi_geo + space_sub_title_df + row_df_indi_geo,
                                     row_offset + 1 + column_df_indi_geo,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_indi_geo + 1 + space_sub_title_df,
                                     row_offset,
                                     row_indi_geo + space_sub_title_df + row_df_indi_geo,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_indi_renew_shares_format)})  
        
        
        
        # Writting sub title Heat in Industry
        space_section = 2
        sub_title = "Heat in Industry"
        row_heat_build = row_indi_geo + 1 + (row_df_indi_geo + 1) + space_section #+1 df header
        worksheet.write(row_heat_build, column_offset, sub_title, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_heat_build + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Industry heat
        space_sub_title_df = 1
        df_industry_heat_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_heat = df_industry_heat_def.shape[0]
        column_df_industry_heat = df_industry_heat_def.shape[1]
        

        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_industry_heat,
                                     row_offset + 1 + column_df_industry_heat,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_industry_heat,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_heat_format)})
        
        # Writting df Industry heat shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_industry_heat + 1) + space_sub_section
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))

        # Writting df Building consumption shares
        
        space_sub_title_df = 1
        df_industry_heat_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_heat_shares = df_industry_heat_shares_def.shape[0]
        column_df_industry_heat_shares = df_industry_heat_shares_def.shape[1]


        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_industry_heat_shares,
                                     row_offset + 1 + column_df_industry_heat_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_industry_heat_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_heat_shares_format)})  



        # Columns width
        num_columns_excel = column_df_industry_consump # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,65) # width of the first column
        worksheet.set_column(column_offset + 1,num_columns_excel,12) # width of the remaining columns
        

        # Save excel file
        # writer.save()
        writer.close()
        workbook.close()
                

    def cell_format(self,font, font_size, font_color, bcg_color, bold, border, align, adjust, numformat):

        # Definition of a dictionary with styling parameters.
        cell_format = {'font_name': font, 
                        'font_size': font_size,
                        'font_color': font_color, 
                        'bg_color': bcg_color,     
                        'bold': bold,
                        'border': border,                 
                        'valign': 'vcenter',       
                        'align': align,         
                        'text_wrap': adjust,  
                        'num_format': numformat}
        
        return cell_format
        
        
        
        
        
        
        
        
        
        
        
        
    