# -*- coding: utf-8 -*-
"""
Created on Sun Mar 27 22:14:04 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from datetime import datetime
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')



class Power:
    
    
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
        self.GWh_to_TJ = 3.6 # 3.6 TJ = 1 GWh
        
    def calculate_elec_production(self,df_raw,df,year):
        
        # Electricity production is brought is the right shape, just slicing required.
        
        
        df_elec_produc_total = df_raw.iloc[9:10,:]
        
        df_elec_produc = df_raw.iloc[10:21,:]
        l = [df_elec_produc.index[1], df_elec_produc.index[3]] # Drop Nuclear Share and Renewable share 
        df_elec_produc.drop(index = l, inplace=True)
        
        data = {"Variable": ["Electricity Output (GWh) - Fossil"], year: [df['Memo: Fossils']["Electricity output (GWh)"]]}
        df_elec_produc_fossil = pd.DataFrame(data)
        df_elec_produc_fossil.set_index("Variable", drop=True, inplace=True)
        
        df_elec_produc_def = pd.concat([df_elec_produc_total, df_elec_produc_fossil], axis=0)
        df_elec_produc_def = pd.concat([df_elec_produc_def, df_elec_produc], axis=0)
        
        # Convert values to TJ
        df_elec_produc_def = df_elec_produc_def * self.GWh_to_TJ
        
        # Rename variables
        labels = list(df_elec_produc_def.index)
        for i,l in enumerate(labels):
            new = l.replace("(GWh)", "(TJ)")
            labels[i] = new
        
        df_elec_produc_def.index = labels
        
        return df_elec_produc_def
    
    def calculate_elec_production_shares(self, df_elec_produc, year):
        
        
        df_elec_produc_shares = df_elec_produc.copy()
        list_names = df_elec_produc_shares.index
        l = []
        for i, value in enumerate(list_names):
            new_value = value.replace("(TJ)", "")
            l.append("Share (%) - " + new_value)
            
        df_elec_produc_shares.index = l
        elec_output = df_elec_produc_shares[year][0]
        l = [df_elec_produc_shares.index[0]]
        df_elec_produc_shares.drop(index = l, inplace=True)
        df_elec_produc_shares[year] = df_elec_produc_shares[year]/elec_output
        
        return df_elec_produc_shares
    
    
    
    def calculate_elec_consumption(self, df_adj_series, df_raw, year):
        
        df_elec_consump_total = df_raw.iloc[2:3,:]
        df_elec_consump_total.index = ["TFEC (TJ) - Electricity"]
        
        
        elec_renew = df_adj_series[year]["TFEC (TJ) - Electricity - Renewable"]
        elec_nuclear = df_adj_series[year]["TFEC (TJ) - Nuclear"]
        df_elec_consump_fossil = df_elec_consump_total - elec_renew - elec_nuclear
        df_elec_consump_fossil.index = ["TFEC (TJ) - Electricity - Fossil"]
        
        df_elec_nuclear = df_adj_series.iloc[2:3,:]
        df_elec_nuclear.index = ["TFEC (TJ) - Electricity - Nuclear"]

        df_elec_consump = df_adj_series.iloc[6:14,:]
        
        df_elec_consump_def = pd.concat([df_elec_consump_total, df_elec_consump_fossil], axis=0)
        df_elec_consump_def = pd.concat([df_elec_consump_def, df_elec_nuclear], axis=0)
        df_elec_consump_def = pd.concat([df_elec_consump_def, df_elec_consump], axis=0)
        
        
        return df_elec_consump_def
    
    
        
    def calculate_elec_consumption_shares(self, df_elec_consump, year):
        
        
        df_elec_consump_shares = df_elec_consump.copy()
        list_names = df_elec_consump_shares.index
        l = []
        for i, value in enumerate(list_names):
            new_value = value.replace("(TJ)", "")
            l.append("Share (%) - " + new_value)
        
        df_elec_consump_shares.index = l
        elec_consump = df_elec_consump_shares[year][0]
        l = [df_elec_consump_shares.index[0]]
        df_elec_consump_shares.drop(index = l, inplace=True)
        df_elec_consump_shares[year] = df_elec_consump_shares[year]/elec_consump
        
        return df_elec_consump_shares
    
    

    
    def create_excel(self, country_name, country_code, df_elec_produc_def,df_elec_produc_shares_def, df_elec_consump_def, df_elec_consump_shares):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        
        # Create Directory
        if country_name == "World":    
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Power_{yearNow}_{country_code}.xlsx", engine='xlsxwriter')
        else:
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Power_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Power"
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
        
        production_format = self.cell_format(font, 11, self.white, self.yellow, False, True, 'left', False, "general")
        produc_shares_format = self.cell_format(font, 11, self.white, self.blue_l, False, True, 'left', False, "general")
        consumption_format = self.cell_format(font, 11, self.white, self.orange, False, True, 'left', False, "general")
        consump_shares_format = self.cell_format(font, 11, self.white, self.blue_d, False, True, 'left', False, "general")
        
        
        
        
        # Writting Title
        sheet_title = "POWER"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Electricity Production
        sub_title_1 = "Electricity Production"
        row_elec_produc = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_elec_produc, column_offset, sub_title_1, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Production
        space_sub_section = 2
        sub_sub_title_1 = "Production (TJ)"
        row_produc = row_elec_produc + space_sub_section
        worksheet.write(row_produc, column_offset, sub_sub_title_1, workbook.add_format(sub_sub_title_format))
    
        # Writting df Electricity Production
        space_sub_title_df = 1
        df_elec_produc_def.to_excel(writer, sheet_name, startrow= row_produc + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_produc + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_elec_produc = df_elec_produc_def.shape[0]
        column_df_elec_produc = df_elec_produc_def.shape[1]
        
        worksheet.conditional_format(row_produc + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_produc + space_sub_title_df + row_df_elec_produc,
                                     row_offset + 1 + column_df_elec_produc,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_produc + 1 + space_sub_title_df,
                                     row_offset,
                                     row_produc + space_sub_title_df + row_df_elec_produc,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(production_format)})   
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title_2 = "Shares (%)"
        row_shares = row_produc + (row_df_elec_produc + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title_2, workbook.add_format(sub_sub_title_format))
        
        # Writting df Electricity shares
        space_sub_title_df = 1
        df_elec_produc_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_elec_shares = df_elec_produc_shares_def.shape[0]
        column_df_elec_shares = df_elec_produc_shares_def.shape[1]
        
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                      row_offset + 1,
                                      row_shares + space_sub_title_df + row_df_elec_shares,
                                      row_offset + 1 + column_df_elec_shares,
                                      {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                      row_offset,
                                      row_shares + space_sub_title_df + row_df_elec_shares,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(produc_shares_format)}) 
        
        
        
        
        # Writting subtitle Electricity Consumption
        space_section = 2
        sub_title_2 = "Electricity Consumption"
        row_elec_consump = row_shares + (row_df_elec_shares + 1) + space_section + space_sub_title_df
        worksheet.write(row_elec_consump, column_offset, sub_title_2, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title_3 = "Consumption (TJ)"
        row_consump = row_elec_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title_3, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Electricity Consumption
        space_sub_title_df = 1
        df_elec_consump_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_elec_consump = df_elec_consump_def.shape[0]
        column_df_elec_consump = df_elec_consump_def.shape[1]
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_elec_consump,
                                     row_offset + 1 + column_df_elec_consump,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_elec_consump,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_format)})   
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_elec_consump + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        # Writting df Electricity Consumption shares
        space_sub_title_df = 1
        df_elec_consump_shares.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_elec_consump_shares = df_elec_consump_shares.shape[0]
        column_df_elec_consump_shares = df_elec_consump_shares.shape[1]
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_elec_consump_shares,
                                     row_offset + 1 + column_df_elec_consump_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_elec_consump_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_shares_format)})  
        
        
        # Columns width
        num_columns_excel = column_df_elec_produc # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,45) # width of the first column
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
        