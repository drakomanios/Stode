import yfinance as yf

start_date = '1990-01-01'
end_date = '2024-08-1'

ticker = 'AMZN'

data = yf.download(ticker, start_date, end_date, group_by=ticker, auto_adjust=False)[ticker]

data.tail()