import sys

def ticker_symbols(ticker):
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
    ticker = ticker.upper()
    if len(ticker.split())>1 or not ticker: return 
    if ticker not in STOCKS: 
        sys.stdout.write("i dont konw this ticker\n")
        return
    sys.stdout.write(f'{[key for key, val in COMPANIES.items() if val==ticker][0]} {STOCKS[ticker]}\n')

if __name__ == "__main__":
    ticker_symbols(sys.stdin.readline().strip())