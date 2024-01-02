# -*- coding: utf-8 -*-
"""
Created on Mon Jun  5 19:08:46 2023

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Requiered Libraries------
# ////////////////////////////////
import os
from pathlib import Path
from datetime import datetime
import pandas as pd

class Batch_Summary:

    # Initialize with the current path
    def __init__(self):

        p = Path(os.path.dirname(os.path.realpath(__file__)))
        self.path = str(p.parent)
    
    def produce_summary(self, l_country_names, l_countries_to_calculate, df_metrics, start_year, stop_year):
        

        # Dictionary to store the data
        dict_summary_country = dict()
        
        # Get list of years
        l_years = list(range(int(start_year), int(stop_year)+1, 1))
        l_columns_names = ["Metric"] + l_years

        # Create a copy of the df to avoid deleting data
        df_metrics_t = df_metrics.copy()
        
        # Get year
        now = datetime.now()
        yearNow = now.year-1
        
        # Get output file names
        l_sectors = list(df_metrics_t["Output_sector"].unique()) 
        
        # Iterate across all countries
        for country_name in l_country_names:
            
            # Empty dataframe to append results
            df_results_country = pd.DataFrame()
            
            # l_countries_to_calculate contains codes and l_country_names and names
            # Both lists are sorted
            index = l_country_names.index(country_name)
            country_code = l_countries_to_calculate[index]
            
            # Iterate across all sectors
            for sector in l_sectors:
                
                # Get metrics associated with this sector
                df_metrics_sector = df_metrics_t[df_metrics_t["Output_sector"]==sector]
                l_metrics_sector = list(df_metrics_sector["Variable_name"].unique())
                
                # Path of results
                path_result_file = self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_{sector}_{yearNow}_{country_code}.xlsx"
                df_data_per_sector = pd.read_excel(path_result_file)
                # Rename columns
                df_data_per_sector.columns = l_columns_names
                # Drop unnecesary rows
                df_data_per_sector.dropna(inplace=True)
                df_data_per_sector.reset_index(drop=True, inplace=True)
                # Filter according to the selected metrics
                df_data_per_sector = df_data_per_sector[df_data_per_sector["Metric"].isin(l_metrics_sector)]
                # Add sector column
                df_data_per_sector["Sector"] = sector
                # Re order
                df_data_per_sector = df_data_per_sector[['Sector'] + [col for col in df_data_per_sector.columns if col != 'Sector']]
                df_data_per_sector.reset_index(drop=True, inplace=True)
                # concat results in a single dataframe
                df_results_country = pd.concat([df_results_country, df_data_per_sector])
                
            # Store in a dictionary
            dict_summary_country[country_code] = df_results_country
                
                
        return dict_summary_country
    
                
        
        