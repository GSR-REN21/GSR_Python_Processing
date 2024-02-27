# -*- coding: utf-8 -*-
"""
Created on Tue Feb  8 21:06:23 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Requiered Libraries------
# ////////////////////////////////

import numpy as np
import pandas as pd

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class RawSeries:

    def calculate(self, df, df_nonOECD, df_heat_bio, is_OECD, year, country_name):

        self.year = year
        self.data = df
        self.data_nonOECD = df_nonOECD
        self.data_heat_bio = df_heat_bio

        # /////////////////////////////////////////////////////////
        # ---------------Fetch from raw data ------------------
        # /////////////////////////////////////////////////////////

        # Total final consumption
        tfc = self.data["Total"]["Total final consumption"]
        tfc_renew = self.data["Memo: Renewables"]["Total final consumption"]
        tfc_elec = self.data["Electricity"]["Total final consumption"]
        tfc_heat = self.data["Heat"]["Total final consumption"]

        # Non-energy-use
        non_enery_use = self.data["Total"]["Non-energy use"]

        # Electricity output
        ele_out = self.data["Total"]["Electricity output (GWh)"]
        ele_out_nuclear = self.data["Nuclear"]["Electricity output (GWh)"]
        ele_out_renew = self.data["Memo: Renewables"]["Electricity output (GWh)"]
        ele_out_hydro = self.data["Hydro"]["Electricity output (GWh)"]
        ele_out_geo = self.data["Geothermal"]["Electricity output (GWh)"]
        ele_out_pv = self.data["Solar photovoltaics"]["Electricity output (GWh)"]
        ele_out_csp = self.data["Solar thermal"]["Electricity output (GWh)"]
        ele_out_ocean = self.data["Tide, wave and ocean"]["Electricity output (GWh)"]
        ele_out_wind = self.data["Wind"]["Electricity output (GWh)"]

        # Biopower
        ele_out_mun_waste = self.data["Municipal waste (renewable)"]["Electricity output (GWh)"]
        ele_out_prim_solid_bio = self.data[
            "Primary solid biofuels"]["Electricity output (GWh)"]
        ele_out_biogas = self.data["Biogases"]["Electricity output (GWh)"]
        ele_out_biogasoline = self.data["Biogasoline"]["Electricity output (GWh)"]
        ele_out_biodiesel = self.data["Biodiesels"]["Electricity output (GWh)"]
        ele_out_other_biofuel = self.data[
            "Other liquid biofuels"]["Electricity output (GWh)"]

        # Heat production
        heat_out = self.data["Total"]["Heat output"]
        heat_out_nuclear = self.data["Nuclear"]["Heat output"]
        heat_out_renew = self.data["Memo: Renewables"]["Heat output"]

        # Traditional biomas

        if is_OECD:
            trad_biomass_solid_reside = 0
            trad_biomass_charcoal_reside = 0
            trad_biomass = 0
        elif country_name == "world":
            trad_biomass_solid_reside = self.data_nonOECD["Primary solid biofuels"]["Residential"]
            trad_biomass_charcoal_reside = self.data_nonOECD["Charcoal"]["Residential"]
            trad_biomass = trad_biomass_solid_reside + trad_biomass_charcoal_reside
        else:
            trad_biomass_solid_reside = self.data["Primary solid biofuels"]["Residential"]
            trad_biomass_charcoal_reside = self.data["Charcoal"]["Residential"]
            trad_biomass = trad_biomass_solid_reside + trad_biomass_charcoal_reside            


        # Modern renewable heat
        # heat_renew = np.nan
        
        direct_renew_indus_agri = self.data_heat_bio[year]["Industry and agriculture (TJ) - Total renewable direct use"]
        direct_geo_indus_agri = self.data_heat_bio[year]["Industry and agriculture (TJ) - Geothermal direct use"]
        direct_csp_indus_agri = self.data_heat_bio[year]["Industry and agriculture (TJ) - Solar thermal direct use"]
        bioenergy_indus_agri = direct_renew_indus_agri - direct_geo_indus_agri - direct_csp_indus_agri
        
        heat_geo = self.data["Geothermal"]["Total final consumption"]
        heat_solar = self.data["Solar thermal"]["Total final consumption"]

        # Biofuels transport
        trans_prim_solid_bio = self.data["Primary solid biofuels"]["Transport"]
        trans_biogas = self.data["Biogases"]["Transport"]
        trans_biogasoline = self.data["Biogasoline"]["Transport"]
        trans_biodiesel = self.data["Biodiesels"]["Transport"]
        trans_other_biofuel = self.data["Other liquid biofuels"]["Transport"]

        # /////////////////////////////////////////////////////////
        # ---------------Calculate from raw data ------------------
        # /////////////////////////////////////////////////////////

        # Electricity output
        ele_out_nuclear_share = ele_out_nuclear/ele_out
        ele_out_renew_share = ele_out_renew/ele_out

        # Biopower
        ele_out_bio = ele_out_mun_waste + ele_out_prim_solid_bio + ele_out_biogas + \
            ele_out_biogasoline + ele_out_biodiesel + ele_out_other_biofuel

        # Heat production
        heat_out_nuclear_share = heat_out_nuclear/heat_out
        heat_out_renew_share = heat_out_renew/heat_out

        # Total final consumption
        tfc_elec_nuclear = tfc_elec*ele_out_nuclear_share
        tfc_elec_renew = tfc_elec*ele_out_renew_share
        tfc_heat_nuclear = tfc_heat*heat_out_nuclear_share
        tfc_heat_renew = tfc_heat*heat_out_renew_share

        # Biofuels transport
        trans_biofuels = trans_prim_solid_bio + trans_biogas + \
            trans_biogasoline + trans_biodiesel + trans_other_biofuel
            
            
        a = tfc_renew + tfc_elec_renew + tfc_heat_renew
        b = tfc_elec_renew
        c = trad_biomass
        d = bioenergy_indus_agri
        e = heat_geo
        f = heat_solar
        g = trans_biofuels
        h = tfc_heat_renew
        
        bioenergy_buildings = a-b-c-d-e-f-g-h

        values_raw_data = [tfc,
                           tfc_renew,
                           tfc_elec,
                           tfc_elec_nuclear,
                           tfc_elec_renew,
                           tfc_heat,
                           tfc_heat_nuclear,
                           tfc_heat_renew,
                           non_enery_use,
                           ele_out,
                           ele_out_nuclear,
                           ele_out_nuclear_share,
                           ele_out_renew,
                           ele_out_renew_share,
                           ele_out_hydro,
                           ele_out_geo,
                           ele_out_pv,
                           ele_out_csp,
                           ele_out_ocean,
                           ele_out_wind,
                           ele_out_bio,
                           ele_out_mun_waste,
                           ele_out_prim_solid_bio,
                           ele_out_biogas,
                           ele_out_biogasoline,
                           ele_out_biodiesel,
                           ele_out_other_biofuel,
                           heat_out,
                           heat_out_nuclear,
                           heat_out_nuclear_share,
                           heat_out_renew,
                           heat_out_renew_share,
                           trad_biomass,
                           trad_biomass_solid_reside,
                           trad_biomass_charcoal_reside,
                           bioenergy_indus_agri,
                           direct_renew_indus_agri,
                           direct_geo_indus_agri,
                           direct_csp_indus_agri,
                           bioenergy_buildings,
                           heat_geo,
                           heat_solar,
                           trans_biofuels,
                           trans_prim_solid_bio,
                           trans_biogas,
                           trans_biogasoline,
                           trans_biodiesel,
                           trans_other_biofuel]

        return values_raw_data

    def build(self, df, df_nonOECD, df_heat_bio, is_OECD, year, country_name):

        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////

        variables_raw_data = ['Total final consumption',
                              'Total final consumption - Renewable',
                              'Electricity consumption',
                              'Electricity consumption - Nuclear',
                              'Electricity consumption - Renewable',
                              'Heat consumption (from heat plants)',
                              'Heat consumption (from heat plants) - Nuclear',
                              'Heat consumption (from heat plants) - Renewable',
                              'Non-energy use',
                              'Electricity Output (GWh)',
                              'Electricity Output (GWh) - Nuclear',
                              'Electricity Output (GWh) - Nuclear - Share(%)',
                              'Electricity Output (GWh) - Renewable',
                              'Electricity Output (GWh) - Renewable - Share(%)',
                              'Electricity Output (GWh) - Hydropower',
                              'Electricity Output (GWh) - Geothermal',
                              'Electricity Output (GWh) - Solar PV',
                              'Electricity Output (GWh) - CSP',
                              'Electricity Output (GWh) - Ocean',
                              'Electricity Output (GWh) - Wind',
                              'Electricity Output (GWh) - Biopower',
                              'Electricity Output (GWh) - Biopower - Municipal waste (renewable)',
                              'Electricity Output (GWh) - Biopower - Primary solid biofuels',
                              'Electricity Output (GWh) - Biopower - Biogases',
                              'Electricity Output (GWh) - Biopower - Biogasoline',
                              'Electricity Output (GWh) - Biopower - Biodiesels',
                              'Electricity Output (GWh) - Biopower - Other liquid biofuels',
                              'Heat production, heat plants (TJ)',
                              'Heat production, heat plants (TJ) - Nuclear',
                              'Heat production, heat plants (TJ) - Nuclear - Share(%)',
                              'Heat production, heat plants (TJ) - Renewable',
                              'Heat production, heat plants (TJ) - Renewable - Share(%)',
                              'Traditional Biomass (TJ)',
                              'Traditional Biomass (TJ) - Solid biomass, residential, non-OECD',
                              'Traditional Biomass (TJ) - Charcoal, residential, non-OECD',
                              'Modern renewable heat (TJ) - Bioenergy industry and agriculture',
                              'Modern renewable heat (TJ) - Bioenergy industry and agriculture - Renewable direct ',
                              'Modern renewable heat (TJ) - Bioenergy industry and agriculture - Geothermal direct ',
                              'Modern renewable heat (TJ) - Bioenergy industry and agriculture - Solar Thermal direct ',
                              'Modern renewable heat (TJ) - Bioenergy buildings',
                              'Modern renewable heat (TJ) - Geothermal heat',
                              'Modern renewable heat (TJ) - Solar heat',
                              'Biofuels transport',
                              'Biofuels transport - Primary solid biofuels',
                              'Biofuels transport - Biogases',
                              'Biofuels transport - Biogasoline',
                              'Biofuels transport - Biodiesels',
                              'Biofuels transport - Other liquid biofuels',]

        values_raw_data = self.calculate(df, df_nonOECD, df_heat_bio, is_OECD, year, country_name)
        data = {"Variable": variables_raw_data, year: values_raw_data}
        df_series = pd.DataFrame(data)
        df_series.set_index("Variable", drop=True, inplace=True)

        return df_series


# if __name__ == "__main__":
#     from DataManager import DataManager
#     from HeatBio import HeatBio

#     d = DataManager()
#     h_b = HeatBio()
#     r_s = RawSeries()
    
#     df = d.import_data("wld", 2019)
#     df_nonOECD = d.import_data("nonOECD", 2019)
    
#     df_heat_bio = h_b.build(df, df_nonOECD, 2019)
#     df_raw = r_s.build(df, df_nonOECD,df_heat_bio, 2019)
