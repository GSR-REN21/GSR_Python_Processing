# -*- coding: utf-8 -*-
"""
Created on Tue Apr  5 23:32:45 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


class Buildings:
    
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


    def calculate_build_consump (self, df, df_raw, df_adj_series, sector_disconnected_additional_data, year):
        
        tfec_resi = df["Total"]["Residential"]
        tfec_comme = df["Total"]["Commercial and public services"]
        tfec_build = tfec_resi + tfec_comme
        
        
        tfec_elec_resi = df["Electricity"]["Residential"]
        tfec_elec_comme = df["Electricity"]["Commercial and public services"]
        tfec_elec_build = tfec_elec_resi + tfec_elec_comme
        
        
        renew_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]['Electricity consumption']
        renew_ele_build_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Buildings'])*1000 # values in exajoules
        tfec_elec_for_heat_build = renew_ele_build_heat/renew_share
        tfec_heat_build = tfec_build - tfec_elec_build + tfec_elec_for_heat_build
        
        
        # Substract the tfec_elec_for_heat_build
        tfec_elec_build = tfec_elec_build - tfec_elec_for_heat_build
        
        # Renewables
        # dhc_resi = df["Heat"]["Residential"]
        # dhc_comme = df["Heat"]["Commercial and public services"]
        # renew_dhc_build = (dhc_resi + dhc_comme)*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        # bioenergy_build = df_raw[year]['Modern renewable heat (TJ) - Bioenergy buildings']
        # solar_heat_build = df["Solar thermal"]["Residential"] + df["Solar thermal"]["Commercial and public services"]
        # geo_heat_build = df["Geothermal"]["Residential"] + df["Geothermal"]["Commercial and public services"]
        # direct_renew_build = bioenergy_build + solar_heat_build + geo_heat_build
        # modern_renew_build = renew_dhc_build + direct_renew_build + renew_ele_build_heat
        
        # Fossils
        # non_renew_elec_heat = tfec_elec_for_heat_build - renew_ele_build_heat
        trad_bio = df_raw[year]['Traditional Biomass (TJ)']
        # direct_fossil = tfec_heat_build - non_renew_elec_heat - modern_renew_build - trad_bio
        # all_fossil = direct_fossil + non_renew_elec_heat
        
        # Renew
        
        bio_heat_build = df_raw[year]['Modern renewable heat (TJ) - Bioenergy buildings']
        
        a = df["Electricity"]["Residential"]
        b = df["Electricity"]["Commercial and public services"]
        renew_elec_adj_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]["Electricity consumption"]
        renew_elec_build = (a+b)*renew_elec_adj_share
        
        a = df["Solar thermal"]["Residential"]
        b = df["Solar thermal"]["Commercial and public services"] 
        solar_heat_build = (a+b)
        
        a = df["Geothermal"]["Residential"]
        b = df["Geothermal"]["Commercial and public services"] 
        geo_build = (a+b)
        
        a = df["Heat"]["Residential"]
        b = df["Heat"]["Commercial and public services"]
        renew_heat_prod_share = df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        renew_heat_build = (a+b)*renew_heat_prod_share
        
        renew_build = bio_heat_build + renew_elec_build + solar_heat_build + geo_build + renew_heat_build
        
        
        # Fossils
        # non_renew_elec_heat = tfec_elec_for_heat_build - renew_ele_build_heat
        # trad_bio = df_raw[year]['Traditional Biomass (TJ)']
        # direct_fossil = tfec_heat_build - non_renew_elec_heat - modern_renew_build - trad_bio
        all_fossil = tfec_build - renew_build
        
        
        
        
        # renew_build = tfec_build - all_fossil - trad_bio
        
    
        build_values = [tfec_build,
                        tfec_elec_build,
                        tfec_heat_build,
                        all_fossil,
                        renew_build,
                        trad_bio]
                        
        build_variables = ['TFEC (TJ) - Buildings',
                           'TFEC (TJ) - Buildings - Electricity',
                           'TFEC (TJ) - Buildings - Heat',
                           'TFEC (TJ) - Buildings - Fossil fuels and nuclear',
                           'TFEC (TJ) - Buildings - Renewable',
                           'TFEC (TJ) - Buildings - Traditional Biomass']


        data = {"Variable": build_variables, year: build_values}
        df_build_consumption = pd.DataFrame(data)
        df_build_consumption.set_index("Variable", drop=True, inplace=True)  
        
        return df_build_consumption
    

    def calculate_build_consump_shares (self, df, df_raw, df_adj_series, sector_disconnected_additional_data, df_build_consumption, year):

        tfec_resi = df["Total"]["Residential"]
        tfec_comme = df["Total"]["Commercial and public services"]
        tfec_build = tfec_resi + tfec_comme
        
        share_fossil = df_build_consumption[year]['TFEC (TJ) - Buildings - Fossil fuels and nuclear']/tfec_build
        
        
        trad_bio = df_raw[year]['Traditional Biomass (TJ)']
        share_trad_bio = trad_bio/tfec_build
        
        renew_build = df_build_consumption[year]['TFEC (TJ) - Buildings - Renewable']
        share_renew = renew_build/tfec_build

        a = df["Electricity"]["Residential"]
        b = df["Electricity"]["Commercial and public services"]
        renew_elec_adj_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]["Electricity consumption"]
        renew_elec = (a+b)*renew_elec_adj_share
        renew_elec_heat_build = (sector_disconnected_additional_data[year]['Renewable Electricity Buildings'])*1000 # values in exajoules
        # renew_elec_build = renew_elec_heat_build + renew_elec
        renew_elec_build = renew_elec
        share_renew_elec = renew_elec_build/tfec_build
        
        dhc_resi = df["Heat"]["Residential"]
        dhc_comme = df["Heat"]["Commercial and public services"]
        renew_dhc_build = (dhc_resi + dhc_comme)*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        
        bioenergy_build = df_raw[year]['Modern renewable heat (TJ) - Bioenergy buildings'] + renew_dhc_build
        share_bioenergy = bioenergy_build/tfec_build
        
        
        solar_heat_build = df["Solar thermal"]["Residential"] + df["Solar thermal"]["Commercial and public services"]
        share_solar_heat = solar_heat_build/tfec_build
        
        geo_heat_build = df["Geothermal"]["Residential"] + df["Geothermal"]["Commercial and public services"]
        share_geo_heat = geo_heat_build/tfec_build
        
        
        
        build_shares_values = [share_fossil,
                               share_trad_bio,
                               share_renew,
                               share_renew_elec,
                               share_bioenergy,
                               share_solar_heat,
                               share_geo_heat] 
        
        build_shares_variables = ['Share (%) - Buildings TFEC - Fossil fuels and nuclear',
                                  'Share (%) - Buildings TFEC - Traditional Biomass',
                                  'Share (%) - Buildings TFEC - Renewable',
                                  'Share (%) - Buildings TFEC - Electricity - Renewable',
                                  'Share (%) - Buildings TFEC - Modern Bioenergy',
                                  'Share (%) - Buildings TFEC - Solar Heat',
                                  'Share (%) - Buildings TFEC - Geothermal']
        
        data = {"Variable": build_shares_variables, year: build_shares_values}
        df_build_shares = pd.DataFrame(data)
        df_build_shares.set_index("Variable", drop=True, inplace=True)  
        
        return df_build_shares
    
    

    def calculate_heat_build (self, df, df_raw, df_adj_series, sector_disconnected_additional_data, year):
        
        
        tfec_resi = df["Total"]["Residential"]
        tfec_comme = df["Total"]["Commercial and public services"]
        tfec_build = tfec_resi + tfec_comme
        
        
        tfec_elec_resi = df["Electricity"]["Residential"]
        tfec_elec_comme = df["Electricity"]["Commercial and public services"]
        tfec_elec_build = tfec_elec_resi + tfec_elec_comme
        
        renew_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]['Electricity consumption']
        renew_ele_build_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Buildings'])*1000 # values in exajoules
        tfec_elec_for_heat_build = renew_ele_build_heat/renew_share
        non_renew_ele_build_heat = tfec_elec_for_heat_build - renew_ele_build_heat
        tfec_heat_build = tfec_build - tfec_elec_build + tfec_elec_for_heat_build
        
        
        # Renewables
        dhc_resi = df["Heat"]["Residential"]
        dhc_comme = df["Heat"]["Commercial and public services"]
        renew_dhc_build = (dhc_resi + dhc_comme)*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        bioenergy_build = df_raw[year]['Modern renewable heat (TJ) - Bioenergy buildings']
        solar_heat_build = df["Solar thermal"]["Residential"] + df["Solar thermal"]["Commercial and public services"]
        geo_heat_build = df["Geothermal"]["Residential"] + df["Geothermal"]["Commercial and public services"]
        direct_renew_build = bioenergy_build + solar_heat_build + geo_heat_build
        modern_renew_build = renew_dhc_build + direct_renew_build + renew_ele_build_heat
        
        # Fossils
        non_renew_elec_heat = tfec_elec_for_heat_build - renew_ele_build_heat
        trad_bio = df_raw[year]['Traditional Biomass (TJ)']
        direct_fossil = tfec_heat_build - non_renew_elec_heat - modern_renew_build - trad_bio
        
        # Renew
        # renew_heat_build = tfec_heat_build - direct_fossil
        
        renew_heat_build = modern_renew_build
        
        
        renew_dhc_build = (df["Heat"]["Residential"] + df["Heat"]["Commercial and public services"])*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        dhc_build = df["Heat"]["Residential"] + df["Heat"]["Commercial and public services"]
        non_renew_dhc_build = dhc_build - renew_dhc_build
        
        
        
        
        bioenergy_build_dhc = bioenergy_build + (renew_dhc_build*0.95)
    

    
        
        heat_build_values = [tfec_heat_build,
                             direct_fossil,
                             renew_heat_build,
                             tfec_elec_for_heat_build,
                             renew_ele_build_heat,
                             non_renew_ele_build_heat,
                             bioenergy_build_dhc,
                             bioenergy_build,
                             dhc_build,
                             renew_dhc_build,
                             non_renew_dhc_build,
                             solar_heat_build,
                             geo_heat_build,
                             trad_bio]
        
        heat_build_variables = ['TFEC (TJ) - Buildings - Heat',
                                'TFEC (TJ) - Buildings - Heat - Fossil fuels',
                                'TFEC (TJ) - Buildings - Heat - Renewable',
                                'TFEC (TJ) - Buildings - Heat - Elec',
                                'TFEC (TJ) - Buildings - Heat - Elec - Renewable',
                                'TFEC (TJ) - Buildings - Heat - Elec - Non-renewable',
                                'TFEC (TJ) - Buildings - Heat - Modern Bioenergy',
                                'TFEC (TJ) - Buildings - Heat - Modern Bioenergy (excl. District Heat)',
                                'TFEC (TJ) - Buildings - Heat - District Heat',
                                'TFEC (TJ) - Buildings - Heat - District Heat - Renewable',
                                'TFEC (TJ) - Buildings - Heat - District Heat - Non-renewable',
                                'TFEC (TJ) - Buildings - Heat - Solar heat',
                                'TFEC (TJ) - Buildings - Heat - Geothermal',
                                'TFEC (TJ) - Buildings - Heat - Traditional Biomass']


        data = {"Variable": heat_build_variables, year: heat_build_values}
        df_build_heat = pd.DataFrame(data)
        df_build_heat.set_index("Variable", drop=True, inplace=True)  
        
        return df_build_heat
    

    def calculate_heat_build_shares(self, df_build_heat, year):

        df_heat_build_shares = df_build_heat.copy()
        list_names = df_heat_build_shares.index
        l = []
        for i, value in enumerate(list_names):
            new_value = value.replace("(TJ)", "")
            l.append("Share (%) - " + new_value)
        
        
        df_heat_build_shares.index = l
        heat_output = df_heat_build_shares[year][0]
        l = [df_heat_build_shares.index[0]]
        df_heat_build_shares.drop(index = l, inplace=True)
        df_heat_build_shares[year] = df_heat_build_shares[year]/heat_output
        
        return df_heat_build_shares

    def correct_build_heat_def(self, df_to_correct, df_electricity_s_d_def):

        for i in range(-2, -df_to_correct.shape[1] - 1, -1):
            total_elec_heat = df_to_correct.iloc[3, i + 1]
            diff_share = df_electricity_s_d_def.iloc[1, i + 1] - df_electricity_s_d_def.iloc[1, i]
            df_to_correct.iloc[3, i] = total_elec_heat * (1 - diff_share)

        for i in range(0, df_to_correct.shape[1]):
            df_to_correct.iloc[5, i] = df_to_correct.iloc[3, i] - df_to_correct.iloc[4, i]

        return df_to_correct

    def correct_build_heat_shares(self, df_to_correct, df_consump):
        for i in range(0, df_to_correct.shape[1]):
            df_to_correct.iloc[2, i] = df_consump.iloc[3, i] / df_consump.iloc[0, i]
            df_to_correct.iloc[3, i] = df_consump.iloc[4, i] / df_consump.iloc[0, i]
            df_to_correct.iloc[4, i] = df_consump.iloc[5, i] / df_consump.iloc[0, i]

        return df_to_correct
    
    def create_excel(self, country_name, country_code, df_build_consumption, df_build_shares, df_build_heat, df_heat_build_shares):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        # Build the excel writter. Needed for styling
        writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Buildings_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Buildings"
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
        
        consumption_format = self.cell_format(font, 11, self.white, self.blue_d, False, True, 'left', False, "general")
        consump_shares_format = self.cell_format(font, 11, self.white, self.blue_l, False, True, 'left', False, "general")
        
        consumption_heat_format = self.cell_format(font, 11, self.white, self.orange, False, True, 'left', False, "general")
        consump_heat_shares_format = self.cell_format(font, 11, self.white, self.yellow, False, True, 'left', False, "general")
        
        
        # Writting Title
        sheet_title = "BUILDINGS"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Heat Consumption
        sub_title = "Buildings Consumption"
        row_heat_consump = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_heat_consump, column_offset, sub_title, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_heat_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        
        # Writting df Heat Consumption
        space_sub_title_df = 1
        df_build_consumption.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_build_consump = df_build_consumption.shape[0]
        column_df_build_consump = df_build_consumption.shape[1]
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_build_consump,
                                     row_offset + 1 + column_df_build_consump,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_build_consump,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_format)})   
        
        
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_build_consump + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        # Writting df Building consumption shares
        
        space_sub_title_df = 1
        df_build_shares.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_build_shares = df_build_shares.shape[0]
        column_df_build_shares = df_build_shares.shape[1]
        

        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_build_shares,
                                     row_offset + 1 + column_df_build_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_build_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_shares_format)})  
        
        
        
        
        # Writting sub title Heat in Buildings
        space_section = 2
        sub_title = "Heat in Buildings"
        row_heat_build = row_shares + 1 + (row_df_build_shares + 1) + space_section #+1 df header
        worksheet.write(row_heat_build, column_offset, sub_title, workbook.add_format(sub_title_format))
        
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_heat_build + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Building heat
        space_sub_title_df = 1
        df_build_heat.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_build_heat = df_build_heat.shape[0]
        column_df_build_heat = df_build_heat.shape[1]
        

        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_build_heat,
                                     row_offset + 1 + column_df_build_heat,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_build_heat,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_heat_format)})
        
        # Writting df Building heat shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_build_heat + 1) + space_sub_section
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))

        # Writting df Building consumption shares
        
        space_sub_title_df = 1
        df_heat_build_shares.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_build_heat_shares = df_heat_build_shares.shape[0]
        column_df_build_heat_shares = df_heat_build_shares.shape[1]


        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_build_heat_shares,
                                     row_offset + 1 + column_df_build_heat_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_build_heat_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_heat_shares_format)})  

        
        # Columns width
        num_columns_excel = column_df_build_consump # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,65) # width of the first column
        worksheet.set_column(column_offset + 1,num_columns_excel,12) # width of the remaining columns
        
        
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
        