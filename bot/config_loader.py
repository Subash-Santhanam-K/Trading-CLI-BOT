"""
Configuration and secrets loader.
Loads variables from the environment and .env files safely.
"""
import os
from typing import Optional
from dotenv import load_dotenv

# Load env vars primarily from .env file
load_dotenv()

class EnvConfig:
    """Class to safely extract environment variables with defaults or raise errors."""
    
    @staticmethod
    def get(key: str, default: Optional[str] = None, required: bool = False) -> str:
        """
        Retrieves an environment variable.
        
        Args:
            key: Target environment variable key.
            default: Default value if not found.
            required: If True, raises an error if the var is missing.
            
        Returns:
            The value of the environment variable.
            
        Raises:
            SystemExit: To fail gracefully if a critical environment variable is missing.
        """
        value = os.getenv(key, default)
        if required and not value:
            print(f"CRITICAL ERROR: Required environment variable '{key}' is missing. Please check your .env file.")
            exit(1)
        return value or ""
