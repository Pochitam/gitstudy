import sys


def all_stocks():
    companies = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    stocks = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }

    if len(sys.argv) != 2:
        return
    exprs = [e.strip() for e in sys.argv[1].split(',')]
    if not all(exprs):
        return

    for e in exprs:
        ticker, name = e.upper(), e.capitalize()
        if ticker in stocks:
            company = next(k for k, v in companies.items() if v == ticker)
            print(f'{ticker} is a ticker symbol for {company}')
        elif name in companies:
            print(f'{name} stock price is {stocks[companies[name]]}')
        else:
            print(f'{name} is an unknown company or an unknown ticker symbol')


if __name__ == '__main__':
    all_stocks()