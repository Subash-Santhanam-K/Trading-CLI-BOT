"""
Custom exceptions for the trading bot.
Ensures clean error flows and precise exception catching.
"""

class TradingBotException(Exception):
    """Base exception for all trading bot errors."""
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

class ValidationError(TradingBotException):
    """Raised when request inputs fail validation. User-friendly."""
    pass

class APIError(TradingBotException):
    """Raised when Binance API responds with an error. Technical."""
    pass

class NetworkError(TradingBotException):
    """Raised when there's a communication error with the exchange. Retryable."""
    pass
