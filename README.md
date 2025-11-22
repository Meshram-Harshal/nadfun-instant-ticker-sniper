# Nad.fun Ticker-Based Token Monitor

A Python project that monitors newly deployed tokens on Nad.fun (Monad blockchain) and automatically buys only those with specific ticker symbols you specify. Unlike the basic monitor, this enhanced version fetches token metadata (name, symbol, decimals, total supply) and filters by ticker symbols.

## Features

- 🎯 **Ticker-based filtering** - Only buy tokens with specific ticker symbols
- 📊 **Metadata fetching** - Get token name, symbol, decimals, and total supply
- 🔍 **Real-time monitoring** - Zero-delay detection of new token launches
- ⚡ **Ultra-fast buying** - Instant auto-buy for matching tickers
- 🔄 **Case insensitive** - Ticker matching works regardless of case
- 📈 **Quick scanning** - Scan recent blocks for missed opportunities
- 🛠️ **Easy configuration** - Simple setup with configurable parameters

## Installation

1. **Navigate to the project directory:**
   ```bash
   cd nadfun-instanttickerbuy
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your settings:**
   - Edit `config.py` to set your private key and target tickers
   - Or use command line arguments to specify tickers

## Configuration

### Edit config.py
```python
# Trading Configuration
PRIVATE_KEY = "your_private_key_here"  # Replace with your private key
BUY_AMOUNT_MON = 0.01  # Amount in MON to buy per token
SLIPPAGE_PERCENT = 30   # Slippage tolerance (30%)

# Default Target Tickers (case insensitive)
DEFAULT_TARGET_TICKERS = [
    "BTC",      # Bitcoin
    "CHOG",     # Your custom ticker
    "DOGE",     # Dogecoin
    "SHIB",     # Shiba Inu
    "PEPE",     # Pepe
    # Add more tickers here...
]
```

## Usage

### Method 1: Easy Execution (Recommended)

#### Windows
```bash
run.bat
```

#### Linux/Mac
```bash
chmod +x run.sh
./run.sh
```

This will show a menu with options:
1. Start real-time monitoring (default tickers)
2. Start real-time monitoring (custom tickers)
3. Quick scan recent tokens (default tickers)
4. Quick scan recent tokens (custom tickers)
5. Exit

### Method 2: Direct Python Execution

#### Real-time Monitoring

**With default tickers:**
```bash
python ticker_monitor.py
```

**With custom tickers:**
```bash
python ticker_monitor.py BTC CHOG DOGE SHIB
```

#### Quick Scan

**With default tickers:**
```bash
python quick_scan.py
```

**With custom tickers:**
```bash
python quick_scan.py BTC CHOG DOGE
```

**With custom block range:**
```bash
python quick_scan.py 500 BTC CHOG  # Scan last 500 blocks
```

### Method 3: Using Configuration File

The scripts will automatically use the tickers defined in `config.py` if no command line arguments are provided.

## Examples

### Example 1: Monitor for BTC and CHOG tokens
```bash
python ticker_monitor.py BTC CHOG
```

**Output:**
```
🎯 TICKER-BASED Real-time Token Monitor
🚀 Zero delay detection with metadata fetching
🎯 Target tickers: BTC, CHOG
⚡ Ticker-based trading enabled - buying 0.01 MON for matching tickers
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
🚀 ULTRA-FAST BUY: 0.01 MON → BTC (0x1234567890abcdef1234567890abcdef12345678)
⚡ Transaction sent: 0x98765432...
🎯 Buy order submitted successfully!
🌐 Track: https://explorer.monad.net/tx/0x9876543210fedcba9876543210fedcba9876543210
```

### Example 2: Quick scan for recent tokens
```bash
python quick_scan.py 1000 BTC CHOG DOGE
```

**Output:**
```
🔍 Quick Scan for Recent Tokens with Target Tickers
================================================================================
🎯 Target tickers: BTC, CHOG, DOGE
📦 Scanning last 1000 blocks...
--------------------------------------------------------------------------------
📊 Current block: 1234567
🔍 Scanning blocks 1233567 to 1234567...
--------------------------------------------------------------------------------
🎉 Found 5 recently launched token(s)!
================================================================================

1. 🚀 NEW TOKEN
   🪙 Address: 0x1234567890abcdef1234567890abcdef12345678
   👤 Creator: 0xabcdef1234567890abcdef1234567890abcdef1234
   📦 Block: 1234565
   🔗 Tx: 0x9876543210fedcba9876543210fedcba9876543210
   📊 Fetching metadata...
   📝 Name: Bitcoin Token
   🏷️  Symbol: BTC
   🔢 Decimals: 18
   💰 Total Supply: 1,000,000.00
   🎯 TICKER MATCH! 'BTC' found in target list
   ------------------------------------------------------------

📊 SCAN SUMMARY
================================================================================
🔍 Total tokens found: 5
🎯 Matching target tickers: 1
❌ Non-matching tokens: 4

🎯 MATCHING TOKENS:
   1. BTC (0x1234567890abcdef1234567890abcdef12345678)
      Name: Bitcoin Token
      Block: 1234565

✅ Scan complete!
```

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
| `PRIVATE_KEY` | `"your_key_here"` | Your wallet private key |
| `BUY_AMOUNT_MON` | `0.01` | MON amount to buy per token |
| `SLIPPAGE_PERCENT` | `30` | Slippage tolerance (%) |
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
   - Edit `config.py` and set your `PRIVATE_KEY`
   - Or set it in the script directly

3. **No tokens found**
   - Check if there's recent activity on the network
   - Increase block range in quick scan
   - Verify RPC endpoint is accessible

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
