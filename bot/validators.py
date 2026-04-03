"""
Input validation layer.
Strictly validates payload values before they reach business logic.
"""
from bot.exceptions import ValidationError
from bot.constants import OrderType, OrderSide

def validate_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> None:
    """
    Validates order parameters.
    
    Raises:
        ValidationError: With descriptive user-friendly message.
    """
    if not symbol or not isinstance(symbol, str):
        raise ValidationError(f"Invalid symbol: expected non-empty string, got '{symbol}'")
        
    if side.upper() not in [e.value for e in OrderSide]:
        raise ValidationError(f"Invalid order side: expected {OrderSide.BUY.value} or {OrderSide.SELL.value}, got '{side}'")
        
    if order_type.upper() not in [e.value for e in OrderType]:
        raise ValidationError(f"Invalid order type: expected {OrderType.MARKET.value} or {OrderType.LIMIT.value}, got '{order_type}'")
        
    if quantity <= 0:
        raise ValidationError(f"Invalid quantity: expected value > 0, got {quantity}")
        
    if order_type.upper() == OrderType.LIMIT.value:
        if price is None or price <= 0:
            raise ValidationError(f"Invalid price: LIMIT orders require a strictly positive price, got {price}")
