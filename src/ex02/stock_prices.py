import sys

def value(company: str):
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
    company = company.capitalize()
    if len(company.split())>1 or not company: return 
    if company not in COMPANIES: 
        sys.stdout.write("Unknown company\n")
        return
    sys.stdout.write(f'{STOCKS[COMPANIES[company]]}\n')

if __name__ == "__main__":
    value(sys.stdin.readline().strip())