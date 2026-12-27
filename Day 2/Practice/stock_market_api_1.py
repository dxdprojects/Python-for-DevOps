import requests

API_KEY = "57ZJQ9FRZTIQOKCO"
api_url = "https://www.alphavantage.co/"
symbol = input("Enter the company symbol ")


def get_stock_market_data(symbol):
    query = f"query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"
    response = requests.get(url=api_url+query)
    for key, value in response.json().items():
        if key == "Meta Data":
            print(key, value)

get_stock_market_data(symbol)
