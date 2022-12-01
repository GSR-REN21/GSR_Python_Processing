# ////////////////////////////////
# -------Class Definition---------
# ////////////////////////////////

class CreateMemoFossils:

    # ////////////////////////////////
    # ----Fossil Energy Sources-------
    # ////////////////////////////////

    def __init__(self):
        self.FossilList = ['Hard coal (if no detail)',
                           'Brown coal (if no detail)',
                           'Anthracite',
                           'Coking coal',
                           'Other bituminous coal',
                           'Sub-bituminous coal',
                           'Lignite',
                           'Patent fuel',
                           'Coke oven coke',
                           'Gas coke',
                           'Coal tar',
                           'BKB',
                           'Gas works gas',
                           'Coke oven gas',
                           'Blast furnace gas',
                           'Other recovered gases',
                           'Peat',
                           'Peat products',
                           'Oil shale and oil sands',
                           'Natural gas',
                           'Crude/NGL/feedstocks (if no detail)',
                           'Crude oil',
                           'Natural gas liquids',
                           'Refinery feedstocks',
                           'Additives/blending components',
                           'Other hydrocarbons',
                           'Refinery gas',
                           'Ethane',
                           'Liquefied petroleum gases (LPG)',
                           'Motor gasoline excl. biofuels',
                           'Aviation gasoline',
                           'Gasoline type jet fuel',
                           'Kerosene type jet fuel excl. biofuels',
                           'Other kerosene',
                           'Gas/diesel oil excl. biofuels',
                           'Fuel oil',
                           'Naphtha',
                           'White spirit & SBP',
                           'Lubricants',
                           'Bitumen',
                           'Paraffin waxes',
                           'Petroleum coke',
                           'Other oil products',
                           'Industrial waste',
                           'Municipal waste (non-renewable)',
                           'Other sources']

    # ////////////////////////////////
    # ------Create Memo Fossils-------
    # ////////////////////////////////

    def create_memo_fossils(self, df):
        a = df[self.FossilList]
        df['Memo: Fossils'] = a.sum(axis=1, skipna=True)
        return df
