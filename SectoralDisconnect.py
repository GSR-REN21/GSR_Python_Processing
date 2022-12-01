# -*- coding: utf-8 -*-
"""
Created on Sat Mar  5 15:09:12 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Required Libraries------
# ////////////////////////////////

import pandas as pd
import os
import sys

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class SectoralDisconnect:
    
    def calculate(self, df_renew_elec_heat_build_industry, country_name, country_code, adj_series, raw_series, raw_data, year):
        
        
        self.directory = os.path.dirname(os.path.realpath(__file__))
        self.adj_series = adj_series[year]
        self.raw_series = raw_series[year]
        self.raw_data = raw_data
        self.share_bio_heat_plants = 95
        #print(f"Assumption: The share of heat plants that are bio is {self.share_bio_heat_plants}%")
        # print(f"If this share needs adjustment please go to the BioenergyTFEC.py and SectoralDisconnect.py and modify the value of the variable share_bio_heat_plants")

        country_name = country_name.title()
        if country_name == "World":
            file = self.directory + "\\IEA_2021_WEB_csv\\Additional_Data\\" + f"{country_name}" + f"\\Add_Renew_Elec_Heat_{country_code}.csv"
            if os.path.exists(file):
                df_renew_elec_heat_build_industry = pd.read_csv(file,index_col=0,skipinitialspace=True)
                #print("Additional World Data for Renewable Electricity for Heat Successfully Loaded")
            else:
                print(f"World data for Renewable Electricity for Heat not found for {country_name}")
                sys.exit()

            
        renew_elec_heat = df_renew_elec_heat_build_industry[str(year)].sum()*1000
        
        #print(f"Additional Renewable Electricity for Heat successfully loaded for year {year}")
        renew_elec_heat_indu = df_renew_elec_heat_build_industry[str(year)]["Renewable electricity for heat - Industry"]
        renew_elec_heat_build = df_renew_elec_heat_build_industry[str(year)]["Renewable electricity for heat - Buildings"]

        tfec = self.adj_series['TFEC (TJ)']
        tfec_biofuel_transp = self.adj_series['TFEC (TJ) - Biofuels transport']
        tfec_trad_biomass = self.adj_series['TFEC (TJ) - Traditional biomass']
        tfec_elec_trans = self.raw_data["Electricity"]["Transport"]
        tfec_trans = self.raw_data["Total"]["Transport"]
        renew_elec_adj_share = self.adj_series['TFEC (TJ) - Electricity - Renewable']/self.raw_series["Electricity consumption"]
        
        
        
        total_elec_heat = renew_elec_heat/renew_elec_adj_share
        
        
        
        tfec_elec_no_elecheat_no_electrans = self.raw_data["Electricity"]["Total final consumption"] - tfec_elec_trans - total_elec_heat
        total_heat_consup = tfec - tfec_elec_no_elecheat_no_electrans - tfec_trans
        
        # Bioenergy
        bio_energy_heat = (self.adj_series["TFEC (TJ) - Heat - Bioheat industry"] + self.adj_series["TFEC (TJ) - Heat - Bioheat buildings"]) + ((self.share_bio_heat_plants/100)*self.adj_series["TFEC (TJ) - Heat - Other renewable heat"])   
    
        # Electricity share of TFEC (Excl. electricity for transport, heat)
        tfec_elec_share = tfec_elec_no_elecheat_no_electrans/tfec
        
        # Transport share of TFEC
        tfec_trans_share = tfec_trans/tfec
        biofuels_renew_tfec_trans_share = tfec_biofuel_transp/tfec_trans
        renew_elec_tfec_trans_share = (tfec_elec_trans/tfec_trans)*renew_elec_adj_share
        renew_ene_tfec_trans_share = biofuels_renew_tfec_trans_share + renew_elec_tfec_trans_share
        
        # Heat share of TFEC
        tfec_heat_share = 1-tfec_elec_share-tfec_trans_share
        rene_elec_heat_share = renew_elec_heat/total_heat_consup
        modern_rene_no_elec = self.adj_series['TFEC (TJ) - Heat - Renewable']/total_heat_consup
        renew_ene_tfec_heat_share = rene_elec_heat_share + modern_rene_no_elec
        
        non_renew_elec_tfec_trans_share = (1-renew_elec_adj_share)*tfec_elec_trans/tfec_trans
        non_renew_elec_tfec_heat_share = (renew_elec_heat/renew_elec_adj_share - renew_elec_heat)/total_heat_consup
        
        
        sector_disconnected_values = [tfec_elec_share,
                                     renew_elec_adj_share,
                                     tfec_trans_share,
                                     renew_ene_tfec_trans_share,
                                     biofuels_renew_tfec_trans_share,
                                     renew_elec_tfec_trans_share,
                                     non_renew_elec_tfec_trans_share,
                                     tfec_heat_share,
                                     renew_ene_tfec_heat_share,
                                     modern_rene_no_elec,
                                     rene_elec_heat_share,
                                     non_renew_elec_tfec_heat_share]
                                     
        
        
        sector_disconnected_additional_data = [tfec,
                                               total_heat_consup,
                                               tfec_trad_biomass,
                                               renew_elec_heat,
                                               total_elec_heat,
                                               bio_energy_heat,
                                               tfec_trans,
                                               tfec_elec_trans,
                                               tfec_biofuel_transp,
                                               renew_elec_heat_indu,
                                               renew_elec_heat_build]
                                               
        
        return sector_disconnected_values, sector_disconnected_additional_data
    
            































        

        

    
        # file = self.directory + "\\IEA_2021_WEB_csv\\Additional_Data\\" + f"{country_name}" + f"\\Add_Renew_Elec_Heat_{country_code}.csv"
        

        # if os.path.exists(file):
                    
            
        #     try:
                
                
        #         df_Renew_Elec_Heat = pd.read_csv(file,
        #                                          index_col=0,
        #                                          skipinitialspace=True)
                
                
        #         renew_elec_heat = df_Renew_Elec_Heat[str(year)].sum()*1000
        #         print(f"Additional Renewable Electricity for Heat succesfully loaded for year {year}")
                
        #         renew_elec_heat_indu = df_Renew_Elec_Heat[str(year)]["Renewable electricity for heat - Industry"]
        #         renew_elec_heat_build = df_Renew_Elec_Heat[str(year)]["Renewable electricity for heat - Buildings"]
        
        #         tfec = self.adj_series['TFEC (TJ)']
        #         tfec_biofuel_transp = self.adj_series['TFEC (TJ) - Biofuels transport']
        #         tfec_trad_biomass = self.adj_series['TFEC (TJ) - Traditional biomass']
        #         tfec_elec_trans = self.raw_data["Electricity"]["Transport"]
        #         tfec_trans = self.raw_data["Total"]["Transport"]
        #         renew_elec_adj_share = self.adj_series['TFEC (TJ) - Electricity - Renewable']/self.raw_series["Electricity consumption"]
        #         total_elec_heat = renew_elec_heat/renew_elec_adj_share
        #         tfec_elec_no_elecheat_no_electrans = self.raw_data["Electricity"]["Total final consumption"] - tfec_elec_trans - total_elec_heat
        #         total_heat_consup = tfec - tfec_elec_no_elecheat_no_electrans - tfec_trans
                
        #         # Bioenergy
        #         bio_energy_heat = (self.adj_series["TFEC (TJ) - Heat - Bioheat industry"] + self.adj_series["TFEC (TJ) - Heat - Bioheat buildings"]) + ((self.share_bio_heat_plants/100)*self.adj_series["TFEC (TJ) - Heat - Other renewable heat"])   
                
        
                
        
        #         # Electricity share of TFEC (Excl. electricity for transport, heat)
        #         tfec_elec_share = tfec_elec_no_elecheat_no_electrans/tfec
                
        #         # Transport share of TFEC
        #         tfec_trans_share = tfec_trans/tfec
        #         biofuels_renew_tfec_trans_share = tfec_biofuel_transp/tfec_trans
        #         renew_elec_tfec_trans_share = (tfec_elec_trans/tfec_trans)*renew_elec_adj_share
        #         renew_ene_tfec_trans_share = biofuels_renew_tfec_trans_share + renew_elec_tfec_trans_share
                
        #         # Heat share of TFEC
        #         tfec_heat_share = 1-tfec_elec_share-tfec_trans_share
        #         rene_elec_heat_share = renew_elec_heat/total_heat_consup
        #         modern_rene_no_elec = self.adj_series['TFEC (TJ) - Heat - Renewable']/total_heat_consup
        #         renew_ene_tfec_heat_share = rene_elec_heat_share + modern_rene_no_elec
                
        #         non_renew_elec_tfec_trans_share = (1-renew_elec_adj_share)*tfec_elec_trans/tfec_trans
        #         non_renew_elec_tfec_heat_share = (renew_elec_heat/renew_elec_adj_share - renew_elec_heat)/total_heat_consup
                
                
        #         sector_disconnected_values = [tfec_elec_share,
        #                                      renew_elec_adj_share,
        #                                      tfec_trans_share,
        #                                      renew_ene_tfec_trans_share,
        #                                      biofuels_renew_tfec_trans_share,
        #                                      renew_elec_tfec_trans_share,
        #                                      non_renew_elec_tfec_trans_share,
        #                                      tfec_heat_share,
        #                                      renew_ene_tfec_heat_share,
        #                                      modern_rene_no_elec,
        #                                      rene_elec_heat_share,
        #                                      non_renew_elec_tfec_heat_share]
                                             
                
                
        #         sector_disconnected_additional_data = [tfec,
        #                                                total_heat_consup,
        #                                                tfec_trad_biomass,
        #                                                renew_elec_heat,
        #                                                total_elec_heat,
        #                                                bio_energy_heat,
        #                                                tfec_trans,
        #                                                tfec_elec_trans,
        #                                                tfec_biofuel_transp,
        #                                                renew_elec_heat_indu,
        #                                                renew_elec_heat_build]
                                                       
                
        #         return sector_disconnected_values, sector_disconnected_additional_data
            
            
        #     except:
                
        #         print("Error:")
        #         print("No information found for Additional Renewable Electricity for Heat")
        #         print("Make sure there is available information for the selected year in Additional Renewable Electricity for Heat")
        #         sys.exit()

        # else:
        #     print("Error:")
        #     print("No information found for Additional Renewable Electricity for Heat")
        #     print("Make sure there is available information for the selected year in Additional Renewable Electricity for Heat")
        #     sys.exit()            



    def build(self, df_renew_elec_heat_indus_build, country_name, country_code, adj_series, raw_series, raw_data, year):
        
        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////
        
        sector_disconnected_variables = ['Share (%) - TFEC - Electricity',
                                         'Share (%) - TFEC - Electricity - Renewable',
                                         'Share (%) - TFEC - Transport',
                                         'Share (%) - TFEC - Transport - Renewable',
                                         'Share (%) - TFEC - Transport - Renewable - Biofuels',
                                         'Share (%) - TFEC - Transport - Renewable - Electricity',
                                         'Share (%) - TFEC - Transport - Non-renewable electricity',
                                         'Share (%) - TFEC - Heat',
                                         'Share (%) - TFEC - Heat - Renewable',
                                         'Share (%) - TFEC - Heat - Renewable - Modern renewables',
                                         'Share (%) - TFEC - Heat - Renewable - Electricity',
                                         'Share (%) - TFEC - Heat - Non-renewable electricity']
        
        
        sector_disconnected_additional_variables = ['TFEC',
                                                    'Total Heat Consumption',
                                                    'Traditional Biomass',
                                                    'Renewable Electricity Heat',
                                                    'Total Electricity Heat',
                                                    'Bioenergy Heat',
                                                    'TFEC (TJ) - Transport',
                                                    'Electricity Transport',
                                                    'Biofuels Transport',
                                                    'Renewable Electricity Industry',
                                                    'Renewable Electricity Buildings']
                    
        
        
        
        # sector_disconnected_variables = ['Electricity share of TFEC (Excl. electricity for transport and heat)',
        #                                  'Electricity share of TFEC (Excl. electricity for transport and heat) - Renewable electricity',
        #                                  'Transport share of TFEC',
        #                                  'Transport share of TFEC - Renewable energy',
        #                                  'Transport share of TFEC - Renewable energy - Biofuels',
        #                                  'Transport share of TFEC - Renewable energy - Renewable electricity for transport',
        #                                  'Transport share of TFEC - Non-renewable electricity',
        #                                  'Heat share of TFEC',
        #                                  'Heat share of TFEC - Renewable energy',
        #                                  'Heat share of TFEC - Renewable energy - Modern renewables other than electricity ',
        #                                  'Heat share of TFEC - Renewable energy - Renewable electricity for heat',
        #                                  'Heat share of TFEC - Non-renewable electricity']
                                            
        country_name = country_name.title()
        sector_disconnected_values, sector_disconnected_additional_data = self.calculate(df_renew_elec_heat_indus_build, country_name, country_code, adj_series, raw_series, raw_data, year)
        
        
        data = {"Variable": sector_disconnected_variables, year: sector_disconnected_values}
        df_sector_disconnected = pd.DataFrame(data)
        df_sector_disconnected.set_index("Variable", drop=True, inplace=True)
        
        data = {"Variable": sector_disconnected_additional_variables, year: sector_disconnected_additional_data}
        df_sector_disconnected_additional_data = pd.DataFrame(data)
        df_sector_disconnected_additional_data.set_index("Variable", drop=True, inplace=True)
        
        
        return df_sector_disconnected, df_sector_disconnected_additional_data

        

# if __name__ == "__main__":
    
#     from RawSeries import RawSeries
#     from ProcessedSeries import ProcessedSeries
#     from DataManager import DataManager
#     from HeatBio import HeatBio
#     from ElectricityUseAdjustment import ElectricityUseAdjustment
#     from AdjustedSeries import AdjustedSeries
    
    
#     y = 2019
#     country_code = "wld"
#     nonOECD_code = "nonOECD"


#     # Import classes
#     d = DataManager()
#     r_s = RawSeries()
#     p_s = ProcessedSeries()
#     h_b = HeatBio()
#     e_a = ElectricityUseAdjustment()
#     a_s = AdjustedSeries()
#     s_d = SectoralDisconnect()
    
    
#     # Import world and nonOECD dataframes
#     df = d.import_data(country_code, y)
#     df_nonOECD = d.import_data(nonOECD_code, y)
    
    
#     # Build Heat and Bio
#     df_heat_bio = h_b.build(df, df_nonOECD, y)
#     # Build Raw Series
#     df_raw = r_s.build(df, df_nonOECD, df_heat_bio, y)
#     # Build Processed series
#     df_pross = p_s.build(df_raw, y)
#     # Build adjustment factors
#     df_adj_factors = e_a.build_adjustment_factors(df, y)
#     # Build adjusted series
#     df_adj_series = a_s.build(df_raw, df_adj_factors, y)


#     df_sector_disconnected = s_d.build(df_adj_series, df_raw, df, y)


    

        