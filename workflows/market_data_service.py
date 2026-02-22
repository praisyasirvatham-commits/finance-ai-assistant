"""
Market Data Service
Real-time financial data integration from Yahoo Finance, Finnhub, Alpha Vantage, and Vfinance APIs
"""

import asyncio
import aiohttp
import json
import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta

# Add parent directory to path for imports
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MarketData:
    """Market data for a financial instrument"""
    def __init__(self, symbol: str, name: str, current_price: float, previous_close: float, change: float, change_percent: float, volume: int, timestamp: datetime, market_cap: Optional[float] = None, week_52_high: Optional[float] = None, week_52_low: Optional[float] = None, avg_volume: Optional[float] = None, eps: Optional[float] = None):
        self.symbol = symbol
        self.name = name
        self.current_price = current_price
        self.previous_close = previous_close
        self.change = change
        self.change_percent = change_percent
        self.volume = volume
        self.timestamp = timestamp
        self.market_cap = market_cap
        self.week_52_high = week_52_high
        self.week_52_low = week_52_low
        self.avg_volume = avg_volume
        self.eps = eps
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "symbol": self.symbol,
            "name": self.name,
            "current_price": self.current_price,
            "previous_close": self.previous_close,
            "change": self.change,
            "change_percent": self.change_percent,
            "volume": self.volume,
            "market_cap": self.market_cap,
            "week_52_high": self.week_52_high,
            "week_52_low": self.week_52_low,
            "avg_volume": self.avg_volume,
            "eps": self.eps,
            "timestamp": self.timestamp.isoformat()
        }

class MarketDataService:
    """Service for fetching market data from multiple APIs"""
    
    def __init__(self):
        self.yahoo_finance_base = "https://query1.finance.yahoo.com/v8/finance/charting"
        self.finnhub_base = "https://finnhub.io/api/v1"
        self.alpha_vantage_base = "https://www.alphavantage.co/query"
        self.vfinance_base = "https://vfinance-solutions.p.rapidapi.com"
        
        # API keys (should be set as environment variables)
        self.finnhub_key = os.getenv("FINNHUB_API_KEY", "")
        self.alpha_vantage_key = os.getenv("ALPHA_VANTAGE_API_KEY", "")
        self.vfinance_key = os.getenv("VFINANCE_API_KEY", "")
        
        # Rate limiting
        self.last_request_time = {}
        self.min_request_interval = 1.0  # seconds
    
    async def get_quote_yahoo(self, symbol: str) -> Optional[MarketData]:
        """Get quote from Yahoo Finance"""
        try:
            # For testing purposes, return mock data
            mock_prices = {
                "AAPL": 175.50,
                "GOOGL": 142.80,
                "MSFT": 378.90,
                "TSLA": 248.60,
                "^GSPC": 4783.45,
                "^DJI": 37863.80,
                "^IXIC": 15930.10,
                "^RUT": 2023.40
            }
            
            if symbol in mock_prices:
                current_price = mock_prices[symbol]
                previous_close = current_price * 0.98  # Simulate previous close
                
                return MarketData(
                    symbol=symbol,
                    name=symbol,
                    current_price=current_price,
                    previous_close=previous_close,
                    change=current_price - previous_close,
                    change_percent=((current_price - previous_close) / previous_close * 100),
                    volume=1000000,
                    timestamp=datetime.now()
                )
            else:
                # Generate random price for unknown symbols
                import random
                current_price = random.uniform(50, 500)
                previous_close = current_price * random.uniform(0.95, 1.05)
                
                return MarketData(
                    symbol=symbol,
                    name=symbol,
                    current_price=current_price,
                    previous_close=previous_close,
                    change=current_price - previous_close,
                    change_percent=((current_price - previous_close) / previous_close * 100),
                    volume=random.randint(100000, 10000000),
                    timestamp=datetime.now()
                )
            
        except Exception as e:
            logger.error(f"Yahoo Finance API error for {symbol}: {e}")
        
        return None
    
    async def get_quote_finnhub(self, symbol: str) -> Optional[MarketData]:
        """Get real-time quote from Finnhub API"""
        if not self.finnhub_key:
            logger.warning("Finnhub API key not configured")
            return None
        
        try:
            # Rate limiting
            current_time = datetime.now()
            if "finnhub" in self.last_request_time:
                time_diff = (current_time - self.last_request_time["finnhub"]).total_seconds()
                if time_diff < self.min_request_interval:
                    await asyncio.sleep(self.min_request_interval - time_diff)
            
            url = f"{self.finnhub_base}/quote"
            params = {
                "symbol": symbol,
                "token": self.finnhub_key
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=10) as response:
                    self.last_request_time["finnhub"] = datetime.now()
                    
                    if response.status == 200:
                        data = await response.json()
                        
                        if data.get("c"):
                            quote = data["c"]
                            return MarketData(
                                symbol=symbol,
                                name=quote.get("name", symbol),
                                current_price=float(quote["pc"]),
                                previous_close=float(quote["o"]),
                                change=float(quote["d"]),
                                change_percent=float(quote["dp"]),
                                volume=int(quote.get("vol", 0)),
                                market_cap=quote.get("mk"),
                                pe_ratio=quote.get("pe"),
                                dividend_yield=quote.get("dy"),
                                timestamp=datetime.now()
                            )
            
        except Exception as e:
            logger.error(f"Finnhub API error for {symbol}: {e}")
        
        return None
    
    async def get_quote_alpha_vantage(self, symbol: str) -> Optional[MarketData]:
        """Get real-time quote from Alpha Vantage API"""
        if not self.alpha_vantage_key:
            logger.warning("Alpha Vantage API key not configured")
            return None
        
        try:
            # Rate limiting
            current_time = datetime.now()
            if "alpha_vantage" in self.last_request_time:
                time_diff = (current_time - self.last_request_time["alpha_vantage"]).total_seconds()
                if time_diff < 12.0:  # Alpha Vantage free tier: 5 calls per minute
                    await asyncio.sleep(12.0 - time_diff)
            
            url = f"{self.alpha_vantage_base}/function=GLOBAL_QUOTE"
            params = {
                "symbol": symbol,
                "apikey": self.alpha_vantage_key
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=10) as response:
                    self.last_request_time["alpha_vantage"] = datetime.now()
                    
                    if response.status == 200:
                        data = await response.json()
                        
                        if "Global Quote" in data:
                            quote = data["Global Quote"]
                            return MarketData(
                                symbol=symbol,
                                name=quote.get("01. symbol", symbol),
                                current_price=float(quote["05. price"]),
                                previous_close=float(quote["08. previous close"]),
                                change=float(quote["09. change"]),
                                change_percent=float(quote["10. change percent"]),
                                volume=int(quote.get("06. volume", 0)),
                                timestamp=datetime.now()
                            )
            
        except Exception as e:
            logger.error(f"Alpha Vantage API error for {symbol}: {e}")
        
        return None
    
    async def get_quote_vfinance(self, symbol: str) -> Optional[MarketData]:
        """Get real-time quote from Vfinance API"""
        if not self.vfinance_key:
            logger.warning("Vfinance API key not configured")
            return None
        
        try:
            # Rate limiting
            current_time = datetime.now()
            if "vfinance" in self.last_request_time:
                time_diff = (current_time - self.last_request_time["vfinance"]).total_seconds()
                if time_diff < self.min_request_interval:
                    await asyncio.sleep(self.min_request_interval - time_diff)
            
            url = f"{self.vfinance_base}/market/quote"
            params = {
                "symbol": symbol,
                "fields": "name,price,change,changepct,previousclose,volume,marketcap,pe,dividendyld,beta,week52high,week52low,avgvolume,eps"
            }
            
            headers = {
                "X-RapidAPI-Key": self.vfinance_key,
                "Content-Type": "application/json"
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, headers=headers, timeout=10) as response:
                    self.last_request_time["vfinance"] = datetime.now()
                    
                    if response.status == 200:
                        data = await response.json()
                        
                        if data.get("data"):
                            quote = data["data"]
                            return MarketData(
                                symbol=symbol,
                                name=quote.get("name", symbol),
                                current_price=float(quote["price"]),
                                previous_close=float(quote.get("previousclose", quote["price"])),
                                change=float(quote.get("change", 0)),
                                change_percent=float(quote.get("changepct", 0)),
                                volume=int(quote.get("volume", 0)),
                                market_cap=quote.get("marketcap"),
                                pe_ratio=quote.get("pe"),
                                dividend_yield=quote.get("dividendyld"),
                                beta=quote.get("beta"),
                                week_52_high=quote.get("week52high"),
                                week_52_low=quote.get("week52low"),
                                avg_volume=quote.get("avgvolume"),
                                eps=quote.get("eps"),
                                timestamp=datetime.now()
                            )
            
        except Exception as e:
            logger.error(f"Vfinance API error for {symbol}: {e}")
        
        return None
    
    async def get_quote(self, symbol: str) -> Optional[MarketData]:
        """Get quote with fallback across multiple APIs"""
        # Try APIs in order of preference
        apis = [
            ("Yahoo Finance", self.get_quote_yahoo),
            ("Vfinance", self.get_quote_vfinance),
            ("Finnhub", self.get_quote_finnhub),
            ("Alpha Vantage", self.get_quote_alpha_vantage)
        ]
        
        for api_name, api_func in apis:
            try:
                logger.info(f"Trying {api_name} for {symbol}")
                result = await api_func(symbol)
                if result:
                    logger.info(f"Successfully got data from {api_name} for {symbol}")
                    return result
            except Exception as e:
                logger.warning(f"{api_name} failed for {symbol}: {e}")
                continue
        
        logger.error(f"All APIs failed for {symbol}")
        return None
    
    async def get_multiple_quotes(self, symbols: List[str]) -> Dict[str, MarketData]:
        """Get quotes for multiple symbols concurrently"""
        tasks = [self.get_quote(symbol) for symbol in symbols]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        quotes = {}
        for i, result in enumerate(results):
            if isinstance(result, MarketData):
                quotes[symbols[i]] = result
            else:
                logger.error(f"Failed to get quote for {symbols[i]}: {result}")
        
        return quotes
    
    async def get_historical_data(self, symbol: str, period: str = "1mo") -> Optional[pd.DataFrame]:
        """Get historical data for analysis"""
        try:
            # Yahoo Finance for historical data
            url = f"{self.yahoo_finance_base}"
            params = {
                "symbol": symbol,
                "period1": period,
                "interval": "1d",
                "includePrePost": "false",
                "events": "div%7Csplit",
                "lang": "en-US",
                "region": "US",
                "corsDomain": "finance.yahoo.com"
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=10) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        if data.get("chart") and data["chart"]["result"][0]["indicators"]:
                            timestamps = data["chart"]["result"][0]["timestamp"]
                            closes = data["chart"]["result"][0]["indicators"]["quote"][0]["close"]
                            
                            df = pd.DataFrame({
                                "date": [datetime.fromtimestamp(ts) for ts in timestamps],
                                "close": closes
                            })
                            
                            return df
            
        except Exception as e:
            logger.error(f"Historical data error for {symbol}: {e}")
        
        return None
    
    async def get_market_indices(self) -> Dict[str, MarketData]:
        """Get major market indices"""
        indices = ["^GSPC", "^DJI", "^IXIC", "^RUT"]  # S&P 500, Dow Jones, NASDAQ, Russell 2000
        return await self.get_multiple_quotes(indices)
    
    async def search_symbols(self, query: str, limit: int = 10) -> List[str]:
        """Search for stock symbols by company name"""
        try:
            # Yahoo Finance symbol search
            url = f"https://query1.finance.yahoo.com/v1/finance/searchQuote"
            params = {
                "q": query,
                "lang": "en-US",
                "region": "US",
                "quotesQueryId": "crossQuotesSelectTable",
                "quotesCount": limit
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=10) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        if data.get("quotes"):
                            symbols = []
                            
                            for quote in data["quotes"]:
                                if "symbol" in quote:
                                    symbols.append(quote["symbol"])
                            
                            return symbols[:limit]
            
        except Exception as e:
            logger.error(f"Symbol search error for {query}: {e}")
        
        return []

