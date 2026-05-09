import yfinance as yf


def load_stock_data(ticker, start_date, end_date):

    df = yf.download(
        ticker,
        start=start_date,
        end=end_date
    )

    df.dropna(inplace=True)

    return df