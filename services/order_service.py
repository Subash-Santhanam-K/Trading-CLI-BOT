"""
Service layer orchestrating the CLI interface and core trading logic.
Ensures zero business logic bleeds into the UI.
"""
from typing import Dict, Any
from bot.orders import place_order
from bot.exceptions import ValidationError, APIError, NetworkError
from bot.logger import get_logger

logger = get_logger(__name__)

def execute_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> Dict[str, Any]:
    """
    Acts as the entry bridge for external interfaces (CLI, Webhook, API).
    Traps and formats errors appropriately.
    """
    logger.log_order_start(symbol, side, order_type, quantity, price)
    
    try:
        response = place_order(symbol, side, order_type, quantity, price)
        logger.log_order_complete(response, symbol, side, order_type, quantity, price)
        return response
        
    except ValidationError as e:
        logger.log_error(e)
        raise
        
    except APIError as e:
        logger.log_error(e)
        raise
        
    except NetworkError as e:
        logger.log_error(e)
        raise
        
    except Exception as e:
        logger.log_error(e)
        raise
