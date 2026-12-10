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
from get_data import download_data, prepare_indicators,download_data_hourly,download_nifty,download_nifty_hourly
from portfolio_manager import PortfolioManager
from utils import show_data

st.set_page_config(
    page_title="Mechanical FnO Dashboard",
    layout="wide"
)

st.title("📈 Mechanical FnO Dashboard")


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

rec= pm.buy_rec()

inc_exp= pm.increase_exposure_candidates()
dec_exp= pm.decrease_exposure_candidates()

#########################################################
# SUMMARY
#########################################################

total_value = sum(
    portfolio[t]["value"]
    for t in portfolio
)
total_value=sum([portfolio[i]['qty']*data[i]['Close'].iloc[-1] for i in  portfolio])
last_value=sum([portfolio[i]['qty']*data[i]['Close'].iloc[-2] for i in  portfolio])

change=round(total_value-last_value)

market_breadth= str(round(100*len(pm.get_Overall_sell_list())/len(data)))+"%"

n_holdings = len(portfolio)

c1, c2, c3,c4 = st.columns(4)

c1.metric(
    "Candidates",
    len(data)
)

c2.metric(
    "Buy Candidates",
    len(buy_list)
)

c3.metric(
    "Sell Candidates",
    len(sell_list)
)

c4.metric(
    "Overall -ve breadth",
    market_breadth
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


#holdings = show_data(data,data_hourly,portfolio)
#holdings_hourly = show_data(data,data_hourly,portfolio)

#nifty= holdings[holdings['Ticker']=='nifty']
#nifty_hourly= holdings_hourly[holdings_hourly['Ticker']=='nifty']
nifty=show_data(data,data_hourly,['nifty'])



st.subheader("NIFTY")

st.dataframe(
    nifty,
    use_container_width=True,
    hide_index=True
)
#########################################################
# HOLDINGS TABLE
#########################################################


# holdings = show_data(data,data_hourly,portfolio)
# holdings['holdings']= [portfolio[i]['qty'] for i in holdings.Ticker]
# holdings['value']= [portfolio[i]['value'] for i in holdings.Ticker]


# st.subheader("Current Portfolio")

# st.dataframe(
#     holdings,
#     use_container_width=True,
#     hide_index=True
# )

#########################################################
# BUY / SELL
#########################################################

# left, right = st.columns(2)

# with left:

#     st.subheader("Buy Candidates")

#     if len(buy_list):

#         df = pd.DataFrame([
#             data[t].iloc[-1]
#             for t in buy_list
#         ])

#         df = df[[
#             "Ticker",
#             "Close",
#             "Dist25",
#             "Change",
#             "flag_counter",
#             "Angle"
#         ]]

#         st.dataframe(
#             df,
#             use_container_width=True,
#             hide_index=True
#         )

#     else:

#         st.success("No Buy Candidates")

# with right:

#     st.subheader("Sell Candidates")

#     if len(sell_list):

#         df = pd.DataFrame([
#             data[t].iloc[-1]
#             for t in sell_list
#         ])

#         df = df[[
#             "Ticker",
#             "Close",
#             "Dist25",
#             "Change",
#             "flag_counter",
#             "Angle"
#         ]]

#         st.dataframe(
#             df,
#             use_container_width=True,
#             hide_index=True
#         )


#     else:

#         st.success("No Sell Signals")
        
        
# =============================================================================
# buy rec
# =============================================================================
# st.subheader("Delnaaz's Recommendation")

# if len(rec)>0:
#     st.dataframe(
#         rec,
#         use_container_width=True,
#         hide_index=True
#     )
# else:
#     st.success("No Open slots to buy")

# =============================================================================
# Increae exposure rec
# =============================================================================
# left, right = st.columns(2)

# with left:

#     st.subheader("Increase exposure candidates")

#     if len(inc_exp)>0:
        
#         inc_rec=show_data(data,data_hourly,inc_exp)
        

        
        
#         st.dataframe(
#             inc_rec,
#             use_container_width=True,
#             hide_index=True
#         )

#     else:
#         st.success("Nothing good to increase exposure")

# with right:

#     st.subheader("Decrease exposure candidates")

#     if len(dec_exp)>0:
        
#         dec_exp=show_data(data,data_hourly,dec_exp)
        

        
        
#         st.dataframe(
#             dec_exp,
#             use_container_width=True,
#             hide_index=True
#         )

#     else:
#         st.success("Nothing bad to decrease exposure")
#         # st.dataframe(
#         #     pd.DataFrame(sell_rows),
#         #     use_container_width=True,
#         #     hide_index=True
#         # )



#########################################################
# BUY STOCK
#########################################################
# st.divider()
# left, right = st.columns(2)

# with left:

    
    
#     st.subheader("Buy Stock")
    
#     with st.form("buy"):
    
#         bticker = st.selectbox(
#             "Ticker",
#             sorted(data.keys()),
#             key="buyticker"
#         )
    
#         # bprice = st.number_input(
#         #     "Price",
#         #     min_value=0.0
#         # )
    
#         bqty = st.number_input(
#             "Qty",
#             min_value=1,
#             step=1
#         )
    
#         submit = st.form_submit_button(
#             "Buy"
#         )
    
#         if submit:
    
#             pm.buy_stock(
#                 bticker,
#                 #bprice,
#                 bqty
#             )
    
#             pm.save_portfolio()
    
#             st.success("Portfolio Updated")

#########################################################
# SELL STOCK
#########################################################
# with right:
#     st.subheader("Sell Stock")
    
    
#     with st.form("sell"):
    
#         bticker = st.selectbox(
    
#             "Holding",
    
#             list(portfolio.keys())
    
#         )
    
#         # bprice = st.number_input(
#         #     "Price",
#         #     min_value=0.0
#         # )
    
#         bqty = st.number_input(
#             "Qty",
#             min_value=1,
#             step=1
#         )
    
#         submit = st.form_submit_button(
#             "Sell"
#         )
    
#         if submit:
    
#             pm.sell_stock(
#                 bticker,
                
#                 bqty
#             )
    
#             pm.save_portfolio()
    
#             st.success("Stock Sold")

#########################################################
# Buy list
#########################################################



holdings = show_data(data,data_hourly,buy_list)

st.subheader("Buy List")

st.dataframe(
    holdings,
    use_container_width=True,
    hide_index=True
)

#########################################################
# sell list
#########################################################



holdings = show_data(data,data_hourly,sell_list)

st.subheader("Sell  List")

st.dataframe(
    holdings,
    use_container_width=True,
    hide_index=True
)

#########################################################
# ALL TABLE
#########################################################



holdings = show_data(data,data_hourly,data)

st.subheader("All Stocks")

st.dataframe(
    holdings,
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# TICKER SELECTION
# --------------------------------------------------

if not holdings.empty:

    ticker = st.selectbox(
        "Select Ticker to view chart",
        options=holdings["Ticker"].tolist(),
        key="selected_ticker"
    )


    # --------------------------------------------------
    # PRICE CHART
    # --------------------------------------------------

    if ticker:

        df = data[ticker].copy()

        st.subheader(f"{ticker} - Price Chart")

        # Prepare date index
        if "date" in df.columns:

            df["date"] = pd.to_datetime(df["date"])
            df = df.set_index("date")

        else:

            df.index = pd.to_datetime(df.index)

        # Select chart columns
        chart_cols = ["Close"]

        for col in ["SMA25", "SMA100"]:
            if col in df.columns:
                chart_cols.append(col)

        chart_data = df[chart_cols].copy()

        chart_data = chart_data.dropna(subset=["Close"])

        st.line_chart(
            chart_data,
            use_container_width=True,
            height=400
        )

        # Show selected ticker's latest details
        st.write("Latest Price:", df["Close"].iloc[-1])

else:

    st.warning("No stocks available in watchlist.")