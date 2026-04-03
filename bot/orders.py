"""
Order execution logic layer.
Builds complex payloads and communicates with the underlying API client.
"""
from typing import Dict, Any
from bot.client import BinanceClient
from bot.validators import validate_order
from bot.utils import format_price, format_quantity, safe_float

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> Dict[str, Any]:
    """
    Executes a market or limit order.
    
    1. Runs strict validation.
    2. Formats floats securely via utils.
    3. Builds payload cleanly.
    4. Submits request via BinanceClient.
    """
    # 1. Validation
    validate_order(symbol, side, order_type, quantity, price)
    
    # 2. Extract and format fields defensively
    q_fmt = format_quantity(safe_float(quantity))
    
    # 3. Build payload cleanly
    payload = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": q_fmt
    }
    
    if order_type.upper() == "LIMIT":
        payload["price"] = format_price(safe_float(price))
        payload["timeInForce"] = "GTC" # Required for limits typically
        
    # 4. Dispatch using API client
    client = BinanceClient()
    return client.place_order(payload)
