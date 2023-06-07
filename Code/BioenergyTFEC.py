# -*- coding: utf-8 -*-
"""
Created on Fri Mar 18 14:00:54 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Required Libraries------
# ////////////////////////////////

import pandas as pd

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class BioenergyTFEC:
    
    def calculate(self, df_adjusted_series_def, df_raw_def, year):
        
        self.adj_series = df_adjusted_series_def[year]
        self.raw_data = df_raw_def[year]
        
        ratio_DHC_ind = 49.40554
        print(f"Assumption: The ratio DHC Buildings for Industry is {ratio_DHC_ind}%")
        print(f"If this ratio needs adjustment please go to the BioenergyTFEC.py and modify the value of the variable ratio_DHC_ind")
        
        share_bio_heat_plants = 95
        print(f"Assumption: The share of heat plants that are bio is {share_bio_heat_plants}%")
        print(f"If this share needs adjustment please go to the BioenergyTFEC.py and SectoralDisconnect.py and modify the value of the variable share_bio_heat_plants")
    
        tfec = self.adj_series['TFEC (TJ)']
        tfec_trad_biomass = self.adj_series['TFEC (TJ) - Traditional biomass']
        bio_transport = self.raw_data["Biofuels transport"]
        bio_elec = self.adj_series["TFEC (TJ) - Electricity - Biopower"]
        bio_heat_industry = self.adj_series["TFEC (TJ) - Heat - Bioheat industry"]
        tfc_heat_renew = self.raw_data['Heat consumption (from heat plants) - Renewable']
        renew_heat_plants = (1-(ratio_DHC_ind/100))*tfc_heat_renew
        bio_heat_plants_industry = (share_bio_heat_plants/100)*renew_heat_plants
        total_bioheat_indus = renew_heat_plants + bio_heat_industry
        bio_heat_build = self.adj_series["TFEC (TJ) - Heat - Bioheat buildings"]
        other_renew_heat = (ratio_DHC_ind/100)*tfc_heat_renew
        bio_heat_plants_buildings = other_renew_heat*(share_bio_heat_plants/100)
        total_bioheat_build = bio_heat_build + other_renew_heat
        modern_bioenergy = total_bioheat_build + total_bioheat_indus + bio_transport + bio_elec
        non_biomass = tfec - modern_bioenergy - tfec_trad_biomass
        
        bioenergy_tfec = [tfec,
                          non_biomass,
                          tfec_trad_biomass,
                          total_bioheat_build,
                          total_bioheat_indus,
                          bio_transport,
                          bio_elec,
                          modern_bioenergy]
                          
                          
        return bioenergy_tfec                   
                          
                          
    def build(self, df_adjusted_series_def, df_raw_def, year):
        
        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////
        
        
        bioenergy_tfec_variables = ["Global Final Energy Consumption",
                                    "Non-biomass",
                                    "Traditional biomass",
                                    "Heat, buildings (incl. district heat)",
                                    "Heat, industry (incl. district heat)",
                                    "Transport",
                                    "Electricity",
                                    "Modern bioenergy"]
        
        bioenergy_tfec_values = self.calculate(df_adjusted_series_def, df_raw_def, year)
        data = {"Variable": bioenergy_tfec_variables, year: bioenergy_tfec_values}
        df_bioenergy_tfec = pd.DataFrame(data)
        df_bioenergy_tfec.set_index("Variable", drop=True, inplace=True)
        
        return df_bioenergy_tfec
        

        
        
        