from ai_analysis import combine_decisions
from risk_manager import check_trade_risk


def test_ai_agreement():
    assert combine_decisions("BUY", "BUY") == "BUY"
    assert combine_decisions("SELL", "SELL") == "SELL"


def test_ai_disagreement():
    assert combine_decisions("BUY", "SELL") == "WAIT"
    assert combine_decisions("BUY", "WAIT") == "WAIT"


def test_risk_limit():
    config = {
        "risk_per_trade": 0.5,
        "max_daily_loss": 2.0,
        "max_trades_per_day": 3
    }

    allowed, _ = check_trade_risk(config, 2.0, 0)
    assert allowed is False

    allowed, _ = check_trade_risk(config, 0, 3)
    assert allowed is False
