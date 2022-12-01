# -*- coding: utf-8 -*-
"""
Created on Sat Mar  5 18:05:53 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Required Libraries------
# ////////////////////////////////

import matplotlib.pyplot as plt
import squarify
import seaborn as sns

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class PlotRenewTFECFinalEnergyUse:
    
    
    def create_plot(self, df_sector_disconnected):
        
        
        # General plot
        year = df_sector_disconnected.columns.values[0]
        a1 = df_sector_disconnected.iloc[:,0]['Electricity share of TFEC (Excl. electricity for transport and heat)']
        b1 = df_sector_disconnected.iloc[:,0]['Transport share of TFEC']
        c1 = df_sector_disconnected.iloc[:,0]['Heat share of TFEC']
        la1 = round(a1*100,1)
        lb1 = round(b1*100,1)
        lc1 = round(c1*100,1)        
        sns.set_style(style="whitegrid")
        sizes = [a1,b1,c1]
        label=[f"Power - {la1}%", f"Transport - {lb1}%",f"Thermal - {lc1}%"]
        colors=['#798594','#9b9c40','#ce920a']
        plt.figure(figsize=(18,9))
        squarify.plot(sizes=sizes, label=label, alpha=1,color=colors, text_kwargs={'color': 'white', 'size': 22, 'weight':'bold'}, norm_x=100, norm_y=10,linewidth=0)
        plt.title(f"Renewable Energy in Total Final Energy Consumption, by Sector {year}", fontsize=20)
        plt.axis('off')
        plt.show()
        
        
        # Power
        a2 = df_sector_disconnected.iloc[:,0]['Electricity share of TFEC (Excl. electricity for transport and heat) - Renewable electricity']
        b2 = (1-a2)/3
        c2 = (1-a2)/3
        d2 = (1-a2)/3
        la2 = round(a2*100,1)
        sns.set_style(style="whitegrid")
        sizes = [a2,b2,c2,d2]
        label1=[f"Renewable Energy - {la2}%", "","","Power"]
        label2=["", "","","Power"]
        colors=['#fdc306','#798594', '#798594', '#798594']
        plt.figure(figsize=(12,12))
        ax = squarify.plot(sizes=sizes, label=label2, alpha=1,color=colors, text_kwargs={'color': 'white', 'size': 28,'weight':'bold'}, linewidth=0)
        plt.axis('off')
        ax.set_aspect('equal')
        legend_properties = {'weight':'bold', "size":19 }
        plt.legend(handles=ax.containers[0][0:2], labels=label1[0:2],
                   handlelength=1, handleheight=1, loc= 'lower right', labelcolor='w', facecolor="none", frameon=False, prop = legend_properties)
        
        plt.show()
        
        
        # Thermal
        a3 = df_sector_disconnected.iloc[:,0]['Heat share of TFEC - Renewable energy']
        b3 = df_sector_disconnected.iloc[:,0]['Heat share of TFEC - Non-renewable electricity']
        c3 = (1-a3-b3)/3
        d3 = (1-a3-b3)/3
        e3 = (1-a3-b3)/3
        la3 = round(a3*100,1)
        lb3 = round(b3*100,1)
        sns.set_style(style="whitegrid")
        sizes = [a3,b3,c3,d3,e3]
        label1=[f"Renewable Energy - {la3}%", f"Non-renewable electricity - {lb3}%","Thermal", "", ""]
        label2=["","","", "","Thermal"]
        colors=['#fdc306','#A3740A', '#ce920a', '#ce920a', '#ce920a']
        plt.figure(figsize=(12,12))
        ax = squarify.plot(sizes=sizes, label=label2, alpha=1,color=colors, text_kwargs={'color': 'white', 'size': 28, 'weight':'bold'},norm_x=100, norm_y=100, linewidth=0)
        plt.axis('off')
        ax.set_aspect('equal')
        legend_properties = {'weight':'bold', "size":19 }
        
        plt.legend(handles=ax.containers[0][0:2], labels=label1[0:2],
                   handlelength=1, handleheight=1, loc= 'lower right', labelcolor='w', facecolor="none", frameon=False, prop = legend_properties)
        
        plt.show()
        
        
        # Transport
        a4 = df_sector_disconnected.iloc[:,0]['Transport share of TFEC - Renewable energy']
        b4 = df_sector_disconnected.iloc[:,0]['Transport share of TFEC - Non-renewable electricity']
        c4 = (1-a4-b4)/3
        d4 = (1-a4-b4)/3
        e4 = (1-a4-b4)/3
        la4 = round(a4*100,1)
        lb4 = round(b4*100,1)
        sns.set_style(style="whitegrid")
        sizes = [a4,b4,c4,d4,e4]
        label1=[f"Renewable Energy - {la4}%", f"Non-renewable electricity - {lb4}%","","Transport",""]
        label2=["", "","","","Transport"]
        
        colors=['#fdc306','#66671F', '#9b9c40', '#9b9c40', '#9b9c40']
        plt.figure(figsize=(12,12))
        ax = squarify.plot(sizes=sizes, label=label2, alpha=1,color=colors, text_kwargs={'color': 'white', 'size': 28, 'weight':'bold'}, norm_x=100, norm_y=100, linewidth=0)
        plt.axis('off')
        ax.set_aspect('equal')
        legend_properties = {'weight':'bold', "size":19 }
        plt.legend(handles=ax.containers[0][0:2], labels=label1[0:2],
                   handlelength=1, handleheight=1, loc= 'lower right', labelcolor='w', facecolor="none", frameon=False, prop = legend_properties)
        plt.show()
            


if __name__ == "__main__":
    
    from RawSeries import RawSeries
    from ProcessedSeries import ProcessedSeries
    from DataManager import DataManager
    from HeatBio import HeatBio
    from ElectricityUseAdjustment import ElectricityUseAdjustment
    from AdjustedSeries import AdjustedSeries
    from SectoralDisconnect import SectoralDisconnect
    
    
    y = 2019
    country_code = "wld"
    nonOECD_code = "nonOECD"


    # Import classes
    d = DataManager()
    r_s = RawSeries()
    p_s = ProcessedSeries()
    h_b = HeatBio()
    e_a = ElectricityUseAdjustment()
    a_s = AdjustedSeries()
    s_d = SectoralDisconnect()
    p = PlotRenewTFECFinalEnergyUse()
    
    
    # Import world and nonOECD dataframes
    df = d.import_data(country_code, y)
    df_nonOECD = d.import_data(nonOECD_code, y)
    
    
    # Build Heat and Bio
    df_heat_bio = h_b.build(df, df_nonOECD, y)
    # Build Raw Series
    df_raw = r_s.build(df, df_nonOECD, df_heat_bio, y)
    # Build Processed series
    df_pross = p_s.build(df_raw, y)
    # Build adjustment factors
    df_adj_factors = e_a.build_adjustment_factors(df, y)
    # Build adjusted series
    df_adj_series = a_s.build(df_raw, df_adj_factors, y)


    df_sector_disconnected = s_d.build(df_adj_series, df_raw, df, y)
    
    
    f = p.create_plot(df_sector_disconnected)



