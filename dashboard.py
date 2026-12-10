# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 20:04:08 2026

@author: tarun

"""


# dashboard.py

import json
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from charts import (
    stock_chart,
    allocation_chart,
    holdings_chart,
    stoploss_chart,
    drawdown_chart,
    volume_chart,
    distance_chart
)
from config import *
from get_data import download_data, prepare_indicators,download_nifty,download_data_hourly,download_nifty_hourly
from portfolio_manager import PortfolioManager
from utils import show_data

st.set_page_config(
    page_title="FnO Buy Dashboard",
    layout="wide"
)

st.title("📈 FnO Buy Dashboard")


#########################################################
# LOAD PORTFOLIO and TICKERS
#########################################################

with open("data/portfolio.json", "r") as f:
    portfolio = json.load(f)

pf_tickers= [i for i in portfolio]

#TICKERS=[i for i in TICKERS if i.split('.')[0] not in [i.split('.')[0] for i in pf_tickers]]

TICKERS= list(set(TICKERS))

#########################################################
# LOAD DATA
#########################################################

@st.cache_data(ttl=3000)
def load_market():

    tickers = list(set(TICKERS))

    data = download_data(
        tickers,
        start_date
    )

    data = prepare_indicators(data)
    all_nifty = download_nifty(start_date)
    nifty={"nifty":all_nifty}
    nifty = prepare_indicators(nifty)

    data['nifty']=nifty['nifty']
    
    data_hourly = download_data_hourly(TICKERS)

    data_hourly = prepare_indicators(data_hourly,flag='SMA100')

    all_nifty_hourly = download_nifty_hourly()
    nifty_hourly={"nifty":all_nifty_hourly}
    nifty_hourly = prepare_indicators(nifty_hourly,flag='SMA100')

    data_hourly['nifty']=nifty_hourly['nifty']

    return data, data_hourly


data,data_hourly = load_market()

# =============================================================================
# initialize pm
# =============================================================================
pm = PortfolioManager(
    data,data_hourly,
    portfolio,
    stoploss,
    pf_start_date
)

portfolio = pm.update_current_portfolio()

buy_list = pm.get_buy_candidates(
    dist_low,
    dist_high
)

sell_list = pm.get_sell_list()


# buy_list_hourly = pm.get_buy_candidates_hourly(
#     dist_low,
#     dist_high
# )

# sell_list_hourly = pm.get_sell_list_hourly()


# buy_list_intersect=[i for i in buy_list if i in buy_list_hourly]

# sell_list_intersect=[i for i in sell_list if i in sell_list_hourly]
#rec= pm.buy_rec()

#inc_exp= pm.increase_exposure_candidates()
#dec_exp= pm.decrease_exposure_candidates()

#########################################################
# SUMMARY
#########################################################

total_value = sum(
    portfolio[t]["value"]
    for t in portfolio
)

n_holdings = len(portfolio)

c2, c3, c4 = st.columns(3)


c2.metric(
    "Holdings",
    n_holdings
)

c3.metric(
    "Buy Candidates",
    len(buy_list)
)

c4.metric(
    "Sell Candidates",
    len(sell_list)
)

st.divider()


#########################################################
# REFRESH
#########################################################

if st.button("🔄 Refresh Data"):

    st.cache_data.clear()

    st.rerun()
#########################################################
# Nifty
#########################################################


holdings = show_data(data,data_hourly,portfolio)
#holdings_hourly = show_data(data,data_hourly,portfolio)

#nifty= holdings[holdings['Ticker']=='nifty']
nifty=show_data(data,data_hourly,['nifty'])
#nifty_hourly= holdings_hourly[holdings_hourly['Ticker']=='nifty']


st.subheader("NIFTY")

st.dataframe(
    nifty,
    use_container_width=True,
    hide_index=True
)

# st.subheader("NIFTY Hourly")

# st.dataframe(
#     nifty_hourly,
#     use_container_width=True,
#     hide_index=True
# )   
#########################################################
# Final BUY LIST 
#########################################################




bl=holdings[[True if i in buy_list else False  for i in holdings['Ticker']]]

st.subheader("Final Buy List")

st.dataframe(
    bl,
    use_container_width=True,
    hide_index=True
)

#########################################################
# Final SELL LIST
#########################################################



sl=holdings[[True if i in sell_list else False  for i in holdings['Ticker']]]

st.subheader("Final Sell List")

st.dataframe(
    sl,
    use_container_width=True,
    hide_index=True
)



# #########################################################
# # BUY LIST daily
# #########################################################



# bl1=holdings[[True if i in buy_list else False  for i in holdings['Ticker']]]

# st.subheader("Buy List daily")

# st.dataframe(
#     bl1,
#     use_container_width=True,
#     hide_index=True
# )

# #########################################################
# # BUY LIST hourly
# #########################################################



# bl2=holdings_hourly[[True if i in buy_list_hourly else False  for i in holdings_hourly['Ticker']]]

# st.subheader("Buy List hourly")

# st.dataframe(
#     bl2,
#     use_container_width=True,
#     hide_index=True
# )


# #########################################################
# # SELL LIST daily
# #########################################################



# sl1=holdings[[True if i in sell_list else False  for i in holdings['Ticker']]]

# st.subheader("Sell List daily")

# st.dataframe(
#     sl1,
#     use_container_width=True,
#     hide_index=True
# )

# #########################################################
# # SELL LIST hourly
# #########################################################



# sl2=holdings_hourly[[True if i in sell_list_hourly else False  for i in holdings_hourly['Ticker']]]

# st.subheader("Sell List hourly")

# st.dataframe(
#     sl2,
#     use_container_width=True,
#     hide_index=True
# )
#########################################################
# ALL TABLE
#########################################################



holdings = show_data(data,data_hourly,data)

st.subheader("All Daily")

st.dataframe(
    holdings,
    use_container_width=True,
    hide_index=True
)


# #########################################################
# # ALL TABLE Hourly
# #########################################################



# holdings = show_data(data,data_hourly,data)

# st.subheader("All Hourly")

# st.dataframe(
#     holdings,
#     use_container_width=True,
#     hide_index=True
# )
