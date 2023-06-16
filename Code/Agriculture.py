# -*- coding: utf-8 -*-
"""
Created on Mon May 16 19:50:06 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
import warnings
from pathlib import Path
from datetime import datetime
warnings.filterwarnings('ignore')


class Agriculture:
    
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

    def calculate_agri_consump (self, df, df_sector_disconnected, sector_disconnected_additional_data, df_raw_series, adj_series, year, df_heat_bio):
                
        
        tfec_agri = df["Total"]["Agriculture/forestry"] + df["Total"]["Fishing"]
        
        # Delete double counting
        renew_share = adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw_series[year]['Electricity consumption']
        factor = (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"])/(df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"]+df["Electricity"]["Industry"])
        renew_ele_agri_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000*factor # this value comes from
        # WEB[Electricity][Agriculture] + WEB[Electricity][Fishing] / WEB[Electricity][Industry] + WEB[Electricity][Agriculture] + WEB[Electricity][Fishing]
        tfec_elec_for_heat_agri = renew_ele_agri_heat/renew_share
        
        tfec_agri_elec = df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"] - tfec_elec_for_heat_agri
        
        

        tfec_heat_agri = df["Total"]["Agriculture/forestry"] - df["Electricity"]["Agriculture/forestry"]
        tfec_heat_fish = df["Total"]["Fishing"] - df["Electricity"]["Fishing"]

        factor = (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"]) / (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"] + df["Electricity"]["Industry"])
        renew_power_heat = sector_disconnected_additional_data[year]['Renewable Electricity Industry'] *1000*factor/df_sector_disconnected[year]['Share (%) - TFEC - Electricity - Renewable']

        tfec_heat_agri_total = tfec_heat_agri + tfec_heat_fish + renew_power_heat


        # //// Renewables ////

        renew_elec_adj_share = adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw_series[year]["Electricity consumption"]
        renew_heat_prod_share = df_raw_series[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']
        bio_heat_agri = df_heat_bio[year]['Agriculture (TJ) - Total renewable direct use'] + df_heat_bio[year]['Fishing (TJ) - Total renewable direct use']

        b = df["Electricity"]["Agriculture/forestry"]
        c = df["Electricity"]["Fishing"]
        renew_elec_agri = (b+c)*renew_elec_adj_share

        b = df["Solar thermal"]["Agriculture/forestry"]
        c = df["Solar thermal"]["Fishing"]
        solar_heat_agri = (b+c)

        b = df["Geothermal"]["Agriculture/forestry"]
        c = df["Geothermal"]["Fishing"]
        geo_agri = (b+c)

        b = df["Heat"]["Agriculture/forestry"]
        c = df["Heat"]["Fishing"]
        renew_heat_agri = (b+c)*renew_heat_prod_share

        renew_agri = bio_heat_agri + renew_elec_agri + solar_heat_agri + geo_agri + renew_heat_agri
        fossil_agri = tfec_agri - renew_agri

        values_agri = [tfec_agri,
                       tfec_agri_elec,
                       tfec_heat_agri_total,
                       fossil_agri,
                       renew_agri]

        agri_variables = ['TFEC (TJ) - Agriculture',
                          'TFEC (TJ) - Agriculture - Electricity',
                          'TFEC (TJ) - Agriculture - Heat',
                          'TFEC (TJ) - Agriculture - Fossil fuels',
                          'TFEC (TJ) - Agriculture - Renewable']


        data = {"Variable": agri_variables, year: values_agri}
        df_agri_consumption = pd.DataFrame(data)
        df_agri_consumption.set_index("Variable", drop=True, inplace=True)

        return df_agri_consumption

    def calculate_agri_consump_shares (self, df, df_agri_consumption, df_adj_series, sector_disconnected_additional_data, df_raw, year, df_heat_bio):
        
        tfec_agri = df["Total"]["Agriculture/forestry"] + df["Total"]["Fishing"]
        share_fossil = df_agri_consumption[year]['TFEC (TJ) - Agriculture - Fossil fuels']/tfec_agri
        renew_agri = df_agri_consumption[year]['TFEC (TJ) - Agriculture - Renewable']
        share_renew = renew_agri/tfec_agri

        #renew_elec = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000 # values in exajoules
        renew_elec_adj_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable'] / df_raw[year]["Electricity consumption"]
        renew_elec = (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"])*renew_elec_adj_share
        share_renew_elec = renew_elec/tfec_agri


        dhc_agri = df["Heat"]["Agriculture/forestry"] + df["Heat"]["Fishing"]
        renew_dhc_agri = dhc_agri * df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']

        direct_renew_agri = df_heat_bio[year]['Agriculture (TJ) - Total renewable direct use'] + df_heat_bio[year]['Fishing (TJ) - Total renewable direct use']
        direct_geo_agri = df_heat_bio[year]['Agriculture (TJ) - Geothermal direct use'] + df_heat_bio[year]['Fishing (TJ) - Geothermal direct use']
        direct_csp_agri = df_heat_bio[year]['Agriculture (TJ) - Solar thermal direct use'] + df_heat_bio[year]['Fishing (TJ) - Solar thermal direct use']
        bioenergy_agri = direct_renew_agri - direct_geo_agri - direct_csp_agri

        bioenergy_agri_total = bioenergy_agri + renew_dhc_agri

        share_bioenergy = bioenergy_agri_total/tfec_agri

        solar_heat_agri = df["Solar thermal"]["Agriculture/forestry"] + df["Solar thermal"]["Fishing"]
        share_solar_heat = solar_heat_agri/tfec_agri
        
        geo_heat_agri = df["Geothermal"]["Agriculture/forestry"] + df["Geothermal"]["Fishing"]
        share_geo_heat = geo_heat_agri/tfec_agri
        
        
        agriculture_shares_values = [share_fossil,
                                  share_renew,
                                  share_renew_elec,
                                  share_bioenergy,
                                  share_solar_heat,
                                  share_geo_heat] 
        
        agriculture_shares_variables = ['Share (%) - Agriculture TFEC - Fossil fuels',
                                        'Share (%) - Agriculture TFEC - Renewable',
                                        'Share (%) - Agriculture TFEC - Electricity - Renewable',
                                        'Share (%) - Agriculture TFEC - Modern Bioenergy',
                                        'Share (%) - Agriculture TFEC - Solar Heat',
                                        'Share (%) - Agriculture TFEC - Geothermal']
        
        
        data = {"Variable": agriculture_shares_variables, year: agriculture_shares_values}
        df_agri_shares = pd.DataFrame(data)
        df_agri_shares.set_index("Variable", drop=True, inplace=True)
        
        return df_agri_shares


    def calculate_heat_agri (self, df, df_raw, df_adj_series, sector_disconnected_additional_data, year, df_heat_bio):
    
        
        tfec_agri = df["Total"]["Agriculture/forestry"] + df["Total"]["Fishing"]
        tfec_elec_agri = df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"]
        renew_share = df_adj_series[year]['TFEC (TJ) - Electricity - Renewable']/df_raw[year]['Electricity consumption']

        factor = (df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"])/(df["Electricity"]["Agriculture/forestry"] + df["Electricity"]["Fishing"]+df["Electricity"]["Industry"])
        renew_ele_agri_heat = (sector_disconnected_additional_data[year]['Renewable Electricity Industry'])*1000*factor # this value comes from
        # WEB[Electricity][Agriculture] + WEB[Electricity][Fishing] / WEB[Electricity][Industry] + WEB[Electricity][Agriculture] + WEB[Electricity][Fishing]
        tfec_elec_for_heat_agri = renew_ele_agri_heat/renew_share
        non_renew_ele_agri_heat = tfec_elec_for_heat_agri - renew_ele_agri_heat
        tfec_heat_agri = tfec_agri - tfec_elec_agri + tfec_elec_for_heat_agri


        # Renewables
        dhc_agri = df["Heat"]["Agriculture/forestry"]
        dhc_fishing = df["Heat"]["Fishing"]
        renew_dhc_agri = (dhc_agri + dhc_fishing)*df_raw[year]['Heat production, heat plants (TJ) - Renewable - Share(%)']


        direct_renew_agri = df_heat_bio[year]['Agriculture (TJ) - Total renewable direct use'] + df_heat_bio[year]['Fishing (TJ) - Total renewable direct use']
        direct_geo_agri = df_heat_bio[year]['Agriculture (TJ) - Geothermal direct use'] + df_heat_bio[year]['Fishing (TJ) - Geothermal direct use']
        direct_csp_agri = df_heat_bio[year]['Agriculture (TJ) - Solar thermal direct use'] + df_heat_bio[year]['Fishing (TJ) - Solar thermal direct use']
        bioenergy_agri = direct_renew_agri - direct_geo_agri - direct_csp_agri


        solar_heat_agri = df["Solar thermal"]["Agriculture/forestry"] + df["Solar thermal"]["Fishing"]
        geo_heat_agri = df["Geothermal"]["Agriculture/forestry"] + df["Geothermal"]["Fishing"]
        direct_renew_agri = bioenergy_agri + solar_heat_agri + geo_heat_agri
        modern_renew_agri = renew_dhc_agri + direct_renew_agri + renew_ele_agri_heat


        # Fossils
        non_renew_elec_heat = tfec_elec_for_heat_agri - renew_ele_agri_heat
        direct_fossil = tfec_heat_agri - modern_renew_agri
        
        # Renew
        renew_heat_agri = tfec_heat_agri - direct_fossil

        dhc_agri_total = dhc_agri + dhc_fishing
        non_renew_dhc_agri = dhc_agri_total - renew_dhc_agri
        
        bioenergy_agri_dhc = bioenergy_agri + (renew_dhc_agri*0.95)
        
        heat_agri_values = [tfec_heat_agri,
                            direct_fossil,
                            renew_heat_agri,
                            tfec_elec_for_heat_agri,
                            renew_ele_agri_heat,
                            non_renew_ele_agri_heat,
                            bioenergy_agri_dhc,
                            bioenergy_agri,
                            dhc_agri_total,
                            renew_dhc_agri,
                            non_renew_dhc_agri,
                            solar_heat_agri,
                            geo_heat_agri]
        
        heat_agri_variables = ['TFEC (TJ) - Agriculture - Heat',
                                   'TFEC (TJ) - Agriculture - Heat - Fossil fuels',
                                   'TFEC (TJ) - Agriculture - Heat - Renewable',
                                   'TFEC (TJ) - Agriculture - Heat - Elec',
                                   'TFEC (TJ) - Agriculture - Heat - Elec - Renewable',
                                   'TFEC (TJ) - Agriculture - Heat - Elec - Non-renewable',
                                   'TFEC (TJ) - Agriculture - Heat - Modern Bioenergy',
                                   'TFEC (TJ) - Agriculture - Heat - Modern Bioenergy (excl. District Heat)',
                                   'TFEC (TJ) - Agriculture - Heat - District Heat',
                                   'TFEC (TJ) - Agriculture - Heat - District Heat - Renewable',
                                   'TFEC (TJ) - Agriculture - Heat - District Heat - Non-renewable',
                                   'TFEC (TJ) - Agriculture - Heat - Solar heat',
                                   'TFEC (TJ) - Agriculture - Heat - Geothermal']

        data = {"Variable": heat_agri_variables, year: heat_agri_values}
        df_agri_heat = pd.DataFrame(data)
        df_agri_heat.set_index("Variable", drop=True, inplace=True)
        
        return df_agri_heat
        


    def calculate_heat_agri_shares(self, df_agri_heat, year):

        df_heat_agri_shares = df_agri_heat.copy()
        list_names = df_heat_agri_shares.index
        l = []
        for i, value in enumerate(list_names):
            new_value = value.replace("(TJ)", "")
            l.append("Share (%) - " + new_value)
        
        df_heat_agri_shares.index = l
        heat_output = df_heat_agri_shares[year][0]
        l = [df_heat_agri_shares.index[0]]
        df_heat_agri_shares.drop(index = l, inplace=True)
        df_heat_agri_shares[year] = df_heat_agri_shares[year]/heat_output
        
        return df_heat_agri_shares


    def create_excel(self, country_name, country_code, df_industry_consump_def, df_industry_shares_def, df_industry_heat_def, df_industry_heat_shares_def):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        # Create Directory
        if country_name == "World":    
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Agriculture_{yearNow}_{country_code}.xlsx", engine='xlsxwriter')
        else:
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Agriculture_{yearNow}_{country_code}.xlsx", engine='xlsxwriter')
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Agriculture"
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
        sheet_title = "AGRICULTURE"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Heat Consumption
        sub_title = "Agriculture Consumption"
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
        sub_title = "Heat in Agriculture"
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
        
        
        
        
        
        
        
        
        
        
        
        
    