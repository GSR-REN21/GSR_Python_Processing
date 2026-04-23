# -*- coding: utf-8 -*-
"""
Created on Tue Mar 22 18:41:24 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from pathlib import Path
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Test Nicolas Achury
class Economy:
    
    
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
        
    
    def calculate_economic_param(self,economic_param, year):
        
        GDP = economic_param["GDP"]
        popu = economic_param["Population"]
        econo_para_values = [GDP, popu]
        econo_para_variables = ["GDP (USD)", "Population"]
        data = {"Variable": econo_para_variables, year: econo_para_values}
        df_econo_para = pd.DataFrame(data)
        df_econo_para.set_index("Variable", drop=True, inplace=True)
        
        return df_econo_para
    
    def calculate_tfec(self, country_name, df, adj_series, year):
            
        adj_series = adj_series[year]
        tfec = adj_series['TFEC (TJ)']
        tfec_fossil = adj_series['TFEC (TJ) - Fossil'] 
        tfec_nuclear = adj_series['TFEC (TJ) - Nuclear']
        tfec_trad_biomass = adj_series['TFEC (TJ) - Traditional biomass']
        tfec_elec_renew = adj_series['TFEC (TJ) - Electricity - Renewable']
        tfec_heat_renew = adj_series['TFEC (TJ) - Heat - Renewable']
        tfec_trans_renew = adj_series['TFEC (TJ) - Biofuels transport']
        tfec_modern_renew = tfec_elec_renew + tfec_heat_renew + tfec_trans_renew

        total_imports = df["Total"]["Imports"]
        total_exports = df["Total"]["Exports"]

        # fossil_imports = df["Memo: Fossils"]["Imports"]
        # tes = df["Total"]["Total energy supply"]
        # ratio_fossil_impo_tes = fossil_imports/tes  
        
        
        tfec_values = [tfec, tfec_fossil, tfec_nuclear, tfec_trad_biomass, tfec_modern_renew, total_imports, total_exports]
        tfec_variables = ["TFEC (TJ)", "TFEC (TJ) - Fossil", "TFEC (TJ) - Nuclear", "TFEC (TJ) - Traditional Biomass", "TFEC (TJ) - Modern Renewables", "Total Imports (TJ)", "Total Exports (TJ)"]
        
        
        
        data = {"Variable": tfec_variables, year: tfec_values}
        df_tfec = pd.DataFrame(data)
        df_tfec.set_index("Variable", drop=True, inplace=True)
        
        
        return df_tfec
        
    
    def calculate_tfec_modern_renew(self, adj_series, year):
        
        adj_series = adj_series[year]
        tfec_elec_renew = adj_series['TFEC (TJ) - Electricity - Renewable']
        tfec_heat_renew = adj_series['TFEC (TJ) - Heat - Renewable']
        tfec_trans_renew = adj_series['TFEC (TJ) - Biofuels transport']
        tfec_modern_renew_values = [tfec_elec_renew, tfec_heat_renew, tfec_trans_renew]
        tfec_modern_renew_variables = ["TFEC (TJ) - Elec - Renewable", "TFEC (TJ) - Direct Renewable Heat", "TFEC (TJ) - Transport- Biofuels"]
        data = {"Variable": tfec_modern_renew_variables, year: tfec_modern_renew_values}
        df_tfec_modern_renew = pd.DataFrame(data)
        df_tfec_modern_renew.set_index("Variable", drop=True, inplace=True)
        
        return df_tfec_modern_renew
    
    def calculate_shares(self, adj_series, df, year):
        

        adj_series = adj_series[year]
        tfec = adj_series['TFEC (TJ)']
        share_tfec_fossil = adj_series['TFEC (TJ) - Fossil']/tfec
        share_tfec_nuclear = adj_series['TFEC (TJ) - Nuclear']/tfec
        share_tfec_trad_biomass = adj_series['TFEC (TJ) - Traditional biomass']/tfec
        tfec_elec_renew = adj_series['TFEC (TJ) - Electricity - Renewable']
        tfec_heat_renew = adj_series['TFEC (TJ) - Heat - Renewable']
        tfec_trans_renew = adj_series['TFEC (TJ) - Biofuels transport']
        share_tfec_modern_renew = (tfec_elec_renew + tfec_heat_renew + tfec_trans_renew)/tfec
        share_fossil_imports = df["Memo: Fossils"]["Imports"]/tfec
        fossil_imports = df["Memo: Fossils"]["Imports"]
        tes = df["Total"]["Total energy supply"]
        ratio_fossil_impo_tes = fossil_imports/tes
        share_tfec_values = [share_tfec_fossil, share_tfec_nuclear, share_tfec_trad_biomass, share_tfec_modern_renew, share_fossil_imports, ratio_fossil_impo_tes]
        tfec_variables = ["Share (%) - TFEC - Fossil", "Share (%) - TFEC - Nuclear", "Share (%) - TFEC - Traditional Biomass", "Share (%) - TFEC - Modern Renewables", "Share (%) - TFEC - Fossil Imports", "Ratio Fossil Imports/Total Energy Supply"]
        data = {"Variable": tfec_variables, year: share_tfec_values}
        df_shares = pd.DataFrame(data)
        df_shares.set_index("Variable", drop=True, inplace=True)
        
        return df_shares
    

    def calculate_shares_modern_renew(self, adj_series, year):
        
        adj_series = adj_series[year]
        tfec_elec_renew = adj_series['TFEC (TJ) - Electricity - Renewable']
        tfec_heat_renew = adj_series['TFEC (TJ) - Heat - Renewable']
        tfec_trans_renew = adj_series['TFEC (TJ) - Biofuels transport']
        tfec_modern_renew = tfec_elec_renew + tfec_heat_renew + tfec_trans_renew
        
        share_tfec_elec_renew = tfec_elec_renew/tfec_modern_renew
        share_tfec_heat_renew = tfec_heat_renew/tfec_modern_renew
        share_tfec_trans_renew = tfec_trans_renew/tfec_modern_renew
        
        share_tfec_modern_renew_values = [share_tfec_elec_renew, share_tfec_heat_renew, share_tfec_trans_renew]
        tfec_modern_renew_variables = ["Share (%) - TFEC - Elec - Renewable", "Share (%) - TFEC - Direct Renewable Heat", "Share (%) - TFEC - Transport- Biofuels"]
        
        data = {"Variable": tfec_modern_renew_variables, year: share_tfec_modern_renew_values}
        df_share_tfec_modern_renew = pd.DataFrame(data)
        df_share_tfec_modern_renew.set_index("Variable", drop=True, inplace=True)
        
        return df_share_tfec_modern_renew
    
    
    
    def calculate_sectoral_disconnect(self,df_sector_disconnected, df_adj_series, df_sector_disconnected_additional_data, year):
        
        # Sectoral disconnect is brought is the right shape, just slicing required.
        df_electricity_s_d = df_sector_disconnected.iloc[0:2,:]
        df_transport_s_d = df_sector_disconnected.iloc[2:7,:]
        df_heat_s_d = df_sector_disconnected.iloc[7:12,:]
        
        tfec_heat = df_sector_disconnected_additional_data[year]["Total Heat Consumption"]
        heat_solar =  df_adj_series.loc[df_adj_series.index == "TFEC (TJ) - Heat - Solar"]/tfec_heat
        heat_geo = df_adj_series.loc[df_adj_series.index == "TFEC (TJ) - Heat - Geothermal"]/tfec_heat
        
        df_heat_s_d = pd.concat([df_heat_s_d, heat_solar, heat_geo])
        
        labels = list(df_heat_s_d.index)
        labels[2] = "Share (%) - TFEC - Heat - Renewable - Direct"
        labels[5] = "Share (%) - TFEC (TJ) - Heat - Solar"
        labels[6] = "Share (%) - TFEC (TJ) - Heat - Geothermal"
        df_heat_s_d.index = labels
        
        return df_electricity_s_d, df_transport_s_d, df_heat_s_d
        
    
    def create_excel(self, country_name, country_code, df_econo_para_def, df_tfec_def, df_tfec_modern_renew_def, df_shares_def, df_share_tfec_modern_renew, df_electricity_s_d_def, df_transport_s_d_def, df_heat_s_d_def, df_tfec_end_use_def, df_share_end_use_def, df_share_renew_end_use_def):
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        # Create Directory
        if country_name == "World":
            
            if not os.path.exists(self.path + "\\Results\\World_Results"):
                os.makedirs(self.path + "\\Results\\World_Results")
                
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Economy_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
            
        else:
    
            if not os.path.exists(self.path + "\\Results\\Country_Results\\" + f"{country_name}"):
                os.makedirs(self.path + "\\Results\\Country_Results\\" + f"{country_name}")
         
            # Build the excel writter. Needed for styling
            writer = pd.ExcelWriter(self.path + "\\Results\\Country_Results\\" + f"{country_name}"+ "\\" + f"GSR_Economy_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Economy"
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
        
        
        economic_format = self.cell_format(font, 11, self.white, self.blue_d, False, True, 'left', False, "general")
        tfec_format = self.cell_format(font, 11, self.white, self.red, False, True, 'left', False, "general")
        trad_bio_format = self.cell_format(font, 11, self.white, self.purple, False, True, 'left', False, "general")
        modern_renew_format = self.cell_format(font, 11, self.white, self.blue_l, False, True, 'left', False, "general")
        sectoral_elec_format = self.cell_format(font, 11, self.white, self.yellow, False, True, 'left', False, "general")
        sectoral_trans_format = self.cell_format(font, 11, self.white, self.grey, False, True, 'left', False, "general")
        sectoral_heat_format = self.cell_format(font, 11, self.white, self.orange, False, True, 'left', False, "general")
        

        # Writting country name
        sheet_country_name = country_name.upper()
        worksheet.write(row_offset,column_offset, sheet_country_name, workbook.add_format(title_format))
        
        # Writting Title
        sheet_title = "ECONOMY-WIDE"
        worksheet.write(row_offset+2,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Economic Indicator
        sub_title_1 = "Economic Indicators"
        row_economic_indi = row_offset + 5 # 5 spaces from the title
        worksheet.write(row_economic_indi, column_offset, sub_title_1, workbook.add_format(sub_title_format))
        
        # Writting df Economic Indicator
        space_title_df = 2
        df_econo_para_def.to_excel(writer, sheet_name, startrow= row_economic_indi+space_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_economic_indi+space_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_economic = df_econo_para_def.shape[0]
        column_df_economic = df_econo_para_def.shape[1]

        worksheet.conditional_format(row_economic_indi + 1 + space_title_df,
                                     row_offset + 1,
                                     row_economic_indi+space_title_df + row_df_economic,
                                     row_offset + 1 + column_df_economic,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})
        
        worksheet.conditional_format(row_economic_indi + 1 + space_title_df,
                                      row_offset,
                                      row_economic_indi+space_title_df + row_df_economic,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(economic_format)})
        
        
        # Writting subtitle Energy Sector
        space_section = 2
        sub_title_2 = "Energy Sector"
        row_energy = row_economic_indi + space_title_df + (row_df_economic + 1) + space_section #+1 df header
        worksheet.write(row_energy, column_offset, sub_title_2, workbook.add_format(sub_title_format))
        
        # Writting sub sub title TFEC
        space_sub_section = 2
        sub_sub_title_1 = "Total Final Energy Consumption (TJ)"
        row_tfec = row_energy + space_sub_section
        worksheet.write(row_tfec, column_offset, sub_sub_title_1, workbook.add_format(sub_sub_title_format))
        
        # Writting df TFEC
        space_sub_title_df = 1
        df_tfec_def.to_excel(writer, sheet_name, startrow= row_tfec + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_tfec + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_tfec = df_tfec_def.shape[0]
        column_df_tfec = df_tfec_def.shape[1]
        

        worksheet.conditional_format(row_tfec + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_tfec + space_sub_title_df + row_df_tfec - 1,
                                     row_offset + 1 + column_df_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_tfec + space_sub_title_df + row_df_tfec,
                                     row_offset + 1,
                                     row_tfec + space_sub_title_df + row_df_tfec,
                                     row_offset + 1 + column_df_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})   
        
        worksheet.conditional_format(row_tfec + 1 + space_sub_title_df,
                                     row_offset,
                                     row_tfec + space_sub_title_df + row_df_tfec,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(tfec_format)})   
        
        
        # Writting sub sub title Modern Renewables
        space_sub_section = 2
        sub_sub_title_3 = "Modern Renewables (TJ)"
        row_modern_renew = row_tfec + (row_df_tfec + 1) + space_sub_section #+1 df header
        worksheet.write(row_modern_renew, column_offset, sub_sub_title_3, workbook.add_format(sub_sub_title_format))
        
        # Writting df Modern Renewables
        space_sub_title_df = 1
        df_tfec_modern_renew_def.to_excel(writer, sheet_name, startrow= row_modern_renew + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_modern_renew + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_modern_renew = df_tfec_modern_renew_def.shape[0]
        column_df_modern_renew = df_tfec_modern_renew_def.shape[1]
        
        worksheet.conditional_format(row_modern_renew + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_modern_renew + space_sub_title_df + row_df_modern_renew,
                                     row_offset + 1 + column_df_modern_renew,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})      
        
        
        worksheet.conditional_format(row_modern_renew + 1 + space_sub_title_df,
                                     row_offset,
                                     row_modern_renew + space_sub_title_df + row_df_modern_renew,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(modern_renew_format)})    
        
        
        # Writting sub title Shares
        space_section = 2
        sub_title_3 = "Energy Sector - Shares"
        row_shares = row_modern_renew + space_sub_title_df + (row_df_modern_renew + 1) + space_section #+1 df header
        worksheet.write(row_shares, column_offset, sub_title_3, workbook.add_format(sub_title_format))

        # Writting sub sub title TFEC Shares
        space_sub_section = 2
        sub_sub_title_4 = "Shares of Total Final Energy Consumption (%)"
        row_tfec_shares = row_shares + space_sub_section
        worksheet.write(row_tfec_shares, column_offset, sub_sub_title_4, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Shares
        space_sub_title_df = 1
        df_shares_def.to_excel(writer, sheet_name, startrow= row_tfec_shares+space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_tfec_shares+space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_shares = df_shares_def.shape[0]
        column_df_shares = df_shares_def.shape[1]
        
        worksheet.conditional_format(row_tfec_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_tfec_shares + space_sub_title_df + row_df_shares,
                                     row_offset + 1 + column_df_shares,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})     
        
        worksheet.conditional_format(row_tfec_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_tfec_shares + space_sub_title_df + row_df_shares,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(tfec_format)})
        
        
        # Writting sub sub title Shares Trad biomass
        space_sub_section = 2
        sub_sub_title_5 = "Share of Modern Renewables (%)"
        row_shares_modern_renew = row_tfec_shares + (row_df_shares + 1) + space_sub_section #+1 df header
        worksheet.write(row_shares_modern_renew, column_offset, sub_sub_title_5, workbook.add_format(sub_sub_title_format))
        
        # Writting df Traditional Biomass
        space_sub_title_df = 1
        df_share_tfec_modern_renew.to_excel(writer, sheet_name, startrow= row_shares_modern_renew+space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares_modern_renew+space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_shares_modern_renew = df_share_tfec_modern_renew.shape[0]
        column_df_shares_modern_renew = df_share_tfec_modern_renew.shape[1]
        
        worksheet.conditional_format(row_shares_modern_renew + 1 + space_sub_title_df,
                                      row_offset + 1,
                                      row_shares_modern_renew + space_sub_title_df + row_df_shares_modern_renew,
                                      row_offset + 1 + column_df_shares_modern_renew,
                                      {'type': 'no_blanks','format': workbook.add_format(percentage_format)})     
        
        worksheet.conditional_format(row_shares_modern_renew + 1 + space_sub_title_df,
                                      row_offset,
                                      row_shares_modern_renew + space_sub_title_df + row_df_shares_modern_renew,
                                      row_offset,
                                      {'type': 'no_blanks','format': workbook.add_format(trad_bio_format)}) 
        
        # Writting sub title Sectoral Disconnect
        space_section = 2
        sub_title_4 = "Sectoral Disconnect"
        row_sectoral = row_shares_modern_renew + space_sub_title_df + (row_df_shares_modern_renew + 1) + space_section #+1 df header
        worksheet.write(row_sectoral, column_offset, sub_title_4, workbook.add_format(sub_title_format))

        # Writting sub sub title Sectoral Disconnect - Electricity
        space_sub_section = 2
        sub_sub_title_4 = "Electricity (%)"
        row_sectoral_elec = row_sectoral + space_sub_section
        worksheet.write(row_sectoral_elec, column_offset, sub_sub_title_4, workbook.add_format(sub_sub_title_format))
        
        # Writting df Sectoral - Electricity
        space_sub_title_df = 1
        df_electricity_s_d_def.to_excel(writer, sheet_name, startrow= row_sectoral_elec+space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_sectoral_elec+space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_elec_sectoral = df_electricity_s_d_def.shape[0]
        column_df_elec_sectoral = df_electricity_s_d_def.shape[1]
        
        worksheet.conditional_format(row_sectoral_elec + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_sectoral_elec + space_sub_title_df + row_df_elec_sectoral,
                                     row_offset + 1 + column_df_elec_sectoral,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})  

        worksheet.conditional_format(row_sectoral_elec + 1 + space_sub_title_df,
                                     row_offset,
                                     row_sectoral_elec + space_sub_title_df + row_df_elec_sectoral,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(sectoral_elec_format)}) 
          
        
        
        # Writting sub sub title Sectoral Disconnect - Transport
        space_sub_section = 2
        sub_sub_title_5 = "Transport (%)"
        row_sectoral_transp = row_sectoral_elec + (row_df_elec_sectoral + 1) + space_sub_section #+1 df header
        worksheet.write(row_sectoral_transp, column_offset, sub_sub_title_5, workbook.add_format(sub_sub_title_format))

        # Writting df Sectoral - Transport
        space_sub_title_df = 1
        df_transport_s_d_def.to_excel(writer, sheet_name, startrow= row_sectoral_transp+space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_sectoral_transp+space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_trans_sectoral = df_transport_s_d_def.shape[0]
        column_df_trans_sectoral = df_transport_s_d_def.shape[1]
        
        worksheet.conditional_format(row_sectoral_transp + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_sectoral_transp + space_sub_title_df + row_df_trans_sectoral,
                                     row_offset + 1 + column_df_trans_sectoral,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})   
        
    
        worksheet.conditional_format(row_sectoral_transp + 1 + space_sub_title_df,
                                     row_offset,
                                     row_sectoral_transp + space_sub_title_df + row_df_trans_sectoral,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(sectoral_trans_format)})     
    
    
        # Writting sub sub title Sectoral Disconnect - Heat
        space_sub_section = 2
        sub_sub_title_5 = "Heat (%)"
        row_sectoral_heat = row_sectoral_transp + (row_df_trans_sectoral + 1) + space_sub_section #+1 df header
        worksheet.write(row_sectoral_heat, column_offset, sub_sub_title_5, workbook.add_format(sub_sub_title_format))

        # Writting df Sectoral - Heat
        space_sub_title_df = 1
        df_heat_s_d_def.to_excel(writer, sheet_name, startrow= row_sectoral_heat+space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_sectoral_heat+space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_heat_sectoral = df_heat_s_d_def.shape[0]
        column_df_heat_sectoral = df_heat_s_d_def.shape[1]
        
        worksheet.conditional_format(row_sectoral_heat + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_sectoral_heat + space_sub_title_df + row_df_heat_sectoral,
                                     row_offset + 1 + column_df_heat_sectoral,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})     

        worksheet.conditional_format(row_sectoral_heat + 1 + space_sub_title_df,
                                     row_offset,
                                     row_sectoral_heat + space_sub_title_df + row_df_heat_sectoral,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(sectoral_heat_format)}) 
 
    
    
        # Writting sub title Sectoral Disconnect
        space_section = 2
        sub_title_4 = "End-Use Sectors"
        row_end_use = row_sectoral_heat + space_sub_title_df + (row_df_heat_sectoral + 1) + space_section #+1 df header
        worksheet.write(row_end_use, column_offset, sub_title_4, workbook.add_format(sub_title_format))

        # Writting sub sub title Sectoral Disconnect - Electricity
        space_sub_section = 2
        sub_sub_title_4 = "Total Final Energy Consumption (TJ)"
        row_end_use_tfec = row_end_use + space_sub_section
        worksheet.write(row_end_use_tfec, column_offset, sub_sub_title_4, workbook.add_format(sub_sub_title_format))
        
        # Writting df End Use TFEC
        space_sub_title_df = 1
        df_tfec_end_use_def.to_excel(writer, sheet_name, startrow= row_end_use_tfec + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_end_use_tfec + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_end_use_tfec = df_tfec_end_use_def.shape[0]
        column_df_end_use_tfec = df_tfec_end_use_def.shape[1]
    
        worksheet.conditional_format(row_end_use_tfec + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_end_use_tfec + space_sub_title_df + row_df_end_use_tfec,
                                     row_offset + 1 + column_df_end_use_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(number_format)})      
        
        
        worksheet.conditional_format(row_end_use_tfec + 1 + space_sub_title_df,
                                     row_offset,
                                     row_end_use_tfec + space_sub_title_df + row_df_end_use_tfec,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(modern_renew_format)}) 
    
    
        # Writting df End Use TFEC Shares
        space_sub_section = 2
        sub_sub_title_5 = "Shares of Total Final Energy Consumption (%)"
        row_end_use_tfec_shares = row_end_use_tfec + (row_df_end_use_tfec + 1) + space_sub_section #+1 df header
        worksheet.write(row_end_use_tfec_shares, column_offset, sub_sub_title_5, workbook.add_format(sub_sub_title_format))

    
        # Writting df End Use TFEC Shares
        space_sub_title_df = 1
        df_share_end_use_def.to_excel(writer, sheet_name, startrow= row_end_use_tfec_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_end_use_tfec_shares + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_end_use_shares_tfec = df_share_end_use_def.shape[0]
        column_df_end_use_shares_tfec = df_share_end_use_def.shape[1]
        
        worksheet.conditional_format(row_end_use_tfec_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_end_use_tfec_shares + space_sub_title_df + row_df_end_use_shares_tfec,
                                     row_offset + 1 + column_df_end_use_shares_tfec,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})      
        
        worksheet.conditional_format(row_end_use_tfec_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_end_use_tfec_shares + space_sub_title_df + row_df_end_use_shares_tfec,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(modern_renew_format)}) 
    
    
        # Writting df End Use Renewable Energy
        space_sub_section = 2
        sub_sub_title_5 = "Shares of Renewable Energy (%)"
        row_end_use_renew_shares = row_end_use_tfec_shares + (row_df_end_use_shares_tfec + 1) + space_sub_section #+1 df header
        worksheet.write(row_end_use_renew_shares, column_offset, sub_sub_title_5, workbook.add_format(sub_sub_title_format))

        # Writting df End Use Renewable Shares
        space_sub_title_df = 1
        df_share_renew_end_use_def.to_excel(writer, sheet_name, startrow= row_end_use_renew_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_end_use_renew_shares + space_sub_title_df, column_offset, "", workbook.add_format(empty_format))
        row_df_end_use_shares_renew = df_share_renew_end_use_def.shape[0]
        column_df_end_use_shares_renew = df_share_renew_end_use_def.shape[1]
    
        worksheet.conditional_format(row_end_use_renew_shares + 1 + space_sub_title_df,
                                     row_offset + 1,
                                     row_end_use_renew_shares + space_sub_title_df + row_df_end_use_shares_renew,
                                     row_offset + 1 + column_df_end_use_shares_renew,
                                     {'type': 'no_blanks','format': workbook.add_format(percentage_format)})      
        
        worksheet.conditional_format(row_end_use_renew_shares + 1 + space_sub_title_df,
                                     row_offset,
                                     row_end_use_renew_shares + space_sub_title_df + row_df_end_use_shares_renew,
                                     row_offset,
                                     {'type': 'no_blanks','format': workbook.add_format(modern_renew_format)}) 
    
    
        # Columns width
        num_columns_excel = column_df_heat_sectoral # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,48) # width of the first column
        worksheet.set_column(column_offset + 1,num_columns_excel,17) # width of the remaining columns
        
        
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
        
        
    
        
        


