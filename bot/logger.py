"""
Structured logging system.
Production-grade JSON logging outputting exclusively to file to maintain console cleanliness.
"""
import logging
import json
from datetime import datetime
from pathlib import Path

# Create logs directory
LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "bot.log"

_order_counter = 0
_current_order_group_id = None
_current_order_type_label = None

def _setup_logger(name: str) -> logging.Logger:
    """Sets up a core logger instance strictly for JSON file output."""
    logger = logging.getLogger(name)
    
    # Avoid duplicate handlers
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.DEBUG)
    
    # Raw JSON strings emitted cleanly without blanket newlines
    formatter = logging.Formatter("%(message)s")

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger

class TradingLogger:
    """Wrapper around standard logger to provide pure JSON structured logging capabilities."""
    
    def __init__(self, name: str):
        self._logger = _setup_logger(name)
        
    def _now(self) -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ----- BACKWARDS COMPATIBILITY METHODS -----
    
    def info(self, msg: str):
        payload = {"timestamp": self._now(), "level": "INFO", "event": "system_log", "message": msg}
        if _current_order_group_id:
            payload["order_group_id"] = _current_order_group_id
        self._logger.info(json.dumps(payload, indent=2))
        
    def debug(self, msg: str):
        payload = {"timestamp": self._now(), "level": "DEBUG", "event": "system_log", "message": msg}
        if _current_order_group_id:
            payload["order_group_id"] = _current_order_group_id
        self._logger.debug(json.dumps(payload, indent=2))
        
    def error(self, msg: str):
        payload = {"timestamp": self._now(), "level": "ERROR", "event": "system_error", "message": msg}
        if _current_order_group_id:
            payload["order_group_id"] = _current_order_group_id
        self._logger.error(json.dumps(payload, indent=2))
        
    def warning(self, msg: str):
        payload = {"timestamp": self._now(), "level": "WARNING", "event": "system_warning", "message": msg}
        if _current_order_group_id:
            payload["order_group_id"] = _current_order_group_id
        self._logger.warning(json.dumps(payload, indent=2))
        
    # Old implementations retained to gracefully bridge the gap if used externally
    def log_request(self, payload: dict):
        self.log_order_request(payload)
        
    def log_response(self, response: dict):
        self.log_order_response(response)

    # ----- PREMIUM JSON LOGGING SCHEMAS -----
    
    def log_order_start(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Initializes tracking group IDs and constructs START log."""
        global _order_counter, _current_order_group_id, _current_order_type_label
        _order_counter += 1
        _current_order_group_id = f"ORDER_{_order_counter:03d}"
        _current_order_type_label = str(order_type).upper() if order_type else "UNKNOWN"
        
        log_entry = {
            "timestamp": self._now(),
            "level": "INFO",
            "event": "order_start",
            "order_group_id": _current_order_group_id,
            "order_phase": "START",
            "order_type_label": _current_order_type_label,
            "symbol": symbol.upper() if symbol else None,
            "side": side.upper() if side else None
        }
        self._logger.info(json.dumps(log_entry, indent=2))
        
    def log_order_request(self, payload: dict):
        """Standardized JSON log mappings returning grouped valid structures."""
        log_entry = {
            "timestamp": self._now(),
            "level": "INFO",
            "event": "order_request",
            "order_group_id": _current_order_group_id,
            "order_phase": "REQUEST",
            "order_type_label": _current_order_type_label,
            "symbol": payload.get("symbol"),
            "side": payload.get("side"),
            "type": payload.get("type", payload.get("order_type")),  # Adapts dynamically to payload type key format
            "quantity": float(payload.get("quantity")) if payload.get("quantity") is not None else None,
            "price": float(payload.get("price")) if payload.get("price") is not None else None
        }
        self._logger.info(json.dumps(log_entry, indent=2))
        
    def log_order_response(self, response: dict):
        """Standardized JSON log_response mappings returning valid structures."""
        # Convert executedQty safely ensuring floats map cleanly per spec.
        qty = response.get("executedQty", response.get("quantity"))
        executed_qty = float(qty) if qty is not None else None
        
        log_entry = {
            "timestamp": self._now(),
            "level": "INFO",
            "event": "order_response",
            "order_group_id": _current_order_group_id,
            "order_phase": "RESPONSE",
            "order_type_label": _current_order_type_label,
            "orderId": response.get("orderId", response.get("id")),
            "status": response.get("status"),
            "executedQty": executed_qty,
            "avgPrice": response.get("avgPrice", response.get("price", "market_price"))
        }
        self._logger.info(json.dumps(log_entry, indent=2))

    def log_order_complete(self, response: dict, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Summarizes transaction securely terminating the logic string with an empty trailing space block line."""
        qty = response.get("executedQty", response.get("quantity"))
        executed_qty = float(qty) if qty is not None else None
        
        log_entry = {
            "timestamp": self._now(),
            "level": "INFO",
            "event": "order_complete",
            "order_group_id": _current_order_group_id,
            "order_phase": "END",
            "order_type_label": _current_order_type_label,
            "summary": {
                "symbol": symbol.upper() if symbol else None,
                "side": side.upper() if side else None,
                "type": order_type.upper() if order_type else None,
                "status": response.get("status"),
                "executedQty": executed_qty,
                "avgPrice": response.get("avgPrice", response.get("price", "market_price"))
            }
        }
        self._logger.info(json.dumps(log_entry, indent=2) + "\n")
        
    def log_error(self, error_message):
        """Standardized error tracking outputting clean validation logic."""
        msg = str(getattr(error_message, 'message', error_message))
        
        event_type = "error"
        if "validation" in error_message.__class__.__name__.lower() or "must be" in msg.lower():
            event_type = "validation_error"
            
        log_entry = {
            "timestamp": self._now(),
            "level": "ERROR",
            "event": event_type,
            "order_group_id": _current_order_group_id,
            "order_phase": "END", # Logical terminator equivalent to order completion explicitly breaking block spaces iteratively.
            "message": msg
        }
        self._logger.error(json.dumps(log_entry, indent=2) + "\n")

def get_logger(name: str) -> TradingLogger:
    return TradingLogger(name)
