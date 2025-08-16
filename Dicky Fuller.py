import pandas_market_calendars as mcal
import datetime
from polygon import RESTClient
import Support as my_stuff
import matplotlib.pyplot as plt
import numpy as np
from statsmodels.tsa.stattools import adfuller
from statsmodels.api import OLS
np.random.seed(289)


def test_for_cointegration( X_n, Y_n ):
    result = OLS( Y_n, X_n ).fit()    # regress Y on X
    pvalue = adfuller(result.resid)   # low p-value means reject the null hypothesis that *not* cointegrated; thus small p-value means cointegrated
    return pvalue, result

api_key = ""

nyse = mcal.get_calendar('NYSE')

start_date = datetime.datetime.strptime('2020-01-05', '%Y-%m-%d').date()
#end_date = datetime.datetime.today().strftime('%Y-%m-%d')
end_date = datetime.datetime.strptime('2021-01-05', '%Y-%m-%d').date()

print(start_date, end_date)

#APPL = my_stuff.Stock("AAPL", start_date, end_date)

stock1 = my_stuff.Stock("SOXL", start_date, end_date)
stock2 = my_stuff.Stock("SOXX", start_date, end_date)

#percent return of stock 1 from 1 day to last day using close
pchange1 = (stock1.df['close'].iloc[-1] - stock1.df['close'].iloc[0]) / stock1.df['close'].iloc[0]
pchange2 = (stock2.df['close'].iloc[-1] - stock2.df['close'].iloc[0]) / stock2.df['close'].iloc[0]


print(pchange1, " ", pchange2)



dates = nyse.schedule(start_date=start_date, end_date=end_date)

print(stock1.df['close'].head())

# multiplyes BKLN close by 4
#BKLN.df['close'] = BKLN.df['close'] * 4

# Plots HYG
#plt.plot(dates, HYG.df['close'], label='HYG', color='blue')
#plt.plot(dates, BKLN.df['close'], label='BKLN', color='red')
#plt.show()

pval, result = test_for_cointegration(stock1.df['close'], stock2.df['close'])
print(pval)
print(result.summary())

print("Parameters")
print(result.params['close'])

U_t = stock1.df['close'] - result.params['close'] * stock2.df['close']

plt.plot(stock1.df['close'], label='GOOG', color='blue')
plt.plot(stock2.df['close'], label='GOOGL', color='red')
#plt.plot(U_t.diff(), label='residuals', color='red')
plt.grid()
plt.show()
