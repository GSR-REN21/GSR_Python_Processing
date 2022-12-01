# -*- coding: utf-8 -*-
"""
Created on Fri Mar 18 16:41:33 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Required Libraries------
# ////////////////////////////////

import matplotlib.pyplot as plt
import squarify
import seaborn as sns
import numpy as np
import pandas as pd
from matplotlib.patches import ConnectionPatch

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////

class PlotBioenergy:
    
    def create_plot(self, df_bioenergy_tfec, year):
        
        
        df_bioenergy_tfec["Percentage"] = df_bioenergy_tfec.iloc[:,0]/df_bioenergy_tfec.iloc[0,0]
        
        a = df_bioenergy_tfec["Percentage"]["Non-biomass"]
        b = df_bioenergy_tfec["Percentage"]["Modern bioenergy"]
        c = df_bioenergy_tfec["Percentage"]["Traditional biomass"]
        data = [a,b,c]
        
        la = df_bioenergy_tfec.index[1]
        lb = df_bioenergy_tfec.index[-1]
        lc = df_bioenergy_tfec.index[2]
        labels = [la,lb,lc]
        
    
        fig = plt.figure(figsize=(13,7.5))
        ax1 = fig.add_subplot(121)
        ax2 = fig.add_subplot(122)
    
        colors = ['#ff7f0e', "#1f77b4", "#2ca02c"]
        explode = (0, 0.4, 0)
        angle = 360+(c*360) + (b*360*0.5)
        ax1.pie(data, colors=colors, autopct='%1.1f%%', explode=explode, startangle=angle, textprops={'color':"w", 'size': 15,'weight':'bold'}, radius =  0.95) 
        
        a2 = df_bioenergy_tfec["Percentage"]["Heat, buildings (incl. district heat)"]
        b2 = df_bioenergy_tfec["Percentage"]["Transport"]
        c2 = df_bioenergy_tfec["Percentage"]["Electricity"]
        d2 = df_bioenergy_tfec["Percentage"]["Heat, industry (incl. district heat)"]
        data2 = [a2,b2,c2,d2]

        la2 = df_bioenergy_tfec.index[3]
        lb2 = df_bioenergy_tfec.index[5]
        lc2 = df_bioenergy_tfec.index[-2]
        ld2 = df_bioenergy_tfec.index[4]
        labels2 = [la2,lb2,lc2, ld2]
        colors2 = ['#03254c', "#1167b1", "#187bcd", "#2a9df4"]
        colors2 = ['#a5def2', "#5baeb7", "#1e80c1", "#414c6b"]
        

        l = ax2.pie(data2, autopct='%1.1f%%', colors = colors2, textprops={'color':"w", 'size': 15,'weight':'bold'}, radius =  0.5)
        
        # get the Text object and change the text
        for i,j in enumerate(l[2]):
            val = str(round(data2[i]*100,1)) + "%"
            l[2][i].set_text(val)
                
        con = ConnectionPatch(xyA=(1.2,0), xyB=(-0.6,0),
        coordsA="data", coordsB="data", axesA=ax1, axesB=ax2, arrowstyle='->')
        con.set_color([0,0,0])
        con.set_linewidth(2)
        ax2.add_artist(con)
        
        legend_properties = {"size":12}
        ax1.legend(labels, loc="upper left", prop = legend_properties, frameon=False)
        ax2.legend(labels2, loc="upper right", prop = legend_properties, frameon=False)
        fig.suptitle(f"Shares of Bioenergy in Total Final Energy Consumption, {year}", fontsize=22)

        plt.tight_layout()
        plt.show()
        

if __name__ == "__main__":

    a = ["Global Final Energy Consumption", "Non-biomass", "Traditional biomass", "Heat, buildings (incl. district heat)", "Heat, industry (incl. district heat)", "Transport", "Electricity", "Modern bioenergy"]
    b = [361659723.2, 317246108.8018, 24100000.0, 4879301.131590485, 9888428.826609517, 3700000.0, 1845884.44, 20313614.3982]
    data = {'Variable': a, 2020 : b} 
    df = pd.DataFrame(data)
    df.set_index("Variable", drop=True, inplace=True)
    obj = PlotBioenergy()
    obj.create_plot(df,2020)

