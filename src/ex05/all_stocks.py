import sys

def all_stocks():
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

    arg = sys.argv[1]
    if ",," in arg.replace(" ", ""):
        return
    expressions = arg.split(',')
    for expr in expressions:
        clean_expr = expr.strip()
        if not clean_expr:
            return
        expr_cap = clean_expr.capitalize() 
        expr_up = clean_expr.upper()       
        if expr_up in STOCKS:
            company_name = ""
            for name, ticker in COMPANIES.items():
                if ticker == expr_up:
                    company_name = name
                    break
            print(f"{expr_up} is a ticker symbol for {company_name}")
        elif expr_cap in COMPANIES:
            ticker = COMPANIES[expr_cap]
            price = STOCKS[ticker]
            print(f"{expr_cap} stock price is {price}")
        else:
            print(f"{clean_expr} is an unknown company or an unknown ticker symbol")

if __name__ == '__main__':
    all_stocks()
        