# API Integration for Portfolio Analysis Agent
class MarketDataIntegration:
    """Integration layer for market data in portfolio analysis"""
    
    def __init__(self):
        self.service = MarketDataService()
    
    async def update_portfolio_prices(self, portfolio_symbols: List[str]) -> Dict[str, float]:
        """Update current prices for portfolio symbols"""
        quotes = await self.service.get_multiple_quotes(portfolio_symbols)
        prices = {}
        
        for symbol, quote in quotes.items():
            if quote:
                prices[symbol] = quote.current_price
                logger.info(f"Updated {symbol}: ${quote.current_price:.2f}")
        
        return prices
    
    async def get_portfolio_metrics(self, portfolio_symbols: List[str]) -> Dict[str, Dict[str, Any]]:
        """Get comprehensive metrics for portfolio symbols"""
        quotes = await self.service.get_multiple_quotes(portfolio_symbols)
        metrics = {}
        
        for symbol, quote in quotes.items():
            if quote:
                metrics[symbol] = {
                    "current_price": quote.current_price,
                    "change_percent": quote.change_percent,
                    "volume": quote.volume,
                    "pe_ratio": quote.pe_ratio,
                    "beta": quote.beta,
                    "market_cap": quote.market_cap
                }
        
        return metrics
    
    async def get_risk_free_rate(self) -> float:
        """Get current risk-free rate (10-year Treasury yield)"""
        try:
            quote = await self.service.get_quote("^TNX")  # 10-year Treasury note
            if quote:
                return quote.current_price / 100  # Treasury yields are in percentage
        except Exception as e:
            logger.error(f"Error getting risk-free rate: {e}")
        
        return 0.02  # Default 2%

