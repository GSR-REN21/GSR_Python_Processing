# -*- coding: utf-8 -*-
"""
Created on Sun Feb 20 15:12:11 2022

@author: Nicolas Achury
"""


import pandas as pd

# Technology-specific electricity use adjustment


class ElectricityUseAdjustment():
    
    
    def industry_own_use_losses(self,df):
        
        self.data = df
        
        imports = self.data["Electricity"]["Imports"]
        exports = self.data["Electricity"]["Exports"]
        stat_diff = self.data["Electricity"]["Statistical differences"]
        transfor_processes = self.data["Electricity"]["Transformation processes"]
        energy_industry_own_use = self.data["Electricity"]["Energy industry own use"]
        losses = self.data["Electricity"]["Losses"]
        
        total_energy_industry_own_use =  imports + exports + stat_diff + transfor_processes
        energy_industry_own_losses_share = energy_industry_own_use/total_energy_industry_own_use
        losses_share = losses/total_energy_industry_own_use    
    
        return total_energy_industry_own_use,energy_industry_own_losses_share,losses_share
    
    
    def own_use_energy_category(self, df, year, total_energy_industry_own_use):
        
        # /////////////////////////////////////////////////////////
        # ---------------Fetch from raw data ------------------
        # /////////////////////////////////////////////////////////

        # There are two "Blast furnaces", one for transformation processes in
        # total energy supply and the other one for energy industry own use
        # according to the data structure, it is always the latter.
        # The same happens with gas works, coke ovens, patent fuel plants,
        # oil refineries, coal liquefaction, gas to liquids plants,
        # charcoal production plants
        
        self.data = df

        
        coal_mines = self.data["Electricity"]["Coal mines"]
        oil_gas_extraction = self.data["Electricity"]["Oil and gas extraction"]
        blast_furnaces = self.data["Electricity"]["Blast furnaces"][1]
        gas_works = self.data["Electricity"]["Gas works"][1]
        gasifi_plants_bio= self.data["Electricity"]["Gasification plants for biogases"] 
        coke_ovens = self.data["Electricity"]["Coke ovens"][1]
        patent_fuel_plants = self.data["Electricity"]["Patent fuel plants"][1]   
        briquette_plants = self.data["Electricity"]["BKB/peat briquette plants"][1]
        oil_refineries = self.data["Electricity"]["Oil refineries"][1]
        coal_liquefaction = self.data["Electricity"]["Coal liquefaction plants"][1]
        liquefac_regasif = self.data["Electricity"]["Liquefaction (LNG) / regasification plants"]
        gas_to_liqui = self.data["Electricity"]["Gas-to-liquids (GTL) plants"][1]
        own_use_chp_heat = self.data["Electricity"]["Own use in electricity, CHP and heat plants"]
        pumped_storage = self.data["Electricity"]["Pumped storage plants"]
        nuclear_industry = self.data["Electricity"]["Nuclear industry"]
        charcoal_prod = self.data["Electricity"]["Charcoal production plants"][1]
        non_specified = self.data["Electricity"]["Non-specified (energy)"]
        
        # /////////////////////////////////////////////////////////
        # ---------------Compute Categories ------------------
        # /////////////////////////////////////////////////////////
        
        fossil_specific = coal_mines + oil_gas_extraction + gas_works \
                        + patent_fuel_plants + briquette_plants + oil_refineries \
                        + coal_liquefaction + liquefac_regasif + gas_to_liqui                
        nuclear_specific = nuclear_industry
        biomass_specific = gasifi_plants_bio + charcoal_prod
        hydro_specific = pumped_storage
        all_else = blast_furnaces + coke_ovens + non_specified
        net_gross = own_use_chp_heat
        
        
        variables_categories = ['Fossil-specific',
                                'Nuclear-specific',
                                'Biomass-specific',
                                'Hydro-specific',
                                'All else, except net/gross',
                                'net/gross']
        
        values_categories = [fossil_specific,
                             nuclear_specific,
                             biomass_specific,
                             hydro_specific,
                             all_else,
                             net_gross]
                             

        data = {"Category": variables_categories, f"Energy own use by category {year}": values_categories}
        df_own_use_category = pd.DataFrame(data)
        df_own_use_category.set_index("Category", drop=True, inplace=True)
        
        # Calculate the share of losses
        df_own_use_category[f"Share of losses {year}"] = df_own_use_category[f"Energy own use by category {year}"]/total_energy_industry_own_use

        return df_own_use_category
    
    
    
    def conversion_factors(self):
        
        
        variables_conv_factors = ['Hydro',
                                  'Nuclear, geo, CSP',
                                  'Other thermal']

        values_conv_factors = [-0.01,
                               -0.06,
                               -0.07]
        
        
        data = {"Technology": variables_conv_factors, "Conversion Factor": values_conv_factors}
        df_conv_factors = pd.DataFrame(data)
        df_conv_factors.set_index("Technology", drop=True, inplace=True)
        
        return df_conv_factors
    
    
    def build_adjustment_factors(self, df, year):
        
        
        total_energy_industry_own_use,energy_industry_own_losses_share,losses_share = self.industry_own_use_losses(df)
        df_conv_factors = self.conversion_factors()
        df_own_use_category = self.own_use_energy_category(df, year, total_energy_industry_own_use)
        
        
        hydro_adjust_fact = -(df_conv_factors["Conversion Factor"]["Hydro"]+ \
                            df_own_use_category[f"Share of losses {year}"]['Hydro-specific'] + \
                            losses_share)
        
        geo_adjust_fact = -(df_conv_factors["Conversion Factor"]["Nuclear, geo, CSP"]+ \
                            df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                            losses_share)
            
        solarpv_adjust_fact = -(df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                                losses_share)
            
        csp_adjust_fact = -(df_conv_factors["Conversion Factor"]['Nuclear, geo, CSP']+ \
                            df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                            losses_share)
            
        ocean_adjust_fact = -(df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                              losses_share)
        
        wind_adjust_fact = -(df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                             losses_share)
        
        biopower_adjust_fact = -(df_conv_factors["Conversion Factor"]["Other thermal"]+ \
                                 df_own_use_category[f"Share of losses {year}"]['Biomass-specific']+ \
                                 df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                                 losses_share)
        
        nuclear_adjust_fact = -(df_conv_factors["Conversion Factor"]['Nuclear, geo, CSP']+ \
                                df_own_use_category[f"Share of losses {year}"]['All else, except net/gross'] + \
                                losses_share)
        
            
            
        variables_adjustment_factors = ['Hydropower',
                                        'Geothermal',
                                        'Solar PV',
                                        'CSP',
                                        'Ocean',
                                        'Wind',
                                        'Biopower',
                                        'Nuclear']
        
        values_adjustment_factors = [hydro_adjust_fact,
                                     geo_adjust_fact,
                                     solarpv_adjust_fact,
                                     csp_adjust_fact,
                                     ocean_adjust_fact,
                                     wind_adjust_fact,
                                     biopower_adjust_fact,
                                     nuclear_adjust_fact]
        
        data = {"Adjustment for own use and losses per technology": variables_adjustment_factors, f"Adjustment factor {year}": values_adjustment_factors}
        df_adjustment_factors = pd.DataFrame(data)
        df_adjustment_factors.set_index("Adjustment for own use and losses per technology", drop=True, inplace=True)
        df_adjustment_factors[f"1 - Adjustment factor {year}"] = 1 - df_adjustment_factors[f"Adjustment factor {year}"]
        
        
        return(df_adjustment_factors)
    
    
if __name__ == "__main__":
    
    
    from DataManager import DataManager
    d = DataManager()
    e_u_a = ElectricityUseAdjustment()
    
    df = d.import_data("wld", 2019)   
    adjustments = e_u_a.build_adjustment_factors(df, 2019)    
        
        