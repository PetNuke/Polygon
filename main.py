import pandas_market_calendars as mcal
import datetime
from polygon import RESTClient
import Support as my_stuff

api_key = ""

position = {"entry_price" : "N/A", "date_of_entry": "N/A"}
ticker = "AAPL"
balance = 1000
shares = 0
commission = 0.10

client = RESTClient(api_key)

# Strategy is buy if the stock hits the 200 day moving average and sell at 10% profit
def buy_signal(index, row, ticker):
    condition = row['close'] < row['sma']

    if condition:
        return row['close']
    else:
        return False

def buy(time, ticker, price):
    global balance
    global shares
    global position
    global commission

    to_buy = balance // price
    balance = balance - (to_buy * price + commission)
    shares = shares + to_buy
    position['entry_price'] = price
    position['date_of_entry'] = time
    print(f"[{row['timestamp']}] Bought {to_buy} shares of {ticker} at {price}, balance is {balance}")


def sell_signal(index, row, ticker):
    condition = row['close'] > row['sma']

    return condition

def sell(index, row, ticker):
    global balance
    global shares
    global position
    global commission

    price = row['close']

    temp_shares = shares

    balance = balance + (shares * price - commission)
    shares = 0
    position['entry_price'] = "N/A"
    position['date_of_entry'] = "N/A"

    print(f"[{row['timestamp']}] Sold {temp_shares} shares of {ticker} at {price}, balance is {balance}")


# Create a calendar
nyse = mcal.get_calendar('NYSE')

start_date = datetime.datetime.strptime('2015-03-05', '%Y-%m-%d').date()
end_date = datetime.datetime.today().strftime('%Y-%m-%d')

print(start_date, end_date)

APPL = my_stuff.Stock("AAPL", start_date, end_date)


for index, row in APPL.df.iterrows():
    if shares == 0:
        price = buy_signal(index, row, ticker)
        if price:
            buy(row['timestamp'], ticker, price)
        else:
            print(f"[{row['timestamp']}] No buy signal")
    else:
        if sell_signal(index, row, ticker):
            sell(index, row, ticker)
        else:
            print(f"[{row['timestamp']}] No sell signal")


if shares > 0:
    end_row = APPL.df.iloc[-1]

    sell(-1, end_row, ticker)


print(f"Balance: {balance}")

