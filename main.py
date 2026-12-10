# -*- coding: utf-8 -*-
"""
Created on Mon Aug  3 21:19:45 2026

@author: tarun
flag is close > 25sma
flag counter is consecutive days above 25sma
"""

import os

os.chdir(r'C:\Users\tarun\Desktop\mech-buy\dashboard-fno')

# =============================================================================
# get current data
# =============================================================================

from get_data import *

from portfolio_manager import *

from config import *

TICKERS=list(set(TICKERS))
#start_date="2026-01-01"

data = download_data(TICKERS,start_date)

data = prepare_indicators(data)
all_nifty = download_nifty(start_date)
nifty={"nifty":all_nifty}
nifty = prepare_indicators(nifty)

data['nifty']=nifty['nifty']


data_hourly = download_data_hourly(TICKERS)

data_hourly = prepare_indicators(data_hourly, flag='SMA100')

all_nifty_hourly = download_nifty_hourly()
nifty_hourly={"nifty":all_nifty_hourly}
nifty_hourly = prepare_indicators(nifty_hourly,flag='SMA100')

data_hourly['nifty']=nifty_hourly['nifty']






# =============================================================================
# get current portfolio
# =============================================================================

# portfolio= current_list.copy()
# portfolio['nifty']={'qty':1000}
# #portfolio={i.split('.')[0]:j for i,j in portfolio.items()}

import json

# Read dictionary from JSON
with open("data\portfolio.json", "r") as f:
    portfolio = json.load(f)


# =============================================================================
# load PM class and update prices
# =============================================================================

pm = PortfolioManager(data,data_hourly, portfolio, stoploss,pf_start_date)




# =============================================================================
# get sell candidates
# =============================================================================


sell_list= pm.get_sell_list()
sell_list_hourly= pm.get_sell_list_hourly()



# =============================================================================
# get buy candidates
# =============================================================================

buy_list = pm.get_buy_candidates(dist_low, dist_high)
buy_list_hourly = pm.get_buy_candidates_hourly(dist_low, dist_high)





# =============================================================================
# end
# =============================================================================


