# -*- coding: utf-8 -*-
"""
Created on Wed Feb  9 22:49:16 2022

@author: Nicolas Achury
"""

# ////////////////////////////////
# -------Required Libraries------
# ////////////////////////////////

import pandas as pd

# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////


class ProcessedSeries:

    def calculate(self, df, year):

        self.data = df
        self.year = year

        # /////////////////////////////////////////////////////////
        # -----------------Calculate from raw series ---------------
        # /////////////////////////////////////////////////////////

        tfec = self.data[self.year]['Total final consumption'] - \
            self.data[self.year]['Non-energy use']
        tfec_nuclear = self.data[self.year]['Electricity consumption - Nuclear'] + \
            self.data[self.year]['Heat consumption (from heat plants) - Nuclear']
        tfec_renewable = self.data[self.year]['Total final consumption - Renewable'] + \
            self.data[self.year]['Electricity consumption - Renewable'] + \
            self.data[self.year]['Heat consumption (from heat plants) - Renewable']
        tfec_fossil = tfec - tfec_nuclear - tfec_renewable
        tfec_renew_share = tfec_renewable/tfec
        tfec_trad_biomass = self.data[self.year]['Traditional Biomass (TJ)']
        tfec_elec_renew = self.data[self.year]['Electricity consumption'] * \
            self.data[self.year]['Electricity Output (GWh) - Renewable - Share(%)']
        tfec_elec_renew_hydro = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - Hydropower'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_elec_renew_geo = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - Geothermal'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_elec_renew_pv = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - Solar PV'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_elec_renew_csp = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - CSP'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_elec_renew_ocean = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - Ocean'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_elec_renew_wind = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - Wind'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_elec_renew_biopower = tfec_elec_renew * \
            self.data[self.year]['Electricity Output (GWh) - Biopower'] / \
            self.data[self.year]['Electricity Output (GWh) - Renewable']
        tfec_bioheat_indus = self.data[self.year][
            'Modern renewable heat (TJ) - Bioenergy industry and agriculture']
        tfec_heat_solar = self.data[self.year]['Modern renewable heat (TJ) - Solar heat']
        tfec_heat_geo = self.data[self.year]['Modern renewable heat (TJ) - Geothermal heat']
        tfec_heat_other_renew = self.data[self.year][
            'Heat consumption (from heat plants) - Renewable']
        tfec_biofuel_transp = self.data[self.year]['Biofuels transport']
        tfec_bioheat_build = tfec_renewable - tfec_trad_biomass - tfec_elec_renew - tfec_bioheat_indus - \
            tfec_heat_solar - tfec_heat_geo - tfec_heat_other_renew - tfec_biofuel_transp
        tfec_heat_renew = tfec_bioheat_indus + tfec_bioheat_build + \
            tfec_heat_solar + tfec_heat_geo + tfec_heat_other_renew

        processed_values = [tfec,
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

        return processed_values

    def build(self, df, year):

        # /////////////////////////////////////////////////////////
        # ------------------Build Data Frame ----------------------
        # /////////////////////////////////////////////////////////

        processed_variables = ['TFEC (TJ)',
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

        processed_values = self.calculate(df, year)
        data = {"Variable": processed_variables, year: processed_values}
        df_series = pd.DataFrame(data)
        df_series.set_index("Variable", drop=True, inplace=True)

        return df_series
