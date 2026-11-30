import os


def analyze_with_grok(market_data):
    """
    Future connection to Grok API.
    """
    return "WAIT"


def analyze_with_claude(market_data):
    """
    Future connection to Claude API.
    """
    return "WAIT"


def combine_decisions(grok_signal, claude_signal):
    """
    Both AI systems must agree.
    Otherwise, do not trade.
    """
    if grok_signal == claude_signal:
        if grok_signal in ("BUY", "SELL"):
            return grok_signal

    return "WAIT"


def get_final_signal(market_data):
    grok = analyze_with_grok(market_data)
    claude = analyze_with_claude(market_data)

    return combine_decisions(grok, claude)
