"""
Tests for input validation to catch edge cases early.
Ensures we don't send garbage to the Binance API.
"""
import pytest
from bot.validators import validate_order
from bot.exceptions import ValidationError

def test_validate_valid_market_order():
    """Should run fine without throwing exceptions."""
    validate_order("BTCUSDT", "BUY", "MARKET", 0.5)

def test_validate_negative_quantity_raises_error():
    """Should validate quantity bounds."""
    with pytest.raises(ValidationError):
        validate_order("BTCUSDT", "SELL", "MARKET", -1)

def test_validate_limit_order_missing_price_raises_error():
    """Should enforce price usage on LIMIT orders."""
    with pytest.raises(ValidationError):
        validate_order("BTCUSDT", "BUY", "LIMIT", 1.0, price=None)
