"""
Utility and helper functions.
Implements precision handlers utilizing `decimal.Decimal`.
"""
from decimal import Decimal, ROUND_DOWN, InvalidOperation
from bot.exceptions import ValidationError

def safe_float(value: any) -> float:
    """
    Safely parses a value to a float.
    
    Raises:
        ValidationError: If value cannot be parsed to a float safely.
    """
    try:
        if value is None:
            return 0.0
        return float(value)
    except (ValueError, TypeError):
        raise ValidationError(f"Cannot parse '{value}' as float.")

def format_price(price: float, tick_size_precision: int = 2) -> str:
    """
    Formats the price to match an exchange's tick size safely.
    """
    try:
        quantizer = Decimal(f"1e-{tick_size_precision}")
        return str(Decimal(str(price)).quantize(quantizer, rounding=ROUND_DOWN))
    except InvalidOperation:
        raise ValidationError(f"Failed to cleanly format price: {price}")

def format_quantity(quantity: float, step_size_precision: int = 3) -> str:
    """
    Formats the quantity to match an exchange's step size safely.
    """
    try:
        quantizer = Decimal(f"1e-{step_size_precision}")
        return str(Decimal(str(quantity)).quantize(quantizer, rounding=ROUND_DOWN))
    except InvalidOperation:
        raise ValidationError(f"Failed to cleanly format quantity: {quantity}")
