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
        self.black = '#000000'
        self.white = '#FFFFFF'        
        self.blue_d = "#02889E"
        self.blue_l = "#81CFE1"
        self.red = "#D14648"
        self.green = "#01A93E"
        self.yellow = "#FFBD02"
        self.grey = "#7F7F7F"
        self.orange = "#EA7B1A"
        self.purple = "#64487D"
        self.purple_l = "#B59FCA"
    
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
        yearNow = now.year
        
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
                # Add country column
                df_data_per_sector["Country"] = country_code.upper()
                # Re order
                df_data_per_sector = df_data_per_sector[["Country"] + ['Sector'] + [col for col in df_data_per_sector.columns if col not in ['Sector', "Country"]]]
                df_data_per_sector.reset_index(drop=True, inplace=True)
                # concat results in a single dataframe
                df_results_country = pd.concat([df_results_country, df_data_per_sector])
                
            # Store in a dictionary
            dict_summary_country[country_code] = df_results_country
            
        # Concat all dataframes within the dictionary
        df_batch_summary = pd.concat(dict_summary_country.values(), ignore_index=True)

        return df_batch_summary
    
    
    
    def export_summary(self, df_batch_summary):
        
        # Folder name
        file_name = datetime.today()
        file_name = file_name.strftime('%d.%m.%Y_%H.%M')

        # Create Directory
        if not os.path.exists(self.path + f"\\Results\\Batch_Summary\\{file_name}"):
            os.makedirs(self.path + f"\\Results\\Batch_Summary\\{file_name}")
        
        # Build the excel writter. Needed for styling
        writer = pd.ExcelWriter(self.path + f"\\Results\\Batch_Summary\\{file_name}\\" + f"GSR_Batch_Summary_{file_name}.xlsx", engine='xlsxwriter')
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Batch_Summary"
        
        column_offset = 0
        row_offset = 0
        worksheet = workbook.add_worksheet(sheet_name)
        writer.sheets[sheet_name] = worksheet
        
        # Defining the formats for specific cells
        title_format = self.cell_format(font, 28, self.black, self.white, True, None, 'left', False, "general")
        sub_title_format = self.cell_format(font, 16, self.black, self.white, True, None, 'left', False, "general")
        empty_format = self.cell_format(font, 11, None, self.white, False, None, 'left', False, "general")
        number_format = self.cell_format(font, 11, self.black, self.white, False, True, 'left', False, "#,##0")
        
        # Writting Title
        sheet_title = "COUNTRY SUMMARY RESULTS"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        
        # Writting df summary
        space_title_df = 2
        df_batch_summary.to_excel(writer, sheet_name, startrow= row_offset+space_title_df,startcol=column_offset, index=False, header=True)
        
        
        # Save excel file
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
        
        
        