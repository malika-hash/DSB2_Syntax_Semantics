import sys

def stock_prices():
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    if len(sys.argv) != 2:
        return
    query = sys.argv[1].capitalize()

    if query in COMPANIES:
        ticker = COMPANIES[query]
        price = STOCKS[ticker]
        print(price)
    else:
        print("Unknown company")

if __name__ == '__main__':
    stock_prices()