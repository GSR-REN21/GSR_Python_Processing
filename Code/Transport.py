# -*- coding: utf-8 -*-
"""
Created on Fri Apr  1 17:08:58 2022

@author: Nicolas Achury
"""
import pandas as pd
import os
from datetime import datetime
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

class Transport:
    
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
        
    def calculate_trans_consump(self,sector_disconnected_values, sector_disconnected_additional_data, year):
        
        transp_consump = sector_disconnected_additional_data[year]['TFEC (TJ) - Transport']
        transp_renew_energy = sector_disconnected_values[year]['Share (%) - TFEC - Transport - Renewable']*transp_consump
        transp_fossil = transp_consump - transp_renew_energy
        transp_elec = sector_disconnected_additional_data[year]['Electricity Transport']
        transp_renew_elec = transp_elec*sector_disconnected_values[year]['Share (%) - TFEC - Electricity - Renewable']
        transp_non_renew_elec = transp_elec - transp_renew_elec
        transp_biofuels = sector_disconnected_additional_data[year]['Biofuels Transport']
        
        transp_values = [transp_consump,
                          transp_fossil, 
                          transp_renew_energy,
                          transp_elec,
                          transp_renew_elec,
                          transp_non_renew_elec,
                          transp_biofuels]
                         
                         
        transp_variables = ['TFEC (TJ) - Transport',
                            'TFEC (TJ) - Transport - Fossil fuels',
                            'TFEC (TJ) - Transport - Renewable',
                            'TFEC (TJ) - Transport - Electricity',
                            'TFEC (TJ) - Transport - Electricity - Renewable',
                            'TFEC (TJ) - Transport - Electricity - Non-renewable',
                            'TFEC (TJ) - Transport - Biofuels']
              
        
        data = {"Variable": transp_variables, year: transp_values}
        df_transp_consumption = pd.DataFrame(data)
        df_transp_consumption.set_index("Variable", drop=True, inplace=True)  
        
        return df_transp_consumption
                     
      
        
    def calculate_trans_consump_shares(self, df_transp_consumption, year):
        
        
        df_trans_consump_shares = df_transp_consumption.copy()
        list_names = df_trans_consump_shares.index
        l = []
        for i, value in enumerate(list_names):
            l.append("Share (%) - " + value)
        
        df_trans_consump_shares.index = l
        trans_consump = df_trans_consump_shares[year][0]
        l = [df_trans_consump_shares.index[0]]
        df_trans_consump_shares.drop(index = l, inplace=True)
        df_trans_consump_shares[year] = df_trans_consump_shares[year]/trans_consump
        
        return df_trans_consump_shares
        
        
    def create_excel(self, country_name, country_code, df_transp_consumption_def, df_transp_consump_shares_def):
    
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        
        # Create Directory
        if country_name == "World":    
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Transport_{yearNow}_{country_code}.xlsx", engine='xlsxwriter')    
        else:
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Transport_{yearNow}_{country_code}.xlsx", engine='xlsxwriter')        
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Transport"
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
        
        consumption_format = self.cell_format(font, 11, self.white, self.purple, False, True, 'left', False, "general")
        consump_shares_format = self.cell_format(font, 11, self.white, self.purple_l, False, True, 'left', False, "general")
        
        
        # Writting Title
        sheet_title = "TRANSPORT"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))

        
        # Writting subtitle Transport Consumption
        sub_title = "Transport Consumption"
        row_heat_consump = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_heat_consump, column_offset, sub_title, workbook.add_format(sub_title_format))
        

        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_heat_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))

        
        # Writting df Transport Consumption
        space_sub_title_df = 1
        df_transp_consumption_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_transp_consump = df_transp_consumption_def.shape[0]
        column_df_transp_consump = df_transp_consumption_def.shape[1]
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                      row_offset + 1,
                                      row_consump + space_sub_title_df + row_df_transp_consump,
                                      row_offset + 1 + column_df_transp_consump,
                                      {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                      row_offset,
                                      row_consump + space_sub_title_df + row_df_transp_consump,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(consumption_format)})   
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_transp_consump + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))        
        
        
        
        # Writting df Heat shares
        space_sub_title_df = 1
        df_transp_consump_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_transp_shares = df_transp_consump_shares_def.shape[0]
        column_df_transp_shares = df_transp_consump_shares_def.shape[1]
        
        
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                      row_offset + 1,
                                      row_shares + space_sub_title_df + row_df_transp_shares,
                                      row_offset + 1 + column_df_transp_shares,
                                      {'type': 'no_blanks','format': workbook.add_format(percentage_format)})     
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                      row_offset,
                                      row_shares + space_sub_title_df + row_df_transp_shares,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(consump_shares_format)}) 
        

        
        # Columns width
        num_columns_excel = column_df_transp_consump # all df's have the same number of columns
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
