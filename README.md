# Nad.fun Ticker-Based Token Monitor

A Python project that monitors newly deployed tokens on Nad.fun (Monad blockchain) and automatically buys only those with specific ticker symbols you specify. Unlike the basic monitor, this enhanced version fetches token metadata (name, symbol, decimals, total supply) and filters by ticker symbols.

## Features

- 🎯 **Ticker-based filtering** - Only buy tokens with specific ticker symbols
- 📊 **Metadata fetching** - Get token name, symbol, decimals, and total supply
- 🔍 **Real-time monitoring** - Zero-delay detection of new token launches
- ⚡ **Ultra-fast buying** - Instant auto-buy for matching tickers
- 🔄 **Case insensitive** - Ticker matching works regardless of case
- 🛠️ **Easy configuration** - Simple setup with configurable parameters

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd nadfun-instanttickerbuy
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your settings:**
   - Edit `ticker_monitor.py` to set your private key and target tickers
   - Or edit `config.py` for additional configuration options
   - Or use command line arguments to specify tickers when running

## Configuration

### Edit ticker_monitor.py
```python
# Trading Configuration
PRIVATE_KEY = "YOUR_PRIVATE_KEY_HERE"  # Replace with your private key
BUY_AMOUNT_MON = 10  # Amount in MON to buy per token
SLIPPAGE_PERCENT = 100   # Slippage tolerance (100%)

# Ticker Configuration - Add your desired tickers here (case insensitive)
TARGET_TICKERS = ["CRUXFUL"]  # Add more tickers: ["CRUXFUL", "BTC", "DOGE"]
```

### Or edit config.py
```python
# Trading Configuration
PRIVATE_KEY = "YOUR_PRIVATE_KEY_HERE"  # Replace with your private key
BUY_AMOUNT_MON = 10  # Amount in MON to buy per token
SLIPPAGE_PERCENT = 100   # Slippage tolerance (100%)

# Default Target Tickers (case insensitive)
DEFAULT_TARGET_TICKERS = [
    "CRUXFUL",
    # Add more tickers here...
]
```

## Usage

### Real-time Monitoring

**With default tickers (from ticker_monitor.py):**
```bash
python ticker_monitor.py
```

**With custom tickers:**
```bash
python ticker_monitor.py BTC CHOG DOGE SHIB
```

The script will automatically use the tickers defined in `TARGET_TICKERS` in `ticker_monitor.py` if no command line arguments are provided.

## Examples

### Example 1: Monitor for BTC and CHOG tokens
```bash
python ticker_monitor.py BTC CHOG
```

**Output:**
```
🎯 Starting monitor for tickers: BTC, CHOG
⚡ Ticker-based trading enabled - buying 10 MON for matching tickers
🎯 Monitoring for tickers: BTC, CHOG
🎯 TICKER-BASED Real-time Token Monitor
🚀 Zero delay detection with metadata fetching
🎯 Target tickers: BTC, CHOG
💰 Auto-buy: 10 MON per matching token (30% slippage)
Press Ctrl+C to stop
================================================================================

🚀 NEW TOKEN DETECTED: 0x1234567890abcdef1234567890abcdef12345678
   Block: 1234567 | Creator: 0xabcdef...
   📊 Fetching token metadata...
   📝 Name: Bitcoin Token
   🏷️  Symbol: BTC
   🔢 Decimals: 18
   💰 Total Supply: 1,000,000.00
   🎯 TICKER MATCH! 'BTC' found in target list
🚀 ULTRA-FAST BUY: 10 MON → BTC (0x1234567890abcdef1234567890abcdef12345678)
⚡ Transaction sent: 0x98765432...
🎯 Buy order submitted successfully!
🌐 Track: https://explorer.monad.net/tx/0x9876543210fedcba9876543210fedcba9876543210
```

### Example 2: Monitor with default tickers
```bash
python ticker_monitor.py
```

This will use the tickers defined in `TARGET_TICKERS` in `ticker_monitor.py` (default: `["CRUXFUL"]`).

## How It Works

1. **Event Detection**: Listens to `CurveCreate` events from the Nad.fun Curve contract
2. **Metadata Fetching**: For each new token, fetches metadata (name, symbol, decimals, total supply)
3. **Ticker Filtering**: Checks if the token symbol matches any target ticker (case insensitive)
4. **Auto-Buy**: If ticker matches, immediately executes a buy transaction
5. **Transaction Tracking**: Monitors transaction status in the background

### Event Structure
The monitor listens for `CurveCreate` events with this structure:
```solidity
event CurveCreate(
    address indexed creator,
    address indexed token, 
    address indexed pool,
    string name,
    string symbol,
    string tokenURI,
    uint256 virtualMon,
    uint256 virtualToken,
    uint256 targetTokenAmount
)
```

## Configuration Options

| Setting | Default | Description |
|---------|---------|-------------|
| `PRIVATE_KEY` | `"YOUR_PRIVATE_KEY_HERE"` | Your wallet private key |
| `BUY_AMOUNT_MON` | `10` | MON amount to buy per token |
| `SLIPPAGE_PERCENT` | `100` | Slippage tolerance (%) |
| `TARGET_TICKERS` | `["CRUXFUL"]` | List of ticker symbols to monitor (case insensitive) |
| `METADATA_TIMEOUT` | `10` | Timeout for metadata fetching (seconds) |
| `TRANSACTION_TIMEOUT` | `30` | Timeout for transaction confirmation (seconds) |

## Safety Features

- **Case insensitive matching**: "btc", "BTC", "Btc" all match "BTC"
- **Error handling**: Graceful handling of metadata fetch failures
- **Transaction timeouts**: Prevents hanging on failed transactions
- **Duplicate prevention**: Tracks known tokens to avoid re-processing

## Troubleshooting

### Common Issues

1. **Import errors**
   ```bash
   pip install -r requirements.txt
   ```

2. **Private key not set**
   - Edit `ticker_monitor.py` and set your `PRIVATE_KEY` (line 17)
   - Or edit `config.py` if you plan to use it

3. **No tokens found**
   - Check if there's recent activity on the network
   - Verify RPC endpoint is accessible
   - Make sure you're monitoring the correct tickers

4. **Metadata fetch failures**
   - Some tokens may have non-standard implementations
   - Check network connectivity
   - Increase `METADATA_TIMEOUT` in config

### Network Information

- **Chain**: Monad Testnet
- **Chain ID**: 10143
- **Block Explorer**: https://explorer.monad.net
- **Curve Contract**: `0x52D34d8536350Cd997bCBD0b9E9d722452f341F5`

## Contributing

Feel free to submit issues and enhancement requests!

## License

MIT License - see LICENSE file for details.
