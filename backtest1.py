import Support
import datetime



commission = 0.10
balance = 100000
# 20 years in past
start = datetime.datetime.strptime('2000-01-01', '%Y-%m-%d').date()
current = datetime.datetime.now().date()

# Get all the stocks
stocks = {}

