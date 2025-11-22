#!/usr/bin/env python3
"""
Configuration file for Ticker-Based Token Monitor
"""

# Network Configuration
WS_URL = "wss://testnet-rpc.monad.xyz"
RPC_URL = "https://testnet-rpc.monad.xyz"

# Trading Configuration
PRIVATE_KEY = "YOUR_PRIVATE_KEY_HERE"  # Replace with your private key
BUY_AMOUNT_MON = 10  # Amount in MON to buy per token
SLIPPAGE_PERCENT = 100   # Slippage tolerance (30%)

# Default Target Tickers (case insensitive)
# Add your desired ticker symbols here
DEFAULT_TARGET_TICKERS = [
    "CRUXFUL",
]

# Advanced Configuration
MAX_RETRIES = 3  # Maximum retries for metadata fetching
METADATA_TIMEOUT = 10  # Timeout for metadata fetching in seconds
TRANSACTION_TIMEOUT = 30  # Timeout for transaction confirmation in seconds

# Logging Configuration
ENABLE_DEBUG_LOGGING = False  # Set to True for detailed logging
LOG_ALL_TOKENS = True  # Log all detected tokens, not just matching ones
