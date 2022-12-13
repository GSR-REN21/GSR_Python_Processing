# -*- coding: utf-8 -*-
"""
Created on Mon May 16 19:50:06 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
import warnings
from datetime import datetime
warnings.filterwarnings('ignore')


class Industry:
    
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

    def calculate_industry_consump (self, df, df_sector_disconnected, sector_disconnected_additional_data, df_raw_series, adj_series, year):
        
        tfec_industry = df["Total"]["Industry"] + df["Total"]["Agriculture/forestry"] + df["Total"]["Fishing"]
        tfec_industry_elec = df["Electricity"]["Industry"] + df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"]
    
        tfec_heat_indus = df["Total"]["Industry"] - df["Electricity"]["Industry"]
        tfec_heat_agri = df["Total"]["Agriculture/forestry"] - df["Electricity"]["Agriculture/forestry"]
        tfec_heat_fish = df["Total"]["Fishing"] - df["Electricity"]["Fishing"]
        renew_power_heat = sector_disconnected_additional_data[year]['Renewable Electricity Industry']*1000/df_sector_disconnected[year]['Share (%) - TFEC - Electricity - Renewable']
        
        tfec_heat_industry = tfec_heat_indus + tfec_heat_agri + tfec_heat_fish + renew_power_heat 
        
        # //// Renewables ////
        
        renew_elec_adj_share = adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw_series[year]["Electricity consumption"]
        renew_heat_prod_share = df_raw_series[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        bio_heat_industry = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture - Renewable direct ']
        
        a = df["Electricity"]["Industry"]
        b = df["Electricity"]["Agriculture/forestry"]
        c = df["Electricity"]["Fishing"]
        renew_elec_industry = (a+b+c)*renew_elec_adj_share
        
        a = df["Solar thermal"]["Industry"]
        b = df["Solar thermal"]["Agriculture/forestry"]
        c = df["Solar thermal"]["Fishing"]
        solar_heat_industry = (a+b+c)
        
        a = df["Geothermal"]["Industry"]
        b = df["Geothermal"]["Agriculture/forestry"]
        c = df["Geothermal"]["Fishing"]  
        geo_industry = (a+b+c)
        
        
        a = df["Heat"]["Industry"]
        b = df["Heat"]["Agriculture/forestry"]
        c = df["Heat"]["Fishing"]  
        renew_heat_industry = (a+b+c)*renew_heat_prod_share
        
        renew_industry = bio_heat_industry + renew_elec_industry + solar_heat_industry + geo_industry + renew_heat_industry
        
        fossil_industry = tfec_industry - renew_industry
        
        
        values_industry = [tfec_industry,
                           tfec_industry_elec,
                           tfec_heat_industry,
                           fossil_industry,
                           renew_industry]
                           
        
        industry_variables = ['TFEC (TJ) - Industry',
                              'TFEC (TJ) - Industry - Electricity',
                              'TFEC (TJ) - Industry - Heat',
                              'TFEC (TJ) - Industry - Fossil fuels',
                              'TFEC (TJ) - Industry - Renewable']


        data = {"Variable": industry_variables, year: values_industry}
        df_industry_consumption = pd.DataFrame(data)
        df_industry_consumption.set_index("Variable", drop=True, inplace=True)  
        
        return df_industry_consumption
        

    def calculate_industry_consump_shares (self, df, df_industry_consumption, df_adj_series, sector_disconnected_additional_data, df_raw, year):
        
        tfec_industry = df["Total"]["Industry"] + df["Total"]["Agriculture/forestry"] + df["Total"]["Fishing"]

        share_fossil = df_industry_consumption[year]['TFEC (TJ) - Industry - Fossil fuels']/tfec_industry

        renew_industry = df_industry_consumption[year]['TFEC (TJ) - Industry - Renewable']
        share_renew = renew_industry/tfec_industry
        
        #renew_elec = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000 # values in exajoules
        renew_elec_adj_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable'] / df_raw[year]["Electricity consumption"]
        renew_elec = (df["Electricity"]["Industry"] + df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"])*renew_elec_adj_share
        share_renew_elec = renew_elec/tfec_industry


        dhc_industry = df["Heat"]["Industry"] + df["Heat"]["Agriculture/forestry"] + df["Heat"]["Fishing"]
        renew_dhc_industry = dhc_industry * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        bioenergy_industry = df_raw[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture'] + renew_dhc_industry
        share_bioenergy = bioenergy_industry/tfec_industry
        
        
        solar_heat_industry = df["Solar thermal"]["Industry"] + df["Solar thermal"]["Agriculture/forestry"] + df["Solar thermal"]["Fishing"]
        share_solar_heat = solar_heat_industry/tfec_industry
        
        geo_heat_industry = df["Geothermal"]["Industry"] + df["Geothermal"]["Agriculture/forestry"] + df["Geothermal"]["Fishing"]
        share_geo_heat = geo_heat_industry/tfec_industry
        
        
        industry_shares_values = [share_fossil,
                                  share_renew,
                                  share_renew_elec,
                                  share_bioenergy,
                                  share_solar_heat,
                                  share_geo_heat] 
        
        industry_shares_variables = ['Share (%) - Industry TFEC - Fossil fuels',
                                     'Share (%) - Industry TFEC - Renewable',
                                     'Share (%) - Industry TFEC - Electricity - Renewable',
                                     'Share (%) - Industry TFEC - Modern Bioenergy',
                                     'Share (%) - Industry TFEC - Solar Heat',
                                     'Share (%) - Industry TFEC - Geothermal']
        
        
        data = {"Variable": industry_shares_variables, year: industry_shares_values}
        df_industry_shares = pd.DataFrame(data)
        df_industry_shares.set_index("Variable", drop=True, inplace=True)  
        
        return df_industry_shares
    
    
    
    def calculate_heat_industry (self, df, df_raw, df_adj_series, sector_disconnected_additional_data, year):
        
        tfec_industry = df["Total"]["Industry"] + df["Total"]["Agriculture/forestry"] + df["Total"]["Fishing"]

        tfec_elec_industry = df["Electricity"]["Industry"] + df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"]

        renew_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]['Electricity consumption']
        renew_ele_industry_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000 # values in exajoules
        tfec_elec_for_heat_industry = renew_ele_industry_heat/renew_share
        non_renew_ele_industry_heat = tfec_elec_for_heat_industry - renew_ele_industry_heat
        tfec_heat_industry = tfec_industry - tfec_elec_industry + tfec_elec_for_heat_industry
        
        # Renewables
        dhc_ind = df["Heat"]["Industry"]
        dhc_agri = df["Heat"]["Agriculture/forestry"]
        dhc_fishing = df["Heat"]["Fishing"]
        renew_dhc_industry = (dhc_ind + dhc_agri + dhc_fishing)*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        bioenergy_industry = df_raw[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture']
        solar_heat_industry = df["Solar thermal"]["Industry"] + df["Solar thermal"]["Agriculture/forestry"] + df["Solar thermal"]["Fishing"]
        geo_heat_industry = df["Geothermal"]["Industry"] + df["Geothermal"]["Agriculture/forestry"] + df["Geothermal"]["Fishing"]        
        direct_renew_industry = bioenergy_industry + solar_heat_industry + geo_heat_industry
        modern_renew_industry = renew_dhc_industry + direct_renew_industry + renew_ele_industry_heat
        
        # Fossils
        non_renew_elec_heat = tfec_elec_for_heat_industry - renew_ele_industry_heat
        direct_fossil = tfec_heat_industry - modern_renew_industry
        
        # Renew
        renew_heat_industry = tfec_heat_industry - direct_fossil

        dhc_industry = dhc_ind + dhc_agri + dhc_fishing
        non_renew_dhc_industry = dhc_industry - renew_dhc_industry
        
        bioenergy_industry_dhc = bioenergy_industry + (renew_dhc_industry*0.95)
        
        heat_industry_values = [tfec_heat_industry,
                                direct_fossil,   
                                renew_heat_industry,
                                tfec_elec_for_heat_industry,
                                renew_ele_industry_heat,
                                non_renew_ele_industry_heat,
                                bioenergy_industry_dhc,
                                bioenergy_industry,
                                dhc_industry,
                                renew_dhc_industry,
                                non_renew_dhc_industry,
                                solar_heat_industry,
                                geo_heat_industry]
        
        heat_industry_variables = ['TFEC (TJ) - Industry - Heat',
                                   'TFEC (TJ) - Industry - Heat - Fossil fuels',
                                   'TFEC (TJ) - Industry - Heat - Renewable',
                                   'TFEC (TJ) - Industry - Heat - Elec',
                                   'TFEC (TJ) - Industry - Heat - Elec - Renewable',
                                   'TFEC (TJ) - Industry - Heat - Elec - Non-renewable',
                                   'TFEC (TJ) - Industry - Heat - Modern Bioenergy',
                                   'TFEC (TJ) - Industry - Heat - Modern Bioenergy (excl. District Heat)',
                                   'TFEC (TJ) - Industry - Heat - District Heat',
                                   'TFEC (TJ) - Industry - Heat - District Heat - Renewable',
                                   'TFEC (TJ) - Industry - Heat - District Heat - Non-renewable',
                                   'TFEC (TJ) - Industry - Heat - Solar heat',
                                   'TFEC (TJ) - Industry - Heat - Geothermal']

        data = {"Variable": heat_industry_variables, year: heat_industry_values}
        df_industry_heat = pd.DataFrame(data)
        df_industry_heat.set_index("Variable", drop=True, inplace=True)  
        
        return df_industry_heat
        
    
    def calculate_heat_industry_shares(self, df_industry_heat, year):

        df_heat_industry_shares = df_industry_heat.copy()
        list_names = df_heat_industry_shares.index
        l = []
        for i, value in enumerate(list_names):
            new_value = value.replace("(TJ)", "")
            l.append("Share (%) - " + new_value)
        
        df_heat_industry_shares.index = l
        heat_output = df_heat_industry_shares[year][0]
        l = [df_heat_industry_shares.index[0]]
        df_heat_industry_shares.drop(index = l, inplace=True)
        df_heat_industry_shares[year] = df_heat_industry_shares[year]/heat_output
        
        return df_heat_industry_shares


    def correct_industry_heat_def(self, df_to_correct, df_electricity_s_d_def):

        for i in range(-2, -df_to_correct.shape[1] - 1, -1):
            total_elec_heat = df_to_correct.iloc[3, i + 1]
            diff_share = df_electricity_s_d_def.iloc[1, i + 1] - df_electricity_s_d_def.iloc[1, i]
            df_to_correct.iloc[3, i] = total_elec_heat * (1 - diff_share)

        for i in range(0, df_to_correct.shape[1]):
            df_to_correct.iloc[5, i] = df_to_correct.iloc[3, i] - df_to_correct.iloc[4, i]

        return df_to_correct

    def correct_industry_heat_shares(self, df_to_correct, df_consump):
        for i in range(0, df_to_correct.shape[1]):
            df_to_correct.iloc[2, i] = df_consump.iloc[3, i] / df_consump.iloc[0, i]
            df_to_correct.iloc[3, i] = df_consump.iloc[4, i] / df_consump.iloc[0, i]
            df_to_correct.iloc[4, i] = df_consump.iloc[5, i] / df_consump.iloc[0, i]

        return df_to_correct

    def create_excel(self, country_name, country_code, df_industry_consump_def, df_industry_shares_def, df_industry_heat_def, df_industry_heat_shares_def):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        # Build the excel writter. Needed for styling
        writer = pd.ExcelWriter(self.path + "\\Results\\" + f"{country_name}"+ "\\" + f"GSR_Industry_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Industry"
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
        sheet_title = "INDUSTRY"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Heat Consumption
        sub_title = "Industry Consumption"
        row_industry_consump = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_industry_consump, column_offset, sub_title, workbook.add_format(sub_title_format))

        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_industry_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        

        # Writting df Industry Consumption
        space_sub_title_df = 1
        df_industry_consump_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_consump = df_industry_consump_def.shape[0]
        column_df_industry_consump = df_industry_consump_def.shape[1]
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_industry_consump,
                                     row_offset + 1 + column_df_industry_consump,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_industry_consump,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_format)})   
        
        # Writting sub sub title Shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_industry_consump + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Industry consumption shares
        
        space_sub_title_df = 1
        df_industry_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_shares = df_industry_shares_def.shape[0]
        column_df_industry_shares = df_industry_shares_def.shape[1]
        

        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_industry_shares,
                                     row_offset + 1 + column_df_industry_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_industry_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_shares_format)})  
        
        
        
        
        # Writting sub title Heat in Industry
        space_section = 2
        sub_title = "Heat in Industry"
        row_heat_build = row_shares + 1 + (row_df_industry_shares + 1) + space_section #+1 df header
        worksheet.write(row_heat_build, column_offset, sub_title, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Consumption (TJ)"
        row_consump = row_heat_build + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Industry heat
        space_sub_title_df = 1
        df_industry_heat_def.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_heat = df_industry_heat_def.shape[0]
        column_df_industry_heat = df_industry_heat_def.shape[1]
        

        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_consump + space_sub_title_df + row_df_industry_heat,
                                     row_offset + 1 + column_df_industry_heat,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        
        worksheet.conditional_format(row_consump + 1 + space_sub_title_df,
                                     row_offset,
                                     row_consump + space_sub_title_df + row_df_industry_heat,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consumption_heat_format)})
        
        # Writting df Industry heat shares
        space_sub_section = 2
        sub_sub_title = "Shares (%)"
        row_shares = row_consump + (row_df_industry_heat + 1) + space_sub_section
        worksheet.write(row_shares, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))

        # Writting df Building consumption shares
        
        space_sub_title_df = 1
        df_industry_heat_shares_def.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_industry_heat_shares = df_industry_heat_shares_def.shape[0]
        column_df_industry_heat_shares = df_industry_heat_shares_def.shape[1]


        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_shares + space_sub_title_df + row_df_industry_heat_shares,
                                     row_offset + 1 + column_df_industry_heat_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
        worksheet.conditional_format(row_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_shares + space_sub_title_df + row_df_industry_heat_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(consump_heat_shares_format)})  



        # Columns width
        num_columns_excel = column_df_industry_consump # all df's have the same number of columns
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
        
        
        
        
        
        
        
        
        
        
        
        
    