# -*- coding: utf-8 -*-
"""
Created on Thu Feb 10 21:45:31 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Required Libraries------
# ////////////////////////////////

from RawSeries import RawSeries
from DataManager import DataManager
from HeatBio import HeatBio
from ElectricityUseAdjustment import ElectricityUseAdjustment
from AdjustedSeries import AdjustedSeries
from SectoralDisconnect import SectoralDisconnect
# from BioenergyTFEC import BioenergyTFEC
from Economy import Economy
from country import Country
from Power import Power
from Heat import Heat
from Transport import Transport
from Buildings import Buildings
from EndSector import EndUse
from Industry import Industry
from CreateRenewableElectrictyHeat import CreateRenewableElectrictyHeat
from Agriculture import Agriculture
from Projection_n_1 import Projection
from Regional import Regional
from Check_Full_Data_WorldBank import Check_Full_Data_WorldBank
from Batch_Summary import Batch_Summary
import pandas as pd
import numpy as np
import traceback
import time
from datetime import datetime



# ////////////////////////////////
# -------------Main---------------
# ////////////////////////////////

if __name__ == "__main__":
    
    
    start_time = datetime.now()
    print(" ------------------   RENWeB   --------------------")
    print(" -------- World Energy Balances Analysis ----------")
    print(" --------------        REN21        ---------------")
    print(f"Starting time        : {start_time}")



    # Import classes
    d = DataManager()
    r_s = RawSeries()
    h_b = HeatBio()
    e_a = ElectricityUseAdjustment()
    a_s = AdjustedSeries()
    s_d = SectoralDisconnect()
    # b_t = BioenergyTFEC()
    e = Economy()
    c = Country()
    p = Power()
    h = Heat()
    t = Transport()
    b = Buildings()
    e_u = EndUse()
    e_h = CreateRenewableElectrictyHeat()
    i = Industry()
    a = Agriculture()
    p_n = Projection()
    r = Regional()
    s = Batch_Summary()
    WB = Check_Full_Data_WorldBank()
            
        
    # Dataframe for incomplete WB data
    df_incomplete_countries = pd.DataFrame(columns=["Country"])
    
    
    # ////////////////////////////////////////////////////////////////////////
    # Read input parameters    
    # ////////////////////////////////////////////////////////////////////////
    
    print("-------------------------------------------")
    print(f"General parameters:")

    nonOECD_name = "nonOECD"
    
    df_input_parameters = d.read_input_parameters()
    # Setting parameters
    # Years
    start_year = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Start Year"][df_input_parameters.columns[1]].values[0]
    start_year = int(start_year)
    stop_year = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="End Year"][df_input_parameters.columns[1]].values[0]
    stop_year = int(stop_year)
    
    # Export
    want_to_export = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Export"][df_input_parameters.columns[1]].values[0]
    
    # Calculate region
    calculate_region = False
    create_projection = False
    projection_year = np.nan
    
    
    
    aggrupation = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Aggrupation"][df_input_parameters.columns[1]].values[0]
    
    if aggrupation not in ["Country-level", "World"]:
        # Calculate region
        calculate_region = True
        
        if aggrupation in ["G7", "G20", "EU"]:
            region_to_calculate = 1
            region_to_select_from = aggrupation
            
        elif aggrupation == "Continent-level":
            region_to_calculate = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Continent name"][df_input_parameters.columns[1]].values[0]
            region_to_select_from = "Continent"
            
        elif aggrupation == "Batch Run":
            region_to_calculate = True
            region_to_select_from = "Batch_Run"
        
        else:
            region_to_calculate = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Region selection"][df_input_parameters.columns[1]].values[0]
            region_to_select_from = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Region type"][df_input_parameters.columns[1]].values[0]
        
    else:
        if aggrupation == "World":
            country_code = "WLD"
            create_projection = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Create projection"][df_input_parameters.columns[1]].values[0]
            projection_year = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Projection year"][df_input_parameters.columns[1]].values[0]
        else:
            country_code = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Country code"][df_input_parameters.columns[1]].values[0]



    # ////////////////////////////////////////////////////////////////////////
    # Read Metrics for Batch Run Summary   
    # //////////////////////////////////////////////////////////////////////// 
    
    batch_summary = df_input_parameters[df_input_parameters[df_input_parameters.columns[0]]=="Export batch summary"][df_input_parameters.columns[1]].values[0]
    if batch_summary == True:
        df_metrics = d.read_metrics()


    # ////////////////////////////////////////////////////////////////////////
    # Read regional classification   
    # //////////////////////////////////////////////////////////////////////// 
    
    df_regional_clasi = d.read_regional_clasification()
    
    if calculate_region:
        
        if region_to_select_from not in ["G7", "G20", "EU"]:
        
            # Filter regional classification according to the selected region
            index = df_regional_clasi[region_to_select_from] == region_to_calculate
            df_regional_clasi_t = df_regional_clasi[index].copy()
            l_countries_to_calculate = list(df_regional_clasi_t["ISO3"])
            
        else:
            
            # Filter regional classification according to the selected region
            index = df_regional_clasi[region_to_select_from] == 1
            df_regional_clasi_t = df_regional_clasi[index].copy()
            l_countries_to_calculate = list(df_regional_clasi_t["ISO3"])
            
            
    else:
        l_countries_to_calculate = [country_code]
        
        
        
    # ////////////////////////////////////////////////////////////////////////
    # Projection data   
    # //////////////////////////////////////////////////////////////////////// 
    
    if create_projection:
        df_data_projection = d.read_projection()
        
        
    # ////////////////////////////////////////////////////////////////////////
    # Electricity for heat per country 
    # //////////////////////////////////////////////////////////////////////// 
        
    df_elec_heat_country = d.read_electricity_heat_country()
    
    
    # ////////////////////////////////////////////////////////////////////////
    # Renewable electricity for heat per country 
    # //////////////////////////////////////////////////////////////////////// 
        
    df_elec_heat_world = d.read_electricity_heat_world()
    
    
    print(f"Start year                        : {start_year}")
    print(f"End Year                          : {stop_year}")
    print(f"Aggrupation                       : {aggrupation}")
    
    if aggrupation == "Country-level":
        print(f"Country to calculate              : {country_code}")
    elif aggrupation == "Regional-level":
        print(f"Region to calculate               : {region_to_calculate}")
    elif aggrupation == "Continent-level":
        print(f"Continent to calculate            : {region_to_calculate}")
    elif aggrupation == "World":
        print(f"Region to calculate               : World")
        print(f"Create projection                 : {create_projection}")
    elif aggrupation == "Batch Run":
        print(f"Country to calculate              : According to list")
    else: 
        print(f"Economic block to calculate       : {region_to_select_from}")
    
    print(f"Export results                    : {want_to_export}")
        
        
         
    # ////////////////////////////////////////////////////////////////////////
    # Run calculation
    # ////////////////////////////////////////////////////////////////////////     
    
    
    print("-------------------------------------------")
    print(f"Calculating...")
    
    
    # l_country_names = ["argentina", "australia", "austria", "belgium"]
    # # Export Batch Summary
    # if batch_summary == True and aggrupation == "Batch Run":
    #     print("-------------------------------------------")
    #     print("Exporting batch summary...")
    #     dict_summary_country = s.produce_summary(l_country_names, l_countries_to_calculate, df_metrics, start_year, stop_year)
        
       
        
       
    
    l_country_names = []

    for country_count, code in enumerate(l_countries_to_calculate):
        
        try:            
            country_code = code
            # Is OECD?
            is_OECD = c.is_oecd(country_code)
        
            # Create dataframes to concatenate info for Economy
            df_econo_para_def = pd.DataFrame()
            df_tfec_def = pd.DataFrame()
            df_tfec_modern_renew_def = pd.DataFrame()
            df_shares_def = pd.DataFrame()
            df_share_tfec_modern_renew = pd.DataFrame()
            df_sector_disconnected_def = pd.DataFrame()
            df_electricity_s_d_def = pd.DataFrame()
            df_transport_s_d_def = pd.DataFrame()
            df_heat_s_d_def = pd.DataFrame()
            df_tfec_end_use_def = pd.DataFrame()
            df_share_end_use_def = pd.DataFrame()
            df_share_renew_end_use_def = pd.DataFrame()
            
            # Create dataframes to concatenate info for Power
            df_elec_produc_def = pd.DataFrame()
            df_elec_produc_shares_def = pd.DataFrame()
            df_elec_consump_def = pd.DataFrame()
            df_elec_consump_shares_def = pd.DataFrame()
        
            # Create dataframes to concatenate info for Heat
            df_heat_consump_def = pd.DataFrame()
            df_heat_consump_shares_def = pd.DataFrame()
            
            # Create dataframes to concatenate info for Transport
            df_transp_consump_def = pd.DataFrame()
            df_transp_consump_shares_def = pd.DataFrame()
            
            # Create dataframes to concatenate info for Buildings
            df_build_consump_def = pd.DataFrame()
            df_build_shares_def = pd.DataFrame()
            df_build_heat_def = pd.DataFrame()
            df_build_heat_shares_def = pd.DataFrame()
            
            # Create dataframes to concatenate info for Industry
            df_industry_consump_def = pd.DataFrame()
            df_industry_shares_def = pd.DataFrame()
            df_indi_tfec_def = pd.DataFrame()
            df_indi_renew_elec_def = pd.DataFrame() 
            df_indi_renew_shares_def = pd.DataFrame()
            df_indi_bioenergy_def = pd.DataFrame()
            df_indi_solar_heat_def = pd.DataFrame()
            df_indi_geothermal_def = pd.DataFrame()
            df_industry_heat_def = pd.DataFrame()
            df_industry_heat_shares_def = pd.DataFrame()
    
            # Create dataframes to concatenate info for Agriculture
            df_agri_consump_def = pd.DataFrame()
            df_agri_shares_def = pd.DataFrame()
            df_agri_heat_def = pd.DataFrame()
            df_agri_heat_shares_def = pd.DataFrame()
            
            # Adjusted Series dataframe (will include info for the projection if the parameter is true)
            df_adjusted_series_def = pd.DataFrame()
            
            
            # Fetch and calculate and append the raw and processed series for each year
            dict_df = {}
            
            # Get country name
            country_name = c.get_country_data(country_code, start_year)
            country_name = country_name['Name'].lower()
            l_country_names.append(country_name)
            
            print(f"   - {country_name.title()}")
            
            
            # ////////////////////////////////////////////////////////////////////////////////////////
            # Create a first run to calculate the Renewable electricity for heat for each country    
            # ////////////////////////////////////////////////////////////////////////////////////////
            
            df = d.import_data(country_name, country_code, stop_year)
            df_nonOECD = d.import_data(nonOECD_name, nonOECD_name, stop_year)
                
            # Build Heat and Bio
            df_heat_bio = h_b.build(df, df_nonOECD, is_OECD, stop_year, country_name)
            df_heat_bio = df_heat_bio.fillna(0)
                
            # Build Raw Series
            df_raw = r_s.build(df, df_nonOECD, df_heat_bio, is_OECD, stop_year, country_name)
            df_raw = df_raw.fillna(0)
                
            # Build adjustment factors
            df_adj_factors = e_a.build_adjustment_factors(df, stop_year)
            df_adj_factors = df_adj_factors.fillna(0)
            
            # Build adjusted series
            df_adj_series = a_s.build(df_raw, df_adj_factors, stop_year)
            df_adj_series = df_adj_series.fillna(0)
            
            # Series of modern renewable - including renew eletricity for the last year    
            renew_elec_adj_share_country = df_adj_series[stop_year]['TFEC (TJ) - Electricity - Renewable']/df_raw[stop_year]["Electricity consumption"]
            df_renew_elec_heat_build = e_h.build(start_year, stop_year, country_name, renew_elec_adj_share_country, df, df_elec_heat_country) 
    
        
            for y in range(start_year, stop_year+1):
        
                # Import data and nonOECD dataframes
                df = d.import_data(country_name, country_code, y)
                df_nonOECD = d.import_data(nonOECD_name, nonOECD_name, y)
                
                # Add df to the dictionary
                dict_df[y] = df
                
                # Build Heat and Bio
                df_heat_bio = h_b.build(df, df_nonOECD, is_OECD, y, country_name)
                df_heat_bio = df_heat_bio.fillna(0)
                
                # Build Raw Series
                df_raw = r_s.build(df, df_nonOECD, df_heat_bio, is_OECD, y, country_name)
                df_raw = df_raw.fillna(0)
                
                # Build adjustment factors
                df_adj_factors = e_a.build_adjustment_factors(df, y)
                df_adj_factors = df_adj_factors.fillna(0)
                
                # Build adjusted series
                df_adj_series = a_s.build(df_raw, df_adj_factors, y)
                df_adj_series = df_adj_series.fillna(0)
                
                # Concatenate adjusted series
                df_adjusted_series_def = pd.concat([df_adjusted_series_def, df_adj_series], axis=1, ignore_index=True)
                
                
                # Build Renewable Electricity for Heat in Buildings and Industry        
                df_renew_elec_heat_build_industry = e_h.build_industry_buildings(country_name, df_renew_elec_heat_build, df, df_adj_series, df_raw, y)
                
        
                # Build sectoral
                df_sector_disconnected, df_sector_disconnected_additional_data = s_d.build(df_renew_elec_heat_build_industry, df_elec_heat_world, country_name, country_code, df_adj_series, df_raw, df, y)
                df_sector_disconnected = df_sector_disconnected.fillna(0) 
                df_sector_disconnected_additional_data = df_sector_disconnected_additional_data.fillna(0)
                
                # Build End Use
                df_tfec_end_use, df_share_end_use, df_share_renew_end_use = e_u.build(df, df_raw, df_adj_series, df_sector_disconnected_additional_data, df_heat_bio, y)
                
                df_tfec_end_use = df_tfec_end_use.fillna(0)
                df_share_end_use = df_share_end_use.fillna(0)
                df_share_renew_end_use = df_share_renew_end_use.fillna(0)
                
        
                # ////////////////////////////////
                # -------Calculate Economy--------
                # ////////////////////////////////      
                
                economic_param = c.get_country_data(country_code, y)
                df_econo_para = e.calculate_economic_param(economic_param, y)
                df_tfec = e.calculate_tfec(country_name, df, df_adj_series, y)
                df_tfec_modern_renew = e.calculate_tfec_modern_renew(df_adj_series, y)
                df_shares = e.calculate_shares(df_adj_series, df, y)
                df_shares_modern_renew = e.calculate_shares_modern_renew(df_adj_series, y)
                df_electricity_s_d, df_transport_s_d, df_heat_s_d = e.calculate_sectoral_disconnect(df_sector_disconnected, df_adj_series, df_sector_disconnected_additional_data, y)
        
                # Concatenate df's Economy
                df_econo_para_def = pd.concat([df_econo_para_def, df_econo_para], axis=1, ignore_index=True)
                df_tfec_def = pd.concat([df_tfec_def, df_tfec], axis=1, ignore_index=True)
                df_tfec_modern_renew_def = pd.concat([df_tfec_modern_renew_def, df_tfec_modern_renew], axis=1, ignore_index=True)
                df_shares_def = pd.concat([df_shares_def, df_shares], axis=1, ignore_index=True)      
                df_share_tfec_modern_renew = pd.concat([df_share_tfec_modern_renew, df_shares_modern_renew], axis=1, ignore_index=True) 
                df_electricity_s_d_def = pd.concat([df_electricity_s_d_def, df_electricity_s_d], axis=1, ignore_index=True) 
                df_transport_s_d_def = pd.concat([df_transport_s_d_def, df_transport_s_d], axis=1, ignore_index=True) 
                df_heat_s_d_def = pd.concat([df_heat_s_d_def, df_heat_s_d], axis=1, ignore_index=True) 
                df_tfec_end_use_def = pd.concat([df_tfec_end_use_def, df_tfec_end_use], axis=1, ignore_index=True) 
                df_share_end_use_def = pd.concat([df_share_end_use_def, df_share_end_use], axis=1, ignore_index=True) 
                df_share_renew_end_use_def = pd.concat([df_share_renew_end_use_def, df_share_renew_end_use], axis=1, ignore_index=True) 
                
        
                # ////////////////////////////////
                # --------Calculate Power---------
                # ////////////////////////////////   
                
                df_elec_produc = p.calculate_elec_production(df_raw,df,y)
                df_elec_produc_shares = p.calculate_elec_production_shares(df_elec_produc, y)
                df_elec_consump = p.calculate_elec_consumption(df_adj_series, df_raw, y)
                df_elec_consump_shares = p.calculate_elec_consumption_shares(df_elec_consump, y)
                
                # Concatenate df's Power
                df_elec_produc_def = pd.concat([df_elec_produc_def, df_elec_produc], axis=1, ignore_index=True)
                df_elec_produc_shares_def = pd.concat([df_elec_produc_shares_def, df_elec_produc_shares], axis=1, ignore_index=True) 
                df_elec_consump_def = pd.concat([df_elec_consump_def, df_elec_consump], axis=1, ignore_index=True) 
                df_elec_consump_shares_def = pd.concat([df_elec_consump_shares_def, df_elec_consump_shares], axis=1, ignore_index=True) 
                
        
                # ////////////////////////////////
                # --------Calculate Heat----------
                # ////////////////////////////////  
                
                df_heat_consump = h.calculate_heat_consump(df_raw, df_adj_series, df_sector_disconnected_additional_data, y)
                df_heat_consump_shares = h.calculate_heat_consump_shares(df_heat_consump, y)
                
                # Concatenate df's Heat
                df_heat_consump_def = pd.concat([df_heat_consump_def, df_heat_consump], axis=1, ignore_index=True)
                df_heat_consump_shares_def = pd.concat([df_heat_consump_shares_def, df_heat_consump_shares], axis=1, ignore_index=True)
                
        
                # ////////////////////////////////
                # ------Calculate Transport-------
                # ////////////////////////////////  
                
                df_transp_consump = t.calculate_trans_consump(df_sector_disconnected, df_sector_disconnected_additional_data, y)
                df_transp_consump_shares = t.calculate_trans_consump_shares(df_transp_consump, y)
                
                # Concatenate df's Transport
                df_transp_consump_def = pd.concat([df_transp_consump_def, df_transp_consump], axis=1, ignore_index=True)
                df_transp_consump_shares_def = pd.concat([df_transp_consump_shares_def, df_transp_consump_shares], axis=1, ignore_index=True)
                
                
                # ////////////////////////////////
                # ------Calculate Buildings-------
                # ////////////////////////////////    
                
                df_build_consumption = b.calculate_build_consump(df, df_raw, df_adj_series, df_sector_disconnected_additional_data, y)
                df_build_shares = b.calculate_build_consump_shares(df, df_raw, df_adj_series, df_sector_disconnected_additional_data, df_build_consumption, y)                               
                df_build_heat = b.calculate_heat_build(df, df_raw, df_adj_series, df_sector_disconnected_additional_data, y)
                df_build_heat_shares = b.calculate_heat_build_shares(df_build_heat, y)
        
                # Concatenate df's Buildings
                df_build_consump_def = pd.concat([df_build_consump_def, df_build_consumption], axis=1, ignore_index=True)
                df_build_shares_def = pd.concat([df_build_shares_def, df_build_shares], axis=1, ignore_index=True)
                df_build_heat_def = pd.concat([df_build_heat_def, df_build_heat], axis=1, ignore_index=True)
                df_build_heat_shares_def = pd.concat([df_build_heat_shares_def, df_build_heat_shares], axis=1, ignore_index=True)
        
        
                # ////////////////////////////////
                # ------Calculate Industry-------
                # ////////////////////////////////       
        
                df_industry_consumption = i.calculate_industry_consump(df, df_sector_disconnected, df_sector_disconnected_additional_data, df_raw, df_adj_series, y, df_heat_bio)
                df_industry_shares = i.calculate_industry_consump_shares(df, df_industry_consumption, df_adj_series, df_sector_disconnected_additional_data, df_raw, y, df_heat_bio)
                df_indi_renew_shares = i.calculate_individual_renew_shares(df, df_industry_consumption, df_industry_shares, y)
                df_indi_tfec = i.calculate_subsector_tfec(df, y)
                df_indi_renew_elec = i.calculate_individual_renew_electricity(df, df_industry_consumption, df_industry_shares,  y)
                df_indi_bioenergy = i.calculate_individual_bioenergy_shares(df, df_raw, y)
                df_indi_solar_heat = i.calculate_individual_solar_heat(df, df_raw, y)
                df_indi_geothermal = i.calculate_individual_geothermal(df, df_raw, y)
                df_industry_heat = i.calculate_heat_industry(df, df_raw, df_adj_series, df_sector_disconnected_additional_data, y, df_heat_bio)
                df_industry_heat_shares = i.calculate_heat_industry_shares(df_industry_heat, y)
        
                # Concatenate df's Industry
                df_industry_consump_def = pd.concat([df_industry_consump_def, df_industry_consumption], axis=1, ignore_index=True)
                df_industry_shares_def = pd.concat([df_industry_shares_def, df_industry_shares], axis=1, ignore_index=True)
                df_indi_renew_shares_def = pd.concat([df_indi_renew_shares_def, df_indi_renew_shares], axis=1, ignore_index = True)
                df_indi_tfec_def = pd.concat([df_indi_tfec_def, df_indi_tfec], axis=1, ignore_index = True)
                df_indi_renew_elec_def = pd.concat([df_indi_renew_elec_def, df_indi_renew_elec], axis=1, ignore_index = True) 
                df_indi_bioenergy_def = pd.concat([df_indi_bioenergy_def, df_indi_bioenergy], axis=1, ignore_index = True) 
                df_indi_solar_heat_def = pd.concat([df_indi_solar_heat_def, df_indi_solar_heat], axis=1, ignore_index = True)  
                df_indi_geothermal_def = pd.concat([df_indi_geothermal_def, df_indi_geothermal], axis=1, ignore_index = True)  
                df_industry_heat_def = pd.concat([df_industry_heat_def, df_industry_heat], axis=1, ignore_index=True)
                df_industry_heat_shares_def = pd.concat([df_industry_heat_shares_def, df_industry_heat_shares], axis=1, ignore_index=True)
    
                # ////////////////////////////////
                # ------Calculate Agriculture-------
                # ////////////////////////////////
    
                df_agri_consumption = a.calculate_agri_consump(df, df_sector_disconnected, df_sector_disconnected_additional_data, df_raw, df_adj_series, y, df_heat_bio)
                df_agri_shares = a.calculate_agri_consump_shares(df, df_agri_consumption, df_adj_series, df_sector_disconnected_additional_data, df_raw, y, df_heat_bio)
                df_agri_heat = a.calculate_heat_agri(df, df_raw, df_adj_series, df_sector_disconnected_additional_data, y, df_heat_bio)
                df_agri_heat_shares = a.calculate_heat_agri_shares(df_agri_heat, y)
    
                # Concatenate df's Agriculture
                df_agri_consump_def = pd.concat([df_agri_consump_def, df_agri_consumption], axis=1, ignore_index=True)
                df_agri_shares_def = pd.concat([df_agri_shares_def, df_agri_shares], axis=1, ignore_index=True)
                df_agri_heat_def = pd.concat([df_agri_heat_def, df_agri_heat], axis=1, ignore_index=True)
                df_agri_heat_shares_def = pd.concat([df_agri_heat_shares_def, df_agri_heat_shares], axis=1, ignore_index=True)
        
            # Rename dataframes columns with the selected years
            dic_names_column = {}
            
            for l, y in enumerate(range(start_year, stop_year+1)):
                dic_names_column[l] = y
            
            # Economy
            df_econo_para_def.rename(columns=dic_names_column, inplace=True)
            df_tfec_def.rename(columns=dic_names_column, inplace=True)
            df_tfec_modern_renew_def.rename(columns=dic_names_column, inplace=True)
            df_shares_def.rename(columns=dic_names_column, inplace=True)
            df_share_tfec_modern_renew.rename(columns=dic_names_column, inplace=True)
            df_electricity_s_d_def.rename(columns=dic_names_column, inplace=True)
            df_transport_s_d_def.rename(columns=dic_names_column, inplace=True)
            df_heat_s_d_def.rename(columns=dic_names_column, inplace=True)
            df_tfec_end_use_def.rename(columns=dic_names_column, inplace=True)
            df_share_end_use_def.rename(columns=dic_names_column, inplace=True)
            df_share_renew_end_use_def.rename(columns=dic_names_column, inplace=True)
            
                
            # Power
            df_elec_produc_def.rename(columns=dic_names_column, inplace=True)
            df_elec_produc_shares_def.rename(columns=dic_names_column, inplace=True)
            df_elec_consump_def.rename(columns=dic_names_column, inplace=True)
            df_elec_consump_shares_def.rename(columns=dic_names_column, inplace=True)
            
            # Heat
            df_heat_consump_def.rename(columns=dic_names_column, inplace=True)
            df_heat_consump_shares_def.rename(columns=dic_names_column, inplace=True)
            
            # Transport
            df_transp_consump_def.rename(columns=dic_names_column, inplace=True)
            df_transp_consump_shares_def.rename(columns=dic_names_column, inplace=True)
            
            # Buildings
            df_build_consump_def.rename(columns=dic_names_column, inplace=True)
            df_build_shares_def.rename(columns=dic_names_column, inplace=True)
            df_build_heat_def.rename(columns=dic_names_column, inplace=True)
            df_build_heat_shares_def.rename(columns=dic_names_column, inplace=True)
            
            # Industry
            df_industry_consump_def.rename(columns=dic_names_column, inplace=True)
            df_industry_shares_def.rename(columns=dic_names_column, inplace=True)
            df_indi_tfec_def.rename(columns=dic_names_column, inplace=True)
            df_indi_renew_elec_def.rename(columns=dic_names_column, inplace=True)
            df_indi_renew_shares_def.rename(columns=dic_names_column, inplace=True)
            df_indi_bioenergy_def.rename(columns=dic_names_column, inplace=True)
            df_indi_solar_heat_def.rename(columns=dic_names_column, inplace=True)
            df_indi_geothermal_def.rename(columns=dic_names_column, inplace=True)
            df_industry_heat_def.rename(columns=dic_names_column, inplace=True)
            df_industry_heat_shares_def.rename(columns=dic_names_column, inplace=True)
    
            # Agriculture
            df_agri_consump_def.rename(columns=dic_names_column, inplace=True)
            df_agri_shares_def.rename(columns=dic_names_column, inplace=True)
            df_agri_heat_def.rename(columns=dic_names_column, inplace=True)
            df_agri_heat_shares_def.rename(columns=dic_names_column, inplace=True)
            
            
            # ////////////////////////////////
            # ---------Projection-------------
            # ////////////////////////////////  
        
            if create_projection == True:
                
                # df_data_projection = p_n.read_projection_data()
                p_n.check_data(df_data_projection, stop_year, country_code)
                # p_n.create_projection(df_adj_series, df_raw, df_data_projection, df_adj_factors, stop_year)
                df_projection = p_n.build(df_adj_series, df_raw, df_data_projection, df_adj_factors, stop_year)
                df_projection = df_projection.fillna(0)
                
                # COncatenate data
                df_adjusted_series_def = pd.concat([df_adjusted_series_def, df_projection], axis=1, ignore_index=True)
                
                # Rename column names
                for l, y in enumerate(range(start_year, stop_year+2)):
                    dic_names_column[l] = y
    
                # Adjusted series columns renaming
                df_adjusted_series_def.rename(columns=dic_names_column, inplace=True)
            
            else:
                
                # Rename column names
                for l, y in enumerate(range(start_year, stop_year+1)):
                    dic_names_column[l] = y
    
                # Adjusted series columns renaming
                df_adjusted_series_def.rename(columns=dic_names_column, inplace=True)
                    
    
    
            # /////////////////////////////////////////////////
            # ------Create Figures Adjusted Series-------------
            # /////////////////////////////////////////////////
            
            df_figures, df_figures_shares = a_s.create_figures(df_adjusted_series_def)     
            
            
            # ////////////////////////////////
            # -------------Export-------------
            # ////////////////////////////////  
        
            if want_to_export:
    
            # ////////////////////////////////
            # ---------Build Economy----------
            # ////////////////////////////////  
                    
                e.create_excel(country_name,
                               country_code,
                               df_econo_para_def, 
                               df_tfec_def,
                               df_tfec_modern_renew_def, 
                               df_shares_def,
                               df_share_tfec_modern_renew,
                               df_electricity_s_d_def,
                               df_transport_s_d_def,
                               df_heat_s_d_def,
                               df_tfec_end_use_def,
                               df_share_end_use_def,
                               df_share_renew_end_use_def)
                
            
            # ////////////////////////////////
            # ----------Build Power-----------
            # ////////////////////////////////     
            
                p.create_excel(country_name,
                                country_code,
                                df_elec_produc_def, 
                                df_elec_produc_shares_def,
                                df_elec_consump_def,
                                df_elec_consump_shares_def)
            
            
            # ////////////////////////////////
            # ----------Build Heat------------
            # ////////////////////////////////     
            
                h.create_excel(country_name,
                                country_code,
                                df_heat_consump_def,
                                df_heat_consump_shares_def)
            
            
            # ////////////////////////////////
            # -------Build Transport----------
            # ////////////////////////////////     
            
                t.create_excel(country_name,
                                country_code,
                                df_transp_consump_def,
                                df_transp_consump_shares_def)
                
            
            # ////////////////////////////////
            # -------Build Buildings----------
            # ////////////////////////////////
            
                b.create_excel(country_name,
                                country_code,
                                df_build_consump_def,
                                df_build_shares_def,
                                df_build_heat_def,
                                df_build_heat_shares_def)
    
    
            # ////////////////////////////////
            # -------Build Industry----------
            # ////////////////////////////////
            
                i.create_excel(country_name, 
                               country_code,
                               df_industry_consump_def,
                               df_industry_shares_def,
                               df_indi_tfec_def,
                               df_indi_renew_elec_def,
                               df_indi_renew_shares_def,
                               df_indi_bioenergy_def,
                               df_indi_solar_heat_def,
                               df_indi_geothermal_def,
                               df_industry_heat_def,
                               df_industry_heat_shares_def)
    
            # ////////////////////////////////
            # -------Build Agriculture-------
            # ////////////////////////////////
    
                a.create_excel(country_name,
                               country_code,
                               df_agri_consump_def,
                               df_agri_shares_def,
                               df_agri_heat_def,
                               df_agri_heat_shares_def)
                
    
            # /////////////////////////////////////////////////
            # -------Build Adjusted Series and Pojection-------
            # /////////////////////////////////////////////////
                
                if create_projection == True:                   
                    a_s.create_excel(country_name, 
                                     country_code, 
                                     df_figures,
                                     df_figures_shares)
                    
                    
            # /////////////////////////////////////////////////
            # ------------ Create Regional Summary ------------
            # /////////////////////////////////////////////////
            
            if calculate_region:
                
                # Add empty countries
                df_incomplete_countries = WB.check_full_data(country_name, df_econo_para_def, df_incomplete_countries)
                
                # Economy data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_econo = df_econo_para_def.copy()
                else:
                    df_regional_econo = df_regional_econo + df_econo_para_def.copy()
                    
                    
                # Energy data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_energy = df_tfec_def.copy()
                else:
                    df_regional_energy = df_regional_energy + df_tfec_def.copy()
                # Select necessary raws
                l_raws = ["TFEC (TJ)",
                          "TFEC (TJ) - Fossil",
                          "TFEC (TJ) - Nuclear",
                          "TFEC (TJ) - Traditional Biomass",
                          "TFEC (TJ) - Modern Renewables"]
                df_regional_energy = df_regional_energy.loc[l_raws].copy()
                
                
                # Power data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_power = df_elec_consump_def.copy()
                else:
                    df_regional_power = df_regional_power + df_elec_consump_def.copy()
                    
                    
                # Heat data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_heat = df_heat_consump_def.copy()
                else:
                    df_regional_heat = df_regional_heat + df_heat_consump_def.copy()
                # Select necessary raws
                l_raws = ["TFEC (TJ) - Heat",
                          "TFEC (TJ) - Heat - Fossil fuels",
                          "TFEC (TJ) - Heat - Electricity",
                          "TFEC (TJ) - Heat - Renewable",
                          "TFEC (TJ) - Heat - Electricity - Renewable",
                          "TFEC (TJ) - Heat - Electricity - Non-renewable",
                          "TFEC (TJ) - Heat - Traditional Biomass"]                
                df_regional_heat = df_regional_heat.loc[l_raws].copy()
                
                
                # Buildings data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_buildings = df_build_consump_def.copy()
                else:
                    df_regional_buildings = df_regional_buildings + df_build_consump_def.copy()

                    
                # Industry data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_industry = df_industry_consump_def.copy()
                else:
                    df_regional_industry = df_regional_industry + df_industry_consump_def.copy()
                    
                    
                # Agriculture data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_agri = df_agri_consump_def.copy()
                else:
                    df_regional_agri = df_regional_agri + df_agri_consump_def.copy()
                    

                # Tansport data
                if country_count == 0:
                    # Define dataframes to store regional results
                    df_regional_transport = df_transp_consump_def.copy()
                else:
                    df_regional_transport = df_regional_transport + df_transp_consump_def.copy()
                    
        
        except Exception:
            traceback.print_exc()
            country_code = code
            # Get country name
            country_name = c.get_country_data(country_code, start_year)
            country_name = country_name['Name'].capitalize()
            print(f"Insufficient data to calculate for {country_name}")
            
    
    # Export Regional Results
    if calculate_region and aggrupation != "Batch Run":
        
        # Adjust countries with incomplete WB data
        df_incomplete_countries.reset_index(drop=True,inplace=True)
        df_incomplete_countries.index = df_incomplete_countries.index + 1
        
        # Export
        print("-------------------------------------------")
        print("Exporting regional results...")
        r.create_excel(region_to_calculate,
                       region_to_select_from,
                       df_regional_econo, 
                       df_regional_energy, 
                       df_regional_power,
                       df_regional_heat,
                       df_regional_buildings,
                       df_regional_industry,
                       df_regional_agri,
                       df_regional_transport,
                       df_incomplete_countries)
        

    # Export Batch Summary
    if batch_summary == True and aggrupation == "Batch Run":
        print("-------------------------------------------")
        print("Exporting batch summary...")
        df_batch_summary = s.produce_summary(l_country_names, l_countries_to_calculate, df_metrics, start_year, stop_year)
        s.export_summary(df_batch_summary)  
        
    print("-------------------------------------------")
    print(f"Success...")
    print("-------------------------------------------")
    end_time = datetime.now()
    print(f"Time finished        : {end_time}")
    print('Duration             : {}'.format(end_time - start_time))

