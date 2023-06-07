# -*- coding: utf-8 -*-
"""
Created on Sat Feb 19 14:24:56 2022

@author: Nicolas Achury
"""
# ////////////////////////////////
# -------Requiered Libraries------
# ////////////////////////////////

import pandas as pd

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////

class HeatBio:
    
    def calculate(self, df, df_nonOECD, is_OECD,  year, country_name):
        
        self.year = year
        self.data = df
        self.data_nonOECD = df_nonOECD
        
        # /////////////////////////////////////////////////////////
        # ---------------Fetch raw data ------------------
        # /////////////////////////////////////////////////////////
        
        
        # Industry
        ind_total_renew_direct = self.data["Memo: Renewables"]["Industry"]
        ind_geo = self.data["Geothermal"]["Industry"]
        ind_solar_ther = self.data["Solar thermal"]["Industry"]
        ind_bioenergy_direct = ind_total_renew_direct - ind_geo - ind_solar_ther
        
        # Agriculture
        agri_total_renew_direct = self.data["Memo: Renewables"]["Agriculture/forestry"]
        agri_geo = self.data["Geothermal"]["Agriculture/forestry"]
        agri_solar_ther = self.data["Solar thermal"]["Agriculture/forestry"]
        agri_bioenergy_direct = agri_total_renew_direct - agri_geo - agri_solar_ther
        
        # Fishing
        fishing_total_renew_direct = self.data["Memo: Renewables"]["Fishing"]
        fishing_geo = self.data["Geothermal"]["Fishing"]
        fishing_solar_ther = self.data["Solar thermal"]["Fishing"]
        fishing_bioenergy_direct = fishing_total_renew_direct - fishing_geo - fishing_solar_ther
        
        # Bioenergy in residential
        if is_OECD:
            bio_res_trad_biomass = 0
        elif country_name == "world":
            bio_res_trad_biomass = self.data_nonOECD["Primary solid biofuels"]["Residential"] + self.data_nonOECD["Charcoal"]["Residential"]
        else:
            bio_res_trad_biomass = self.data["Primary solid biofuels"]["Residential"] + self.data["Charcoal"]["Residential"]
        
        
        
        
        
        
        bio_res_muni_waste = self.data["Municipal waste (renewable)"]["Residential"]
        bio_res_prim_solid_biofuels = self.data["Primary solid biofuels"]["Residential"]
        bio_res_biogas = self.data["Biogases"]["Residential"]
        bio_res_biogasoline = self.data["Biogasoline"]["Residential"]
        bio_res_biodiesel = self.data["Biodiesels"]["Residential"]
        bio_res_other_biofuels = self.data["Other liquid biofuels"]["Residential"]  
        bio_res_charcoal = self.data["Charcoal"]["Residential"]
        
        # Bioenergy in commercial
        bio_commer_muni_waste = self.data["Municipal waste (renewable)"]["Commercial and public services"]
        bio_commer_prim_solid_biofuels = self.data["Primary solid biofuels"]["Commercial and public services"]
        bio_commer_biogas = self.data["Biogases"]["Commercial and public services"]
        bio_commer_biogasoline = self.data["Biogasoline"]["Commercial and public services"]
        bio_commer_biodiesel = self.data["Biodiesels"]["Commercial and public services"]
        bio_commer_other_biofuels = self.data["Other liquid biofuels"]["Commercial and public services"]  
        bio_commer_charcoal = self.data["Charcoal"]["Commercial and public services"]
        
        # Bioenergy in non-specified
        bio_nonspec_muni_waste = self.data["Municipal waste (renewable)"]["Final consumption not elsewhere specified"]
        bio_nonspec_prim_solid_biofuels = self.data["Primary solid biofuels"]["Final consumption not elsewhere specified"]
        bio_nonspec_biogas = self.data["Biogases"]["Final consumption not elsewhere specified"]
        bio_nonspec_biogasoline = self.data["Biogasoline"]["Final consumption not elsewhere specified"]
        bio_nonspec_biodiesel = self.data["Biodiesels"]["Final consumption not elsewhere specified"]
        bio_nonspec_other_biofuels = self.data["Other liquid biofuels"]["Final consumption not elsewhere specified"]  
        bio_nonspec_charcoal = self.data["Charcoal"]["Final consumption not elsewhere specified"]

        
        # /////////////////////////////////////////////////////////
        # ---------------Calculate from raw data ------------------
        # /////////////////////////////////////////////////////////
        
        # Industry + Agriculture 
        ind_agri_total_renew_direct = ind_total_renew_direct + agri_total_renew_direct + fishing_total_renew_direct
        ind_agri_bioenergy_direct = ind_bioenergy_direct + agri_bioenergy_direct + fishing_bioenergy_direct
        ind_agri_geo = ind_geo + agri_geo + fishing_geo
        ind_agri_solar_ther = ind_solar_ther + agri_solar_ther + fishing_solar_ther
        
        # Modern Bioheat in buildings
        a = bio_res_muni_waste + bio_res_prim_solid_biofuels + bio_res_biogas + bio_res_biogasoline + bio_res_biodiesel + bio_res_other_biofuels + bio_res_charcoal
        b = bio_commer_muni_waste + bio_commer_prim_solid_biofuels + bio_commer_biogas + bio_commer_biogasoline + bio_commer_biodiesel + bio_commer_other_biofuels + bio_commer_charcoal
        c = bio_nonspec_muni_waste + bio_nonspec_prim_solid_biofuels + bio_nonspec_biogas + bio_nonspec_biogasoline + bio_nonspec_biodiesel + bio_nonspec_other_biofuels + bio_nonspec_charcoal
        modern_bio_heat_build = a + b + c - bio_res_trad_biomass
        
        
        values_heat_bio = [ind_agri_total_renew_direct,
                           ind_agri_bioenergy_direct,
                           ind_agri_geo,
                           ind_agri_solar_ther,
                           ind_total_renew_direct,
                           ind_bioenergy_direct,
                           ind_geo,
                           ind_solar_ther,
                           agri_total_renew_direct,
                           agri_bioenergy_direct,
                           agri_geo,
                           agri_solar_ther,
                           fishing_total_renew_direct,
                           fishing_bioenergy_direct,
                           fishing_geo,
                           fishing_solar_ther,
                           modern_bio_heat_build,
                           bio_res_trad_biomass,
                           bio_res_muni_waste,
                           bio_res_prim_solid_biofuels,
                           bio_res_biogas,
                           bio_res_biogasoline,
                           bio_res_biodiesel,
                           bio_res_other_biofuels,
                           bio_res_charcoal,
                           bio_commer_muni_waste,
                           bio_commer_prim_solid_biofuels,
                           bio_commer_biogas,
                           bio_commer_biogasoline,
                           bio_commer_biodiesel,
                           bio_commer_other_biofuels,
                           bio_commer_charcoal,
                           bio_nonspec_muni_waste,
                           bio_nonspec_prim_solid_biofuels,
                           bio_nonspec_biogas,
                           bio_nonspec_biogasoline,
                           bio_nonspec_biodiesel,
                           bio_nonspec_other_biofuels,
                           bio_nonspec_charcoal]
                
            
        return values_heat_bio    
            
            

    def build(self, df, df_nonOECD, is_OECD, year, country_name):
        
        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////
        
        variables_heat_bio = ['Industry and agriculture (TJ) - Total renewable direct use',
                              'Industry and agriculture (TJ) - Bioenergy direct use',
                              'Industry and agriculture (TJ) - Geothermal direct use',
                              'Industry and agriculture (TJ) - Solar thermal direct use',
                              'Industry (TJ) - Total renewable direct use',
                              'Industry (TJ) - Bioenergy direct use',
                              'Industry (TJ) - Geothermal direct use',
                              'Industry (TJ) - Solar thermal direct use',
                              'Agriculture (TJ) - Total renewable direct use',
                              'Agriculture (TJ) - Bioenergy direct use',
                              'Agriculture (TJ) - Geothermal direct use',
                              'Agriculture (TJ) - Solar thermal direct use',
                              'Fishing (TJ) - Total renewable direct use',
                              'Fishing (TJ) - Bioenergy direct use',
                              'Fishing (TJ) - Geothermal direct use',
                              'Fishing (TJ) - Solar thermal direct use',
                              'Modern bioheat in buildings (TJ)',
                              'Bioenergy in residential (TJ) - Traditional biomass',
                              'Bioenergy in residential (TJ) - Municipal waste (renewable)',
                              'Bioenergy in residential (TJ) - Primary solid biofuels',
                              'Bioenergy in residential (TJ) - Biogases',
                              'Bioenergy in residential (TJ) - Biogasoline',
                              'Bioenergy in residential (TJ) - Biodiesel',
                              'Bioenergy in residential (TJ) - Other liq biofuels',
                              'Bioenergy in residential (TJ) - Charcoal',
                              'Bioenergy in commercial (TJ) - Municipal waste (renewable)',
                              'Bioenergy in commercial (TJ) - Primary solid biofuels',
                              'Bioenergy in commercial (TJ) - Biogases',
                              'Bioenergy in commercial (TJ) - Biogasoline',
                              'Bioenergy in commercial (TJ) - Biodiesel',
                              'Bioenergy in commercial (TJ) - Other liq biofuels',
                              'Bioenergy in commercial (TJ) - Charcoal',
                              'Bioenergy in non-specified (TJ) - Municipal waste (renewable)',
                              'Bioenergy in non-specified (TJ) - Primary solid biofuels',
                              'Bioenergy in non-specified (TJ) - Biogases',
                              'Bioenergy in non-specified (TJ) - Biogasoline',
                              'Bioenergy in non-specified (TJ) - Biodiesel',
                              'Bioenergy in non-specified (TJ) - Other liq biofuels',
                              'Bioenergy in non-specified (TJ) - Charcoal']
        
        
        
        values_heat_bio = self.calculate(df, df_nonOECD, is_OECD, year, country_name)
        data = {"Variable": variables_heat_bio, year: values_heat_bio}
        df_series = pd.DataFrame(data)
        df_series.set_index("Variable", drop=True, inplace=True)

        return df_series
        
        
# if __name__ == "__main__":
#     from DataManager import DataManager
#     d = DataManager()
#     h = HeatBio()
#     df = d.import_data("wld", 2019)
#     dfNonOECD = d.import_data("nonOECD", 2019)
#     hola = h.build(df, dfNonOECD, 2019)


        

    
    
    