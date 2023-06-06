# -*- coding: utf-8 -*-
"""
Created on Tue Mar 22 18:41:24 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class Regional:
    
    
    def __init__(self):
        
        self.path = os.path.dirname(os.path.realpath(__file__))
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
            
    
    # def create_excel(self, region_to_calculate, df_regional_econo, df_regional_energy, df_tfec_modern_renew_def, df_shares_def, df_share_tfec_modern_renew, df_electricity_s_d_def, df_transport_s_d_def, df_heat_s_d_def, df_tfec_end_use_def, df_share_end_use_def, df_share_renew_end_use_def):
    def create_excel(self, region_to_calculate, region_to_select_from, df_regional_econo, df_regional_energy, df_regional_power, df_regional_heat, df_regional_buildings, df_regional_industry, df_regional_agri, df_regional_transport, df_incomplete_countries):
            
        
        # Create Directory
        if not os.path.exists(self.path + "\\Results\\Region_Results"):
            os.makedirs(self.path + "\\Results\\Region_Results")
     
        
        # Build the excel writter. Needed for styling
        if region_to_calculate == 1:
            name_file = region_to_select_from
        else:
            name_file = region_to_calculate
            
        writer = pd.ExcelWriter(self.path + "\\Results\\Region_Results\\" + f"GSR_Region_{name_file}.xlsx", engine='xlsxwriter') 
        
        workbook = writer.book
        font = 'Trebuchet MS'
        
        if region_to_calculate == 1:
            sheet_name = region_to_select_from
        else:
            sheet_name = region_to_calculate
            
        
        
        column_offset = 0
        row_offset = 0
        worksheet = workbook.add_worksheet(sheet_name)
        writer.sheets[sheet_name] = worksheet
        
        
        # Defining the formats for specific cells
        title_format = self.cell_format(font, 28, self.black, self.white, True, None, 'left', False, "general")
        sub_title_format = self.cell_format(font, 16, self.black, self.white, True, None, 'left', False, "general")
        empty_format = self.cell_format(font, 11, None, self.white, False, None, 'left', False, "general")
        number_format = self.cell_format(font, 11, self.black, self.white, False, True, 'left', False, "#,##0")
        
        
        regional_format = self.cell_format(font, 11, self.white, self.purple_l, False, True, 'left', False, "general")
        

        # Writting country name
        worksheet.write(row_offset,column_offset, sheet_name, workbook.add_format(title_format))
        
        # Writting Title
        sheet_title = "REGIONAL-RESULTS"
        worksheet.write(row_offset+2,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Economic Indicator
        sub_title_1 = "Economy"
        row_economic_indi = row_offset + 5 # 5 spaces from the title
        worksheet.write(row_economic_indi, column_offset, sub_title_1, workbook.add_format(sub_title_format))
        
        # Writting df Economy
        space_title_df = 2
        df_regional_econo.to_excel(writer, sheet_name, startrow= row_economic_indi+space_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_economic_indi+space_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_economic = df_regional_econo.shape[0]
        column_df_economic = df_regional_econo.shape[1]

        worksheet.conditional_format(row_economic_indi + 1 + space_title_df,
                                     row_offset + 1,
                                     row_economic_indi+space_title_df + row_df_economic,
                                     row_offset + 1 + column_df_economic,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})
        
        worksheet.conditional_format(row_economic_indi + 1 + space_title_df,
                                      row_offset,
                                      row_economic_indi+space_title_df + row_df_economic,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(regional_format)})
        
        
        # Writting subtitle Energy
        space_section = 2
        sub_title_2 = "Energy"
        row_energy = row_economic_indi + space_title_df + (row_df_economic + 1) + space_section #+1 df header
        worksheet.write(row_energy, column_offset, sub_title_2, workbook.add_format(sub_title_format))
        
        # Writting df Energy
        space_sub_title_df = 2
        df_regional_energy.to_excel(writer, sheet_name, startrow= row_energy + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_energy + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_tfec = df_regional_energy.shape[0]
        column_df_tfec = df_regional_energy.shape[1]
        

        worksheet.conditional_format(row_energy + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_energy + space_sub_title_df + row_df_tfec - 1,
                                     row_offset + 1 + column_df_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_energy + space_sub_title_df + row_df_tfec,
                                     row_offset + 1,
                                     row_energy + space_sub_title_df + row_df_tfec,
                                     row_offset + 1 + column_df_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_energy + 1 + space_sub_title_df,
                                     row_offset,
                                     row_energy + space_sub_title_df + row_df_tfec,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})   
        
        
        
        # Writting subtitle Power
        space_section = 2
        sub_title_3 = "Power"
        row_power = row_energy + space_title_df + (row_df_tfec + 1) + space_section #+1 df header
        worksheet.write(row_power, column_offset, sub_title_3, workbook.add_format(sub_title_format))
        
        
        # Writting df Power
        space_sub_title_df = 2
        df_regional_power.to_excel(writer, sheet_name, startrow= row_power + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_power + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_power = df_regional_power.shape[0]
        column_df_power = df_regional_power.shape[1]
        
        
        worksheet.conditional_format(row_power + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_power + space_sub_title_df + row_df_power - 1,
                                     row_offset + 1 + column_df_power,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_power + space_sub_title_df + row_df_power,
                                     row_offset + 1,
                                     row_power + space_sub_title_df + row_df_power,
                                     row_offset + 1 + column_df_power,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_power + 1 + space_sub_title_df,
                                     row_offset,
                                     row_power + space_sub_title_df + row_df_power,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})  
        
        
        
        # Writting subtitle Heat
        space_section = 2
        sub_title_4 = "Heat"
        row_heat = row_power + space_title_df + (row_df_power + 1) + space_section #+1 df header
        worksheet.write(row_heat, column_offset, sub_title_4, workbook.add_format(sub_title_format))
        
        # Writting df Heat
        space_sub_title_df = 2
        df_regional_heat.to_excel(writer, sheet_name, startrow= row_heat + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_heat + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_heat = df_regional_heat.shape[0]
        column_df_heat = df_regional_heat.shape[1]
        
        
        worksheet.conditional_format(row_heat + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_heat + space_sub_title_df + row_df_heat - 1,
                                     row_offset + 1 + column_df_heat,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_heat + space_sub_title_df + row_df_heat,
                                     row_offset + 1,
                                     row_heat + space_sub_title_df + row_df_heat,
                                     row_offset + 1 + column_df_heat,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_heat + 1 + space_sub_title_df,
                                     row_offset,
                                     row_heat + space_sub_title_df + row_df_heat,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})  
        
        
        
        # Writting subtitle buildings
        space_section = 2
        sub_title_5 = "Buildings"
        row_build = row_heat + space_title_df + (row_df_heat + 1) + space_section #+1 df header
        worksheet.write(row_build, column_offset, sub_title_5, workbook.add_format(sub_title_format))
        
        
        # Writting df buildings
        space_sub_title_df = 2
        df_regional_buildings.to_excel(writer, sheet_name, startrow= row_build + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_build + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_build = df_regional_buildings.shape[0]
        column_df_build = df_regional_buildings.shape[1]
        
        
        worksheet.conditional_format(row_build + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_build + space_sub_title_df + row_df_build - 1,
                                     row_offset + 1 + column_df_build,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_build + space_sub_title_df + row_df_build,
                                     row_offset + 1,
                                     row_build + space_sub_title_df + row_df_build,
                                     row_offset + 1 + column_df_build,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_build + 1 + space_sub_title_df,
                                     row_offset,
                                     row_build + space_sub_title_df + row_df_build,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})  
        
        
        
        
        # Writting subtitle industry
        space_section = 2
        sub_title_6 = "Industry"
        row_ind = row_build + space_title_df + (row_df_build + 1) + space_section #+1 df header
        worksheet.write(row_ind, column_offset, sub_title_6, workbook.add_format(sub_title_format))
        
        
        # Writting df industry
        space_sub_title_df = 2
        df_regional_industry.to_excel(writer, sheet_name, startrow= row_ind + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_ind + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_ind = df_regional_industry.shape[0]
        column_df_ind = df_regional_industry.shape[1]
        
        
        worksheet.conditional_format(row_ind + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_ind + space_sub_title_df + row_df_ind - 1,
                                     row_offset + 1 + column_df_ind,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_ind + space_sub_title_df + row_df_ind,
                                     row_offset + 1,
                                     row_ind + space_sub_title_df + row_df_ind,
                                     row_offset + 1 + column_df_ind,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_ind + 1 + space_sub_title_df,
                                     row_offset,
                                     row_ind + space_sub_title_df + row_df_ind,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})
        
        
        # Writting subtitle Agriculture
        space_section = 2
        sub_title_7 = "Agriculture"
        row_agri = row_ind + space_title_df + (row_df_ind + 1) + space_section #+1 df header
        worksheet.write(row_agri, column_offset, sub_title_7, workbook.add_format(sub_title_format))
        
        # Writting df agriculture
        space_sub_title_df = 2
        df_regional_agri.to_excel(writer, sheet_name, startrow= row_agri + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_agri + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_agri = df_regional_agri.shape[0]
        column_df_agri = df_regional_agri.shape[1]
        
        
        worksheet.conditional_format(row_agri + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_agri + space_sub_title_df + row_df_agri - 1,
                                     row_offset + 1 + column_df_agri,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_agri + space_sub_title_df + row_df_agri,
                                     row_offset + 1,
                                     row_agri + space_sub_title_df + row_df_agri,
                                     row_offset + 1 + column_df_agri,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_agri + 1 + space_sub_title_df,
                                     row_offset,
                                     row_agri + space_sub_title_df + row_df_agri,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})
        
        
        # Writting subtitle transport
        space_section = 2
        sub_title_8 = "Transport"
        row_trans = row_agri + space_title_df + (row_df_agri + 1) + space_section #+1 df header
        worksheet.write(row_trans, column_offset, sub_title_8, workbook.add_format(sub_title_format))
        
        # Writting df trasport
        space_sub_title_df = 2
        df_regional_transport.to_excel(writer, sheet_name, startrow= row_trans + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_trans + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_trans = df_regional_transport.shape[0]
        column_df_trans = df_regional_transport.shape[1]
        
        
        worksheet.conditional_format(row_trans + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_trans + space_sub_title_df + row_df_trans - 1,
                                     row_offset + 1 + column_df_trans,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_trans + space_sub_title_df + row_df_trans,
                                     row_offset + 1,
                                     row_trans + space_sub_title_df + row_df_trans,
                                     row_offset + 1 + column_df_trans,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_trans + 1 + space_sub_title_df,
                                     row_offset,
                                     row_trans + space_sub_title_df + row_df_trans,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(regional_format)})
        
        
        
        # Writting subtitle countries with incomplete WB data
        space_section = 2
        sub_title_9 = "Countries with incomplete World Bank data"
        row_wb = row_trans + space_title_df + (row_df_trans + 1) + space_section #+1 df header
        worksheet.write(row_wb, column_offset, sub_title_9, workbook.add_format(sub_title_format))
        
        
        # Writting df wb
        space_sub_title_df = 2
        df_incomplete_countries.to_excel(writer, sheet_name, startrow= row_wb + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_wb + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_wb = df_incomplete_countries.shape[0]
        column_df_wb = df_incomplete_countries.shape[1]
        
        
        worksheet.conditional_format(row_wb + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_wb + space_sub_title_df + row_df_wb - 1,
                                     row_offset + 1 + column_df_wb,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_wb + space_sub_title_df + row_df_wb,
                                     row_offset + 1,
                                     row_wb + space_sub_title_df + row_df_wb,
                                     row_offset + 1 + column_df_wb,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        # Columns width
        num_columns_excel = column_df_trans # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,48) # width of the first column
        worksheet.set_column(column_offset + 1,num_columns_excel,17) # width of the remaining columns
        
        
        # Save excel file
        writer.save()   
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
        
        
    
        
        


