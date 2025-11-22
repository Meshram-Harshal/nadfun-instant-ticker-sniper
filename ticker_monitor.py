#!/usr/bin/env python3
"""
Ticker-Based Real-time Token Monitor with Auto-Buy
Scans newly deployed tokens and only buys those with specific ticker symbols
"""

import asyncio
import sys
from typing import Set, List
from nadfun_sdk import CurveStream, EventType, Trade, BuyParams, Token, calculate_slippage, parseMon

# Configuration
WS_URL = "wss://testnet-rpc.monad.xyz"
RPC_URL = "https://testnet-rpc.monad.xyz"

# Trading Configuration
PRIVATE_KEY = "YOUR_PRIVATE_KEY_HERE"  # Replace with your private key
BUY_AMOUNT_MON = 10  # Amount in MON to buy
SLIPPAGE_PERCENT = 100   # Slippage tolerance (30%)

# Ticker Configuration - Add your desired tickers here (case insensitive)
TARGET_TICKERS = ["CRUXFUL"]

class TickerBasedAutoBuyMonitor:
    def __init__(self, target_tickers: List[str]):
        self.stream = CurveStream(WS_URL)
        self.known_tokens: Set[str] = set()
        self.target_tickers = [ticker.upper() for ticker in target_tickers]  # Convert to uppercase for comparison
        
        # Initialize trading and token clients
        if PRIVATE_KEY != "YOUR_PRIVATE_KEY_HERE":
            self.trade = Trade(RPC_URL, PRIVATE_KEY)
            self.token = Token(RPC_URL, PRIVATE_KEY)
            self.trading_enabled = True
            print(f"⚡ Ticker-based trading enabled - buying {BUY_AMOUNT_MON} MON for matching tickers")
        else:
            self.trading_enabled = False
            print("⚠️  Trading disabled - set PRIVATE_KEY to enable auto-buy")
        
        print(f"🎯 Monitoring for tickers: {', '.join(self.target_tickers)}")
        
    async def fetch_token_metadata(self, token_address: str):
        """Fetch token metadata including name, symbol, decimals, and total supply."""
        try:
            metadata = await self.token.get_metadata(token_address)
            return metadata
        except Exception as e:
            print(f"❌ Failed to fetch metadata for {token_address}: {e}")
            return None
    
    def is_target_ticker(self, symbol: str) -> bool:
        """Check if the token symbol matches any target ticker (case insensitive)."""
        if not symbol:
            return False
        
        symbol_upper = symbol.upper()
        return symbol_upper in self.target_tickers
    
    async def buy_token_ultra_fast(self, token_address: str, symbol: str):
        """Ultra-fast token buying with minimal delay."""
        if not self.trading_enabled:
            return
            
        try:
            print(f"🚀 ULTRA-FAST BUY: {BUY_AMOUNT_MON} MON → {symbol} ({token_address})")
            
            # Convert MON amount to wei
            amount_in = parseMon(BUY_AMOUNT_MON)
            
            # Get quote and execute buy concurrently for speed
            quote_task = self.trade.get_amount_out(token_address, amount_in, is_buy=True)
            quote = await quote_task
            
            # Calculate minimum tokens with high slippage for speed
            min_tokens = calculate_slippage(quote.amount, SLIPPAGE_PERCENT)
            
            # Create buy parameters optimized for speed
            buy_params = BuyParams(
                token=token_address,
                to=self.trade.address,
                amount_in=amount_in,
                amount_out_min=min_tokens,
                deadline=None  # Auto-sets to now + 120 seconds
            )
            
            # Execute buy transaction immediately
            tx_hash = await self.trade.buy(buy_params, quote.router)
            print(f"⚡ Transaction sent: {tx_hash[:10]}...")
            
            # Don't wait for confirmation to maintain speed - just report
            print(f"🎯 Buy order submitted successfully!")
            print(f"🌐 Track: https://explorer.monad.net/tx/{tx_hash}")
            
            # Optional: Check status in background without blocking
            asyncio.create_task(self.check_transaction_status(tx_hash))
                
        except Exception as e:
            print(f"❌ Buy failed: {e}")
    
    async def check_transaction_status(self, tx_hash: str):
        """Check transaction status in background."""
        try:
            receipt = await self.trade.wait_for_transaction(tx_hash, timeout=30)
            if receipt["status"] == 1:
                print(f"✅ Transaction confirmed! Gas: {receipt['gasUsed']}")
            else:
                print(f"❌ Transaction failed")
        except Exception as e:
            print(f"⚠️  Status check failed: {e}")
    
    async def monitor_ticker_based(self):
        """Ticker-based real-time monitoring with metadata fetching."""
        print("🎯 TICKER-BASED Real-time Token Monitor")
        print("🚀 Zero delay detection with metadata fetching")
        print(f"🎯 Target tickers: {', '.join(self.target_tickers)}")
        if self.trading_enabled:
            print(f"💰 Auto-buy: {BUY_AMOUNT_MON} MON per matching token (30% slippage)")
        print("Press Ctrl+C to stop")
        print("=" * 80)
        
        # Subscribe to CREATE events only
        self.stream.subscribe([EventType.CREATE])
        
        try:
            # Process events with maximum speed
            async for event in self.stream.events():
                try:
                    # Safely extract token address with proper error handling
                    if not event:
                        print("⚠️  Received empty event, skipping...")
                        continue
                    
                    token_address = event.get('token')
                    if not token_address:
                        print("⚠️  No token address in event, skipping...")
                        continue
                    
                    token_address = token_address.lower()
                    
                    if token_address not in self.known_tokens:
                        self.known_tokens.add(token_address)
                        
                        # Print detection immediately
                        print(f"🚀 NEW TOKEN DETECTED: {event.get('token')}")
                        
                        # Safely extract other fields
                        block_number = event.get('blockNumber', 'Unknown')
                        creator = event.get('creator', 'Unknown')
                        creator_short = creator[:10] + "..." if len(creator) > 10 else creator
                        
                        print(f"   Block: {block_number} | Creator: {creator_short}")
                        
                        # Fetch metadata to get ticker symbol
                        print("   📊 Fetching token metadata...")
                        metadata = await self.fetch_token_metadata(event.get('token'))
                        
                        if metadata:
                            print(f"   📝 Name: {metadata.name}")
                            print(f"   🏷️  Symbol: {metadata.symbol}")
                            print(f"   🔢 Decimals: {metadata.decimals}")
                            print(f"   💰 Total Supply: {metadata.total_supply / (10 ** metadata.decimals):,.2f}")
                            
                            # Check if ticker matches target
                            if self.is_target_ticker(metadata.symbol):
                                print(f"   🎯 TICKER MATCH! '{metadata.symbol}' found in target list")
                                
                                # Start buying immediately without waiting
                                if self.trading_enabled:
                                    # Use create_task for non-blocking execution
                                    asyncio.create_task(self.buy_token_ultra_fast(event.get('token'), metadata.symbol))
                            else:
                                print(f"   ❌ Ticker '{metadata.symbol}' not in target list - skipping")
                        else:
                            print(f"   ⚠️  Could not fetch metadata - skipping")
                        
                        print("-" * 80)
                        
                except Exception as e:
                    print(f"❌ Error processing event: {e}")
                    print(f"Event data: {event}")
                    continue
                    
        except KeyboardInterrupt:
            print("\n🛑 Ticker-based monitoring stopped")
        except Exception as e:
            print(f"❌ Error: {e}")

def get_target_tickers():
    """Get target tickers from user input or use defaults."""
    if len(sys.argv) > 1:
        # Use command line arguments
        return sys.argv[1:]
    else:
        # Use default tickers
        return TARGET_TICKERS

async def main():
    target_tickers = get_target_tickers()
    
    if not target_tickers:
        print("❌ No target tickers specified!")
        print("Usage: python ticker_monitor.py [TICKER1 TICKER2 ...]")
        print("Example: python ticker_monitor.py BTC CHOG DOGE")
        return
    
    print(f"🎯 Starting monitor for tickers: {', '.join(target_tickers)}")
    monitor = TickerBasedAutoBuyMonitor(target_tickers)
    await monitor.monitor_ticker_based()

if __name__ == "__main__":
    asyncio.run(main())
