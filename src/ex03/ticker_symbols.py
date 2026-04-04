import sys

def ticker_symbols():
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
    query_ticker = sys.argv[1].upper()

    found_company = None
    for name, ticker in COMPANIES.items():
        if ticker == query_ticker:
            found_company = name
            break

    if found_company:
        price = STOCKS[query_ticker]
        print(f"{found_company} {price}")
    else:
        print("Unknown ticker")

if __name__ == '__main__':
    ticker_symbols()