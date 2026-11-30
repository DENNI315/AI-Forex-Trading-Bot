from datetime import datetime


def validate_market_data(data):
    required = ["symbol", "price", "time"]

    for field in required:
        if field not in data:
            return False

    if data["price"] <= 0:
        return False

    return True


def prepare_market_data(symbol, price, timeframe):
    data = {
        "symbol": symbol,
        "price": price,
        "timeframe": timeframe,
        "time": datetime.utcnow().isoformat()
    }

    if validate_market_data(data):
        return data

    return None


def display_market_data(data):
    if data is None:
        print("Invalid market data.")
        return

    print("Symbol:", data["symbol"])
    print("Price:", data["price"])
    print("Timeframe:", data["timeframe"])
    print("Time:", data["time"])
