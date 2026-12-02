import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime
import yfinance as yf
from datetime import date, datetime, time, timezone

def get_stock_data(ticker, start, end):
    data = yf.download(ticker, start=start, end=end, auto_adjust=False)
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    data = data.loc[:, ~data.columns.duplicated()]
    data = data.reset_index()
    data["Ticker"] = ticker
    return data

ticker = 'DIS'
start = datetime (2025, 1, 1)
end = datetime.today()

d = get_stock_data(ticker, start, end)
print(d.head())

d = d.pivot(index='Date', columns='Ticker', values='Close')
print(d.head())

SPY = get_stock_data('SPY', start, end)
IYW = get_stock_data('IYW', start, end)
VT = get_stock_data('VT', start, end)
DBA = get_stock_data('DBA', start, end)
TLT = get_stock_data('TLT', start, end)
PDBC = get_stock_data('PDBC', start, end)
IAU = get_stock_data('IAU', start, end)

print(SPY.info())

SPY = SPY.reset_index().pivot(index='Date', columns='Ticker', values='Close')
IYW = IYW.reset_index().pivot(index='Date', columns='Ticker', values='Close')
VT = VT.reset_index().pivot(index='Date', columns='Ticker', values='Close')
DBA = DBA.reset_index().pivot(index='Date', columns='Ticker', values='Close')
TLT = TLT.reset_index().pivot(index='Date', columns='Ticker', values='Close')
PDBC = PDBC.reset_index().pivot(index='Date', columns='Ticker', values='Close')
IAU = IAU.reset_index().pivot(index='Date', columns='Ticker', values='Close')

stock = pd.concat([SPY, IYW, VT, DBA, TLT, PDBC, IAU], axis=1, join='outer')
print(stock.head())

plt.style.use('ggplot')
stock.plot(figsize=(20, 10))
plt.show()

macro_shock = stock['2025-1-1':'2025-11-30']
plt.style.use('ggplot')
macro_shock.plot(figsize=(20, 10))
plt.show()

x = macro_shock.index
s_y = macro_shock[['SPY']]
i_y = macro_shock[['IAU']]
d_y = macro_shock[['DBA']]
t_y = macro_shock[['TLT']]

fig, axs = plt.subplots(1, 3, figsize=(15, 5))
axs[0].plot(x, s_y)
axs[1].plot(x, i_y)
axs[2].plot(x, t_y)

for ax in axs:
    ax.tick_params(axis='x', rotation=45)

print(fig.suptitle('Macro Shack'))

ticker = 'PDBC'
start = datetime(2025, 1, 1)
end = datetime.today()

df = get_stock_data(ticker, start, end)
print(df.head())
df = df.drop(['Ticker', 'High', 'Low', 'Open', "Adj Close"], axis=1)
print(df.head())

x = df.index
y = df['Volume']
plt.figure(figsize=(15, 3))
plt.bar(x, y)
plt.show()

fig = plt.figure(figsize=(12, 8))
top_grid = plt.subplot2grid((4,4), (0,0), rowspan=3, colspan=4)
bottom_grid = plt.subplot2grid((4,4), (3,0), rowspan=1, colspan=4)

top_grid.plot(df.index, df['Close'], label='Close')
bottom_grid.plot(df.index, df['Volume'], label='Volume')

plt.tight_layout()
plt.legend()
plt.show()

print(stock.head())
print(stock['SPY'])
print(stock['SPY'].shift(1))

spy_dayily_pc=(stock['SPY']/stock['SPY'].shift(1)-1)*100
print(spy_dayily_pc)
spy_dayily_pc.plot(figsize=(12, 5), title='SPY Daily Percentage Change')
plt.tight_layout()
plt.show()

spy_dayily_pc.iloc[0] = 0
plt.hist(spy_dayily_pc, bins = 50)
plt.show()

stock_dayily_pc=(stock-stock.shift(1))/stock.shift(1)*100
print(stock_dayily_pc.head())

stock_d_cr=stock_dayily_pc.cumsum()
print(stock_d_cr)
stock_d_cr.plot(figsize=(20,10))
plt.show()

df_corr = stock_dayily_pc.corr()
print(df_corr)

plt.imshow(df_corr, cmap='hot', interpolation='none')
plt.colorbar()
plt.xticks(range(len(df_corr)), df_corr.columns)
plt.yticks(range(len(df_corr)), df_corr.columns)

plt.gcf().set_size_inches(10, 10)
plt.show()

plt.scatter(df_corr.SPY,df_corr.VT)
plt.show()

periods = 75
vol = stock_dayily_pc.rolling(window=periods).std()
print(vol)

vol["SPY"].plot()
vol["TLT"].plot()
vol["DBA"].plot()

plt.show()