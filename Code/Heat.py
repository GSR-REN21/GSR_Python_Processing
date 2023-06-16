# -*- coding: utf-8 -*-
"""
Created on Wed Mar 30 15:41:57 2022

@author: Nicolas Achury
"""
import pandas as pd
import os
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


class Heat:
    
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
        self.share_bio_heat_plants = 0.95
        
        
    
    def calculate_heat_consump(self,df_raw, df_adj_series, df_sector_disconnected_additional_data, year):
        
        
        heat_consump = df_sector_disconnected_additional_data[year]["Total Heat Consumption"]
        heat_nuclear = df_raw[year]["Heat consumption (from heat plants) - Nuclear"]
        heat_renew = df_adj_series[year]["TFEC (TJ) - Heat - Renewable"] + df_sector_disconnected_additional_data[year]["Renewable Electricity Heat"]
        heat_fossil = heat_consump - heat_nuclear - heat_renew
        
        heat_total_elec = df_sector_disconnected_additional_data[year]["Total Electricity Heat"]
        heat_renew_elec = df_sector_disconnected_additional_data[year]["Renewable Electricity Heat"]
        heat_non_renew_elec = heat_total_elec - heat_renew_elec
        heat_bioenergy = df_sector_disconnected_additional_data[year]["Bioenergy Heat"]
        heat_DHC = df_raw[year]["Heat consumption (from heat plants)"]
        heat_renew_DHC = df_raw[year]["Heat consumption (from heat plants) - Renewable"]
        
        
        # heat_modern_bioenergy_no_DHC = heat_bioenergy - (heat_DHC * self.share_bio_heat_plants)
        
        
        
        heat_modern_bioenergy_no_DHC = heat_bioenergy - (heat_renew_DHC * self.share_bio_heat_plants)
        
        
        
        heat_non_renew_DHC = heat_DHC - heat_renew_DHC
        heat_solar =  df_adj_series[year]["TFEC (TJ) - Heat - Solar"]
        heat_geo = df_adj_series[year]["TFEC (TJ) - Heat - Geothermal"]
        heat_trad_biomass = df_sector_disconnected_additional_data[year]["Traditional Biomass"]
        
        heat_values = [heat_consump,
                       heat_fossil,
                       heat_nuclear,
                       heat_renew,
                       heat_total_elec,
                       heat_renew_elec,
                       heat_non_renew_elec,
                       heat_bioenergy,
                       heat_modern_bioenergy_no_DHC,
                       heat_DHC,
                       heat_renew_DHC,
                       heat_non_renew_DHC,
                       heat_solar,
                       heat_geo,
                       heat_trad_biomass]
        
        heat_variables = ['TFEC (TJ) - Heat',
                          'TFEC (TJ) - Heat - Fossil fuels',
                          'TFEC (TJ) - Heat - Nuclear',
                          'TFEC (TJ) - Heat - Renewable',
                          'TFEC (TJ) - Heat - Electricity',
                          'TFEC (TJ) - Heat - Electricity - Renewable',
                          'TFEC (TJ) - Heat - Electricity - Non-renewable',
                          'TFEC (TJ) - Heat - Modern Bioenergy (incl. District Heat)',
                          'TFEC (TJ) - Heat - Modern Bioenergy (excl. District Heat)',
                          'TFEC (TJ) - Heat - District Heat',
                          'TFEC (TJ) - Heat - District Heat - Renewable',
                          'TFEC (TJ) - Heat - District Heat - Non-renewable',
                          'TFEC (TJ) - Heat - Solar heat',
                          'TFEC (TJ) - Heat - Geothermal',
                          'TFEC (TJ) - Heat - Traditional Biomass']

        data = {"Variable": heat_variables, year: heat_values}
        df_heat_consumption = pd.DataFrame(data)
        df_heat_consumption.set_index("Variable", drop=True, inplace=True)  
        
        return df_heat_consumption
                     
  
    def calculate_heat_consump_shares(self, df_heat_consumption, year):

        df_heat_consump_shares = df_heat_consumption.copy()
        list_names = df_heat_consump_shares.index
        l = []
        for i, value in enumerate(list_names):
            l.append("Share (%) - " + value)
        
        
        df_heat_consump_shares.index = l
        heat_output = df_heat_consump_shares[year][0]
        l = [df_heat_consump_shares.index[0]]
        df_heat_consump_shares.drop(index = l, inplace=True)
        df_heat_consump_shares[year] = df_heat_consump_shares[year]/heat_output
        
        return df_heat_consump_shares
        
    
    
    def correct_heat_consump(self, df_to_correct, df_electricity_s_d_def):
        
        for i in range(-2, -df_to_correct.shape[1] - 1, -1):
            total_elec_heat = df_to_correct.iloc[4, i + 1]
            diff_share = df_electricity_s_d_def.iloc[1,i+1] - df_electricity_s_d_def.iloc[1,i]
            df_to_correct.iloc[4, i] = total_elec_heat * (1 - diff_share)

        for i in range(0, df_to_correct.shape[1]):
            df_to_correct.iloc[6, i] = df_to_correct.iloc[4, i] - df_to_correct.iloc[5, i]
    
        return df_to_correct
        
    def correct_heat_shares(self, df_to_correct, df_consump):
        for i in range(0, df_to_correct.shape[1]):
            df_to_correct.iloc[3, i] = df_consump.iloc[4, i] / df_consump.iloc[0, i]
            df_to_correct.iloc[4, i] = df_consump.iloc[5, i] / df_consump.iloc[0, i]
            df_to_correct.iloc[5, i] = df_consump.iloc[6, i] / df_consump.iloc[0, i]

        return df_to_correct
        

    def create_excel(self, country_name, country_code, df_heat_consumption_def, df_heat_consump_shares_def):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        
        # Create Directory
        if country_name == "World":    
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Heat_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        else:
            # Build the excel writter. Needed for styling        
            writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Heat_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
            
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Heat"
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
        
        consumption_format = self.cell_format(font, 11, self.white, self.orange, False, True, 'left', False, "general")
        consump_shares_format = self.cell_format(font, 11, self.white, self.yellow, False, True, 'left', False, "general")
        
        
        # Writting Title
        sheet_title = "HEAT"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Heat Consumption
        sub_title = "Heat Consumption"
        row_heat_consump = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_heat_consump, column_offset, sub_title, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_heat_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
    
        # Writting df Heat Consumption
        space_sub_title_df = 1
        df_heat_consumption_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_heat_consump = df_heat_consumption_def.shape[0]
        column_df_heat_consump = df_heat_consumption_def.shape[1]
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_heat_consump,
                                     row_offset + 1 + column_df_heat_consump,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_heat_consump,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_format)})   
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_heat_consump + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Heat shares
        space_sub_title_df = 1
        df_heat_consump_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_heat_shares = df_heat_consump_shares_def.shape[0]
        column_df_heat_shares = df_heat_consump_shares_def.shape[1]
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                      row_offset + 1,
                                      row_shares + space_sub_title_df + row_df_heat_shares,
                                      row_offset + 1 + column_df_heat_shares,
                                      {'type': 'no_blanks','format': workbook.add_format(percentage_format)})     
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                      row_offset,
                                      row_shares + space_sub_title_df + row_df_heat_shares,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(consump_shares_format)}) 
        
        

        # Columns width
        num_columns_excel = column_df_heat_consump # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,58) # width of the first column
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
        
        
        