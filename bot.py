import json
from ai_connector import ask_grok, ask_claude
from risk_manager import check_trade_risk


def load_config():
    with open("config.json", "r") as file:
        return json.load(file)


def analyze_market():
    config = load_config()

    market_data = (
        "Symbol: XAUUSD\n"
        "Timeframe: M5\n"
        "No live market data supplied.\n"
        "Do not invent prices or indicators."
    )

    prompt = (
        "Analyze the supplied information for Forex trading. "
        "If live data is missing, return WAIT. "
        "Return BUY, SELL or WAIT, with a short reason.\n\n"
        + market_data
    )

    grok_result = ask_grok(prompt)
    claude_result = ask_claude(prompt)

    print("Grok:", grok_result)
    print("Claude:", claude_result)

    return config


def main():
    config = load_config()

    print("AI Forex Bot")
    print("Demo mode:", config["demo_mode"])
    print("Automated execution is DISABLED.")

    analyze_market()


if __name__ == "__main__":
    main()
