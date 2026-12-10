# -*- coding: utf-8 -*-
"""
Created on Wed Aug 19 15:08:43 2026

@author: Tarun
"""

cw= pd.read_csv(r"C:\Users\tarun\Desktop\mech-buy\dashboard\data\core-watchlist.csv")
import requests
import yfinance as yf

def get_ticker_from_isin(isin_code):
    url = "https://query2.finance.yahoo.com/v1/finance/search"
    params = {'q': isin_code, 'quotesCount': 1, 'newsCount': 0}
    headers = {'User-Agent': 'Mozilla/5.0'}  # Required to prevent 403 blocks
    
    response = requests.get(url, params=params, headers=headers)
    data = response.json()
    
    quotes = data.get('quotes', [])
    if quotes:
        return quotes[0]['symbol']  # Returns the correct Yahoo ticker (e.g., 'AAPL' or 'INFY.NS')
    else:
        raise ValueError(f"No ticker found for ISIN: {isin_code}")

# Example usage with Apple's ISIN (US0378331005)
# isin = "INE00TV01023"
# ticker_symbol = get_ticker_from_isin(isin)
# print(f"Resolved Ticker: {ticker_symbol}")

#cw['ISIN Code']

TICKERS=[]

for i in range(len(cw)):
    print('.', end="", flush=True)

    try:
        ticker_symbol = get_ticker_from_isin(cw['ISIN Code'].iloc[i])
        TICKERS.append(ticker_symbol)
    except:
        ticker_symbol=str(cw['NSE Code'].iloc[i])+'.NS'
        TICKERS.append(ticker_symbol)


print(list(set(TICKERS)))

# =============================================================================
# 
# =============================================================================

TICKERS=['M&MFIN.NS','BANCOINDIA.NS', 'ASHAPURMIN.NS', 'IBULLSLTD.NS', 'PRIZOR.NS', 'INDRAMEDCO.NS', 'LODHA.NS', 'EFCIL.BO', 'BLUEWATER.NS', 'GENUSPOWER.BO', 'MOTHERSON.BO', 'ZAGGLE.NS', 'SARDAEN.NS', 'ROBU.BO', 'IIFLCAPS.NS', 'SWANCORP.BO', 'CGCL.BO', 'EPL.BO', 'DLINKINDIA.BO', 'SIGMAADV.BO', 'SAMBHV.BO', 'NUVAMA.NS', 'VIKRAN.NS', 'ATHERENERG.NS', 'CLN.BO', 'SUGSLLOYD.BO', 'JAYKAY.BO', 'SONACOMS.NS', 'CRAMC.NS', 'NMDC.NS', 'TIMETECHNO.NS', 'KERNEX.NS', 'V2RETAIL.NS', 'POWERICA.NS', 'THANGAMAYL.NS', 'KRISHANA.NS', 'APTUS.NS', 'CEMPRO.NS', 'SKIPPER.BO', 'DEEPINDS.NS', 'SAGILITY.NS', 'MUTHOOTFIN.NS', 'TATATECH.NS', 'TATAELXSI.NS', 'SUZLON.NS', 'BLACKBUCK.NS', 'SHAKTIPUMP.NS', 'JSLL.NS', 'ACE.NS', 'AIRFLOA.BO', 'NETWORK18.NS', 'BONDADA.BO', 'AEROENTER.BO', 'JUJHARLOGI.BO', 'FORCEMOT.NS', 'GODFRYPHLP.NS', 'NSL.BO', 'DPABHUSHAN.NS', 'OPTIEMUS.BO', 'RUBICON.NS', 'SEDEMAC.NS', 'PICCADIL.NS', 'EBGNG.NS', 'TVSHLTD.NS', 'COHANCE.NS', 'POCL.BO', 'SEAMECLTD.NS', 'GOKULAGRO.NS', 'VMARCIND.NS', 'DHAMPURSUG.NS', 'TEXRAIL.NS', 'WELCORP.NS', 'PNGJL.NS', 'DIXON.NS', 'META.BO', 'APCOTEXIND.NS', 'TVSMOTOR.BO', 'INDOFARM.NS', 'CWD.BO', 'CHENNPETRO.NS', 'PGEL.BO', 'NYKAA.NS', 'SENCO.NS', 'DIACABS.BO', 'LIOTECH.BO', 'WAAREERTL.NS', 'GALLANTT.NS', 'LLOYDSME.NS', 'REFEX.NS', 'COROMANDEL.NS', 'GOCOLORS.NS', 'KPEL.BO', 'SOTL.NS', 'JINDRILL.NS', 'UTLSOLAR.NS', 'CDG.BO', 'SHARDACROP.NS', 'TARIL.BO', 'SENORES.NS', 'LEAPIND.NS', 'MUKKA.NS', 'DMCC.BO', 'VIVIANA.NS', 'SPARC.NS', 'SUDARSCHEM.NS', '360ONE.NS', 'DIVGIITTS.BO', 'BALUFORGE.NS', 'MANORAMA.BO', 'SHILCTECH.NS', 'AVALON.NS', 'CELLECOR.NS', 'SUDARSHAN.BO', 'RELIANCE.NS', 'SILVERTUC.NS', 'SANGHVIMOV.NS', 'SMLMAH.NS', 'BORORENEW.NS', 'KISSHT.NS', 'VALIANT.BO', 'MODISONLTD.BO', 'M&MFIN.NS', 'ROSSTECH.NS', 'PREMEXPLN.NS', 'EIEL.NS', 'INDOTECH.NS', 'SAILIFE.NS', 'EMMVEE.NS', 'SUVEN.NS', 'BALUFORGE.BO', 'KRN.NS', 'GOODLUCK.BO', 'IOC.NS', 'MANYAVAR.NS', 'TRANSRAILL.NS', 'DELTACORP.BO', 'SAMBHV.NS', 'WEBELSOLAR.BO', 'RELTD.NS', 'FISCHER.BO', 'UNIPARTS.NS', 'EPIGRAL.NS', 'OSELDEVICE.NS', 'CEATLTD.NS', 'POLICYBZR.NS', 'BSE.NS', 'CRIZAC.NS',  'VEDL.NS', 'TAURIAN.NS', 'TRAVELFOOD.NS', 'GANESHHOU.NS', 'LENSKART.NS', 'VEDL.BO', 'PARADEEP.NS', 'HONASA.NS', 'KRISHNADEF.NS', 'BLS.NS', 'AZAD.NS', 'WAAREEENER.NS', 'VIKRAMSOLR.NS', 'HBLENGINE.NS', 'MONARCH.NS', 'WHEELS.NS', 'ASKAUTOLTD.NS', 'INDUSTOWER.NS', 'GRAMEVA.BO', 'PREMIERENE.NS', 'MSAFE.BO', 'JIOFIN.NS', 'MOSCHIP.BO', 'REDINGTON.NS', 'DABUR.NS', 'MCX.NS', 'ARIS.NS', 'GULPOLY.BO', 'JYOTICNC.NS', 'GRSE.NS', 'ZTECH.NS', 'TIMETECHNO.BO', 'CARRARO.NS', 'SHREEREF.BO', 'NIRLON.NS', 'CHALET.NS', 'PRICOLLTD.NS']

tick=[i for i in cw[~cw['NSE Code'].isnull()]['NSE Code'] if i not in [j.split('.')[0] for j in TICKERS]]
tick=[i+'.NS' for i in tick]
TICKERS=list(set(TICKERS+tick))
print(TICKERS)



