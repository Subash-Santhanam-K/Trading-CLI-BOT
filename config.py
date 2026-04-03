"""
Global Configuration variables.
Centralizes configs like base URLs and environment variables.
"""
import os
from dotenv import load_dotenv

# Load env vars primarily from .env file
load_dotenv()

class Config:
    """Global configuration settings for the trading bot."""
    
    BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
    BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")
    
    # Testnet base URL. For production, switch to https://fapi.binance.com
    BINANCE_BASE_URL = os.getenv("BINANCE_BASE_URL", "https://testnet.binancefuture.com")
    
    # Mock mode flag
    USE_MOCK = os.getenv("USE_MOCK", "True").lower() in ("true", "1", "yes")

# Optional: Validate config early
if not Config.BINANCE_API_KEY or not Config.BINANCE_API_SECRET:
    print("WARNING: BINANCE_API_KEY or BINANCE_API_SECRET is missing. Running API in mock mode is recommended.")

if not Config.BINANCE_BASE_URL:
    Config.BINANCE_BASE_URL = "https://testnet.binancefuture.com"
