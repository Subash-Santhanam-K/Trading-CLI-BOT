"""
Static constants for the trading bot.
Using enums and constants avoids magic strings and improves code maintainability.
"""
from enum import Enum

class OrderType(str, Enum):
    """Supported order types."""
    MARKET = "MARKET"
    LIMIT = "LIMIT"

class OrderSide(str, Enum):
    """Supported order sides."""
    BUY = "BUY"
    SELL = "SELL"

class OrderStatus(str, Enum):
    """Possible states of an order."""
    NEW = "NEW"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    FILLED = "FILLED"
    CANCELED = "CANCELED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"

# Default API Version
BINANCE_API_VERSION = "v1"
