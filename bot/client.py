"""
Binance API abstraction layer.
Handles HTTP/REST requests and connection mocking.
No business logic or validation should reside here.
"""
import requests
from typing import Dict, Any
from bot.logger import get_logger
from config import Config
from bot.exceptions import APIError, NetworkError

logger = get_logger(__name__)

class BinanceClient:
    """HTTP client for interacting with Binance API."""

    def __init__(self):
        self.api_key = Config.BINANCE_API_KEY
        self.base_url = Config.BINANCE_BASE_URL
        self.use_mock = Config.USE_MOCK

    def place_order(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Executes an order placement against Binance.
        """
        logger.log_request(payload)
        
        if self.use_mock:
            response = self._mock_response(payload)
            logger.log_response(response)
            return response
            
        return self._real_place_order(payload)

    def _mock_response(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Generates a mock reliable response."""
        import random
        return {
            "orderId": str(random.randint(100000, 999999)),
            "status": "FILLED",
            "executedQty": payload.get("quantity"),
            "avgPrice": payload.get("price", "market_price")
        }

    def _real_place_order(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Performs actual POST request to Binance."""
        endpoint = f"{self.base_url}/fapi/v1/order"
        headers = {
            "X-MBX-APIKEY": self.api_key or ""
        }
        
        # NOTE: Signature injection is omitted temporarily per spec
        
        try:
            response = requests.post(endpoint, data=payload, headers=headers, timeout=10)
        except requests.exceptions.RequestException as e:
            # Network-level failure (DNS, Timeout, Connection Refused)
            raise NetworkError(f"Failed to reach Binance: {str(e)}")
            
        try:
            response_data = response.json()
        except ValueError:
            raise APIError("Binance responded with invalid JSON.")
            
        if response.status_code != 200:
            msg = response_data.get('msg', 'Unknown API Error')
            code = response_data.get('code', 'N/A')
            raise APIError(f"Binance API rejected request: [{code}] {msg}")
            
        logger.log_response(response_data)
        return response_data
