import requests
import questionary

PRICE_API_URL = "https://builder.ostium.io/v1/prices"

MARKETS = {
    "gold": {
        "name": "Gold",
        "category": "Commodity",
        "from": "XAU",
        "to": "USD",
        "description": "Gold is a precious metal often used as a store of value.",
    },
    "silver": {
        "name": "Silver",
        "category": "Commodity",
        "from": "XAG",
        "to": "USD",
        "description": "Silver is a precious metal used in jewelry, industry, and trading.",
    },
    "bitcoin": {
        "name": "Bitcoin",
        "category": "Crypto",
        "from": "BTC",
        "to": "USD",
        "description": "Bitcoin is the largest cryptocurrency and is traded globally.",
    },
    "ethereum": {
        "name": "Ethereum",
        "category": "Crypto",
        "from": "ETH",
        "to": "USD",
        "description": "Ethereum is a blockchain network used for smart contracts and apps.",
    },
    "tesla": {
        "name": "Tesla",
        "category": "Stock",
        "from": "TSLA",
        "to": "USD",
        "description": "Tesla is an electric vehicle and energy company.",
    },
    "apple": {
        "name": "Apple",
        "category": "Stock",
        "from": "AAPL",
        "to": "USD",
        "description": "Apple is a technology company known for the iPhone, Mac, and services.",
    },
    "s&p 500": {
        "name": "S&P 500",
        "category": "Index",
        "from": "SPX",
        "to": "USD",
        "description": "The S&P 500 tracks 500 large U.S. companies.",
    },
    "nasdaq": {
        "name": "NASDAQ",
        "category": "Index",
        "from": "NDX",
        "to": "USD",
        "description": "NASDAQ tracks many major technology-focused companies.",
    },
    "eur/usd": {
        "name": "EUR/USD",
        "category": "Forex",
        "from": "EUR",
        "to": "USD",
        "description": "EUR/USD is the exchange rate between the euro and the U.S. dollar.",
    },
    "nvidia": {
        "name": "NVIDIA",
        "category": "Stock",
        "from": "NVDA",
        "to": "USD",
        "description": "NVIDIA is a technology company known for GPUs and AI chips.",
    },
}


def get_live_price(from_symbol, to_symbol):
    response = requests.get(PRICE_API_URL)
    data = response.json()

    for price in data["prices"]:
        if price["from"] == from_symbol and price["to"] == to_symbol:
            return price

    return None


def show_market(market):
    market_data = MARKETS.get(market)

    if market_data is None:
        print("Market not found.")
        return

    price = get_live_price(market_data["from"], market_data["to"])

    if price is None:
        print("Could not find live price for this market.")
        return

    print(f"Market: {market_data['name']}")
    print(f"Category: {market_data['category']}")
    print()
    print(f"Description: {market_data['description']}")
    print()
    print(f"Pair: {price['pair']}")
    print(f"Price: ${price['mid']}")
    print(f"Bid: ${price['bid']}")
    print(f"Ask: ${price['ask']}")
    print(f"Market Open: {price['isMarketOpen']}")


def get_market_input():
    market = input("Enter a market: ").strip().lower()

    if market == "":
        print("Please enter a valid market.")
    else:
        show_market(market)


def view_all_markets():
    print("\nAvailable Markets")
    print("-----------------")

    categories = {}

    for market in MARKETS.values():
        category = market["category"]

        if category not in categories:
            categories[category] = []

        categories[category].append(market["name"])

    for category, markets in categories.items():
        print(f"\n{category}s")
        for market in markets:
            print(f" - {market}")

def search_by_category():
    categories = []

    for market in MARKETS.values():
        category = market["category"]

        if category not in categories:
            categories.append(category)

    chosen_category = questionary.select(
        "Choose a category:",
        choices=categories,
    ).ask()

    print()

    print(f"\n{chosen_category} Markets")
    print("-" * (len(chosen_category) + 8))

    for market in MARKETS.values():
        if market["category"] == chosen_category:
            print(f"• {market['name']}")
            print(f"  {market['description']}")
            print()