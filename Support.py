import pandas_market_calendars as mcal
import datetime
from polygon import RESTClient
import pandas as pd
import mplfinance as mpf

def get_days_before(date, days=1):
    if type(date) == str:
        date = datetime.datetime.strptime(date, '%Y-%m-%d').date()


    nyse = mcal.get_calendar('NYSE')

    schedule = nyse.schedule(start_date=date.replace(year=date.year - 1),
                             end_date=date)

    # Filter the schedule to get only the trading days before the target date
    previous_trading_days = schedule.index.to_pydatetime()
    previous_trading_days = [dt.date() for dt in previous_trading_days if dt.date() < date]

    # Get the last trading day before the target date
    last_trading_day = previous_trading_days[-days]

    return last_trading_day

class Stock:
    def __init__(self, ticker, start_date, end_date, api_key=""):
        # start and end dates need to be dates
        # should add hendling for YYYY-MM-DD 00:00:00
        self.ticker = ticker
        self.client = RESTClient(api_key)
        self.start_date = start_date
        self.end_date = end_date



        nyse = mcal.get_calendar('NYSE')
        self.days = nyse.schedule(start_date=self.start_date, end_date=self.end_date)

        self.grabber(len(self.days['market_open']))

        columns = ['timestamp', 'open', 'high', 'low', 'close', 'volume', 'sma']
        timestamp = [pd.to_datetime(day) for day in self.days['market_open']]
        open = [x.open for x in self.aggs]
        high = [x.high for x in self.aggs]
        low = [x.low for x in self.aggs]
        close = [x.close for x in self.aggs]
        volume = [x.volume for x in self.aggs]
        sma = [x.value for x in self.sma.values]

        self.df = pd.DataFrame(list(zip(timestamp, open, high, low, close, volume, sma)), columns=columns)
        print("successfully imported data:\n", self.df.head())


    def grabber(self, number):
        if number > 5000:
            raise Exception("Too many requests for get_sma")
        self.aggs = self.client.get_aggs(ticker=self.ticker, multiplier=1, timespan="day", from_=self.start_date, to=self.end_date)
        self.sma = self.client.get_sma(ticker=self.ticker, window=200, timestamp_gte=self.start_date, timestamp_lte=self.end_date, limit=number)

    def visualize(self):
        temp_df = self.df.set_index('timestamp', drop=True)
        mpf.plot(temp_df, type='line', mav=(3), volume=True, show_nontrading=True, style='yahoo', addplot=temp_df['sma'])

    def getData(self):
        return self.df




class Market:
    def __init__(self, start_date, end_date=datetime.datetime.now(),api_key=""):
        if (type(start_date) == str):
            start_date = datetime.datetime.strptime(start_date, '%Y-%m-%d').date()

        if (type(end_date) == str):
            end_date = datetime.datetime.strptime(end_date, '%Y-%m-%d').date()

        self.client = RESTClient(api_key)
        self.grab_tickers()
        self.data = {}

        count = 0
        for ticker in self.tickers:
            self.data[ticker.ticker] = Stock(ticker.ticker, start_date, end_date)
            print(count)
            count += 1

        print(self.data['AAPL'].df)


    def grab_tickers(self):
        self.tickers = []
        for t in self.client.list_tickers(market="stocks", type="CS", active=True, limit=1000):
            if t.currency_name == 'usd' and t.market == 'stocks':
                self.tickers.append(t)


#test = Market('2020-01-01')

#APPL = Stock("AAPL", "2023-01-05", datetime.datetime.today().strftime('%Y-%m-%d'))
#APPL.visualize()