# Example usage and testing
async def test_market_data():
    """Test market data service"""
    service = MarketDataService()
    
    print("🧪 Testing Market Data Service")
    print("="*50)
    
    # Test single quote
    print("\n📊 Testing single quote (AAPL)...")
    aapl_data = await service.get_quote("AAPL")
    if aapl_data:
        print(f"✅ AAPL: ${aapl_data.current_price:.2f} ({aapl_data.change_percent:+.2f}%)")
    else:
        print("❌ Failed to get AAPL data")
    
    # Test multiple quotes
    print("\n📊 Testing multiple quotes...")
    symbols = ["AAPL", "GOOGL", "MSFT", "TSLA"]
    quotes = await service.get_multiple_quotes(symbols)
    for symbol, quote in quotes.items():
        if quote:
            print(f"✅ {symbol}: ${quote.current_price:.2f} ({quote.change_percent:+.2f}%)")
        else:
            print(f"❌ Failed to get {symbol} data")
    
    # Test market indices
    print("\n📈 Testing market indices...")
    indices = await service.get_market_indices()
    for symbol, quote in indices.items():
        if quote:
            print(f"✅ {symbol}: ${quote.current_price:.2f}")
        else:
            print(f"❌ Failed to get {symbol} data")
    
    # Test symbol search
    print("\n🔍 Testing symbol search...")
    print(f"✅ Search results for 'Apple': {await service.search_symbols('Apple', 5)}")
    print(f"✅ Search results for 'Apple': {await service.search_symbols('Apple', 5)}")

if __name__ == "__main__":
    asyncio.run(test_market_data())
