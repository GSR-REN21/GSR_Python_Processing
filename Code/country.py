#////////////////////////////////
#-------Requiered Libraries------
#////////////////////////////////

import requests
import wbgapi as wb
import numpy as np
import pandas as pd
from pathlib import Path
import sys
import os

#////////////////////////////////
#----OECD Countries Dataset -----
#////////////////////////////////

OECD = ['AUS', 'AUT', 'BEL', 'CAN', 'CHL', 'COL', 'CRI', 'CZE', 'DNK', 'EST', 'FIN', 'FRA', 'DEU', 'GRC', 'HUN', 'ISL', 'IRL',
        'ISR', 'ITA', 'JPN', 'KOR', 'LVA', 'LTU', 'LUX', 'MEX', 'NLD', 'NZL', 'NOR', 'POL', 'PRT', 'SVK', 'SVN', 'ESP',
        'SWE', 'CHE', 'TUR', 'GBR', 'USA', "AUT", "BEL", "CYP", "BGR", "HRV", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC",
           "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE", "EUN"]

#////////////////////////////////
#-------Class Definition---------
#////////////////////////////////

class Country:
    
    def __init__(self):
        
        # Endpoint selection
        self.endpoint = 'https://api.worldbank.org/v2/country'
        p = Path(os.path.dirname(os.path.realpath(__file__)))
        self.path = str(p.parent)
        
        
    
    #////////////////////////////////
    #---------Country Data----------
    #////////////////////////////////
    
    def get_country_data(self,country_code,year):
        
        # There are various series available from World Bank's data API
        # See the description running:
        # print(wb.series.info(q='GDP'))
        
        # Fetching information from API
        country_code = country_code.upper()
        response = requests.get(url=f'{self.endpoint}/{country_code}?format=json')
        
        # Try whether the response has information for the selected country code
        try:
            data = response.json()[1][0]
            name = data['name']
            iso3_code = data["id"]
        # Invalid country code
        except:
            
            if country_code == "EU27":
                name = "European Union - 27"
                iso3_code = 'eun'
            elif country_code == "EU28":
                name = "European Union - 28"
                iso3_code = 'eun'
            elif country_code == "WORLD" or country_code == "WLD":
                name = 'WORLD'
                iso3_code = 'wld'
            elif country_code == "NONOECD":
                name = 'nonOECD'
                iso3_code = 'nonOECD'                
            else:
                name = 'Country does not exist'
                iso3_code = 'Invalid Code'

        # Try fetch population 
        try:
            population = next(wb.data.fetch(series='SP.POP.TOTL', economy=iso3_code, time=year))['value']
        # Invalid country code or year
        except:
            population = np.nan
    
        # Try fetch GDP (current US$)
        try:
            GDP = next(wb.data.fetch(series='NY.GDP.MKTP.CD', economy=iso3_code, time=year))['value']
        except:
            GDP = np.nan
        
        
        Parameters = {'Name':name, 'Code':iso3_code, 'Population': population, 'GDP': GDP}
        return Parameters


    #////////////////////////////////
    #---------Country OECD----------
    #////////////////////////////////        
                    
    def is_oecd(self,country_code):
        
        country_code = country_code.upper()
        # Check whether the country code exists within the dataset of OECD countries
        if country_code in OECD:
            return True            
        else:
            return False
        









