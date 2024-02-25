# -*- coding: utf-8 -*-
"""
Created on Wed Feb 23 20:11:42 2022

@author: Nicolas Achury
"""

import pandas as pd
import os
from datetime import datetime
from pathlib import Path

class AdjustedSeries():
    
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
    
    def calculate(self, df_raw_series, df_adjustment_factors, year):
        
        
        # /////////////////////////////////////////////////////////
        # -----------------Adjustment factors ---------------
        # /////////////////////////////////////////////////////////        
        
        a_hydro = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Hydropower']
        a_geo = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Geothermal']
        a_solarpv = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Solar PV']
        a_csp = df_adjustment_factors[f"1 - Adjustment factor {year}"]['CSP']
        a_ocean = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Ocean'] 
        a_wind = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Wind']
        a_biopower = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Biopower']
        a_nuclear = df_adjustment_factors[f"1 - Adjustment factor {year}"]['Nuclear']
        
        
        # /////////////////////////////////////////////////////////
        # -----------------Calculate adjusted series ---------------
        # /////////////////////////////////////////////////////////

        # """ Consumption ratio to be added to account for the fact that some countries are large electricity exporters """
        # consumption_ratio = df_raw_series[year]['Electricity consumption'] / df_raw_series[year][
        #     'Total final consumption']

        tfec = df_raw_series[year]['Total final consumption'] - df_raw_series[year]['Non-energy use']
        tfec_nuclear = df_raw_series[year]['Electricity Output (GWh) - Nuclear']*3.6*a_nuclear
        tfec_trad_biomass = df_raw_series[year]['Traditional Biomass (TJ)']
        tfec_elec_renew_hydro = df_raw_series[year]['Electricity Output (GWh) - Hydropower']*3.6*a_hydro
        tfec_elec_renew_geo = df_raw_series[year]['Electricity Output (GWh) - Geothermal']*3.6*a_geo
        tfec_elec_renew_pv = df_raw_series[year]['Electricity Output (GWh) - Solar PV']*3.6*a_solarpv
        tfec_elec_renew_csp = df_raw_series[year]['Electricity Output (GWh) - CSP']*3.6*a_csp
        tfec_elec_renew_ocean = df_raw_series[year]['Electricity Output (GWh) - Ocean']*3.6*a_ocean
        tfec_elec_renew_wind = df_raw_series[year]['Electricity Output (GWh) - Wind']*3.6*a_wind
        tfec_elec_renew_biopower = df_raw_series[year]['Electricity Output (GWh) - Biopower']*3.6*a_biopower
        tfec_bioheat_indus = df_raw_series[year]['Modern renewable heat (TJ) - Bioenergy industry and agriculture']
        tfec_heat_solar = df_raw_series[year]['Modern renewable heat (TJ) - Solar heat']
        tfec_heat_geo = df_raw_series[year]['Modern renewable heat (TJ) - Geothermal heat']
        tfec_heat_other_renew = df_raw_series[year]['Heat consumption (from heat plants) - Renewable']
        tfec_biofuel_transp = df_raw_series[year]['Biofuels transport']

        

        
        tfec_elec_renew = (tfec_elec_renew_hydro + tfec_elec_renew_geo + tfec_elec_renew_pv + \
                          tfec_elec_renew_csp + tfec_elec_renew_ocean + tfec_elec_renew_wind + \
                          tfec_elec_renew_biopower)

               
        tfec_renewable = tfec_elec_renew + df_raw_series[year]['Total final consumption - Renewable'] + \
                         df_raw_series[year]['Heat consumption (from heat plants) - Renewable']
                         
        tfec_renew_share = tfec_renewable/tfec
        
        a = tfec_heat_solar + tfec_heat_geo + tfec_heat_other_renew + tfec_biofuel_transp
        tfec_bioheat_build = tfec_renewable-tfec_trad_biomass-tfec_elec_renew-tfec_bioheat_indus - a
        
        tfec_heat_renew = tfec_bioheat_indus + tfec_bioheat_build + tfec_heat_solar + tfec_heat_geo + tfec_heat_other_renew
        
        tfec_fossil = tfec - tfec_nuclear - tfec_renewable
        
        # List of calculated values
        adjusted_values = [tfec,
                           tfec_fossil,
                           tfec_nuclear,
                           tfec_renewable,
                           tfec_renew_share,
                           tfec_trad_biomass,
                           tfec_elec_renew,
                           tfec_elec_renew_hydro,
                           tfec_elec_renew_geo,
                           tfec_elec_renew_pv,
                           tfec_elec_renew_csp,
                           tfec_elec_renew_ocean,
                           tfec_elec_renew_wind,
                           tfec_elec_renew_biopower,
                           tfec_heat_renew,
                           tfec_bioheat_indus,
                           tfec_bioheat_build,
                           tfec_heat_solar,
                           tfec_heat_geo,
                           tfec_heat_other_renew,
                           tfec_biofuel_transp]


        return adjusted_values

    def build(self,df_raw_series, df_adjustment_factors, year):
        
        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////

        adjusted_variables = ['TFEC (TJ)',
                               'TFEC (TJ) - Fossil',
                               'TFEC (TJ) - Nuclear',
                               'TFEC (TJ) - Renewable',
                               'TFEC (TJ) - Renewable - Share(%)',
                               'TFEC (TJ) - Traditional biomass',
                               'TFEC (TJ) - Electricity - Renewable',
                               'TFEC (TJ) - Electricity - Hydropower',
                               'TFEC (TJ) - Electricity - Geothermal',
                               'TFEC (TJ) - Electricity - Solar PV',
                               'TFEC (TJ) - Electricity - CSP',
                               'TFEC (TJ) - Electricity - Ocean',
                               'TFEC (TJ) - Electricity - Wind',
                               'TFEC (TJ) - Electricity - Biopower',
                               'TFEC (TJ) - Heat - Renewable',
                               'TFEC (TJ) - Heat - Bioheat industry',
                               'TFEC (TJ) - Heat - Bioheat buildings',
                               'TFEC (TJ) - Heat - Solar',
                               'TFEC (TJ) - Heat - Geothermal',
                               'TFEC (TJ) - Heat - Other renewable heat',
                               'TFEC (TJ) - Biofuels transport']

        adjusted_values = self.calculate(df_raw_series, df_adjustment_factors, year)
        data = {"Variable": adjusted_variables, year: adjusted_values}
        df_series = pd.DataFrame(data)
        df_series.set_index("Variable", drop=True, inplace=True)
    
        return df_series
    
    
    def create_figures(self, df_adjusted_series_def):
        
        # Copy original data to avoid modifying info
        
        df_adjusted_series_def_t = df_adjusted_series_def.copy()
        df_figures = pd.DataFrame()
        df_figures_shares = pd.DataFrame()
        
        df_figures = df_figures.reindex(columns = df_adjusted_series_def_t.columns)   
        df_figures_shares = df_figures_shares.reindex(columns = df_adjusted_series_def_t.columns)   
        
        
        # Data in exajoules
        conversion_factor = 1e6
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ)']
        df_figures.loc["Total Final Energy Consumption"] = a/conversion_factor
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Renewable']
        b = df_adjusted_series_def_t.loc['TFEC (TJ) - Traditional biomass']
        c = df_adjusted_series_def_t.loc['TFEC (TJ) - Electricity - Hydropower']
        df_figures.loc["Modern Renewables, excluding hydropower"] = (a-b-c)/conversion_factor
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Electricity - Hydropower']
        df_figures.loc["Hydropower"] = (a)/conversion_factor
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Renewable']
        b = df_adjusted_series_def_t.loc['TFEC (TJ) - Traditional biomass']
        df_figures.loc["Modern Renewables, combined"] = (a - b)/conversion_factor
        
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Traditional biomass']
        df_figures.loc["Traditional biomass"] = (a)/conversion_factor
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Fossil']
        df_figures.loc["Fossil"] = (a)/conversion_factor 
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Nuclear']
        df_figures.loc["Nuclear"] = (a)/conversion_factor 
        
        a = df_adjusted_series_def_t.loc['TFEC (TJ) - Renewable']
        df_figures.loc["All Renewables"] = (a)/conversion_factor
        
        
        a = df_figures.loc["Modern Renewables, excluding hydropower"]
        b = df_figures.loc["Total Final Energy Consumption"] 
        df_figures_shares.loc["Modern Renewables, excl. hydropower - share(%)"] = a/b
                
        a = df_figures.loc["Hydropower"]
        b = df_figures.loc["Total Final Energy Consumption"]
        df_figures_shares.loc["Hydropower - share(%)"] = a/b

        a = df_figures.loc["Modern Renewables, combined"]
        b = df_figures.loc["Total Final Energy Consumption"]        
        df_figures_shares.loc["Modern Renewables, combined - share(%)"] = a/b
        
        a = df_figures.loc["Traditional biomass"]
        b = df_figures.loc["Total Final Energy Consumption"]        
        df_figures_shares.loc["Traditional Biomass - share(%)"] = a/b
        
        a = df_figures.loc["Fossil"] 
        b = df_figures.loc["Total Final Energy Consumption"]        
        df_figures_shares.loc["Fossil - share(%)"] = a/b
        
        a = df_figures.loc["Nuclear"] 
        b = df_figures.loc["Total Final Energy Consumption"]        
        df_figures_shares.loc["Nuclear - share(%)"] = a/b
        
        return df_figures, df_figures_shares



    def create_excel(self, country_name, country_code, df_figures, df_figures_shares):
        
        
        # Get year
        now = datetime.now()
        yearNow = now.year
        country_name = country_name.title()
        country_code = country_code.lower()
        
        # Build the excel writter. Needed for styling
        writer = pd.ExcelWriter(self.path + "\\Results\\World_Results\\" + f"GSR_Estimations_Projections_{yearNow}_{country_code}.xlsx", engine='xlsxwriter') 
        
        workbook = writer.book
        font = 'Trebuchet MS'
        sheet_name = "Estimations_Projections"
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
        sheet_title = "ESTIMATIONS & PROJECTIONS"
        worksheet.write(row_offset,column_offset, sheet_title, workbook.add_format(title_format))
        
        # Writting subtitle Heat Consumption
        sub_title = "Figures"
        row_heat_consump = row_offset + 3 # 3 spaces from the title
        worksheet.write(row_heat_consump, column_offset, sub_title, workbook.add_format(sub_title_format))
        
        # Writting sub sub title Consumption
        space_sub_section = 2
        sub_sub_title = "Energy (Exajoules)"
        row_consump = row_heat_consump + space_sub_section
        worksheet.write(row_consump, column_offset, sub_sub_title, workbook.add_format(sub_sub_title_format))
        
        
        # Writting df Heat Consumption
        space_sub_title_df = 1
        df_figures.to_excel(writer, sheet_name, startrow= row_consump + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_consump + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_build_consump = df_figures.shape[0]
        column_df_build_consump = df_figures.shape[1]
        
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
        df_figures_shares.to_excel(writer, sheet_name, startrow= row_shares + space_sub_title_df,startcol=column_offset, index=True, header=True)
        worksheet.write(row_shares + space_sub_title_df,column_offset, "", workbook.add_format(empty_format))
        row_df_build_shares = df_figures_shares.shape[0]
        column_df_build_shares = df_figures_shares.shape[1]
        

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
        

        
        # Columns width
        num_columns_excel = column_df_build_consump # all df's have the same number of columns
        worksheet.set_column(column_offset,column_offset,65) # width of the first column
        worksheet.set_column(column_offset + 1,num_columns_excel,12) # width of the remaining columns
        
        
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
        
        
        
    
    
    

        
    