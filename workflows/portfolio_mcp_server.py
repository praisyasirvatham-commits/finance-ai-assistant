"""
Portfolio Analysis MCP Server
MCP server for portfolio management, analysis, and real-time market data
"""

import asyncio
import json
import logging
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
import sys
import os
import traceback

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource, Tool, TextContent, ImageContent, EmbeddedResource,
    CallToolRequest, CallToolResult, ReadResourceRequest, ReadResourceResult,
    ListResourcesRequest, ListResourcesResult, ListToolsRequest, ListToolsResult
)

from portfolio_analysis_agent import PortfolioAnalysisAgent, Portfolio, Asset, AnalysisResult
from market_data_service import MarketDataService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class PortfolioMCPServer:
    """MCP Server for Portfolio Analysis"""
    
    def __init__(self):
        self.server = Server("portfolio-analysis-agent")
        self.portfolio_agent = PortfolioAnalysisAgent()
        self.market_service = MarketDataService()
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup MCP tool and resource handlers"""
        
        @self.server.list_tools()
        async def list_tools() -> ListToolsResult:
            """List available portfolio analysis tools"""
            tools = [
                Tool(
                    name="create_portfolio",
                    description="Create a new investment portfolio with real-time market data",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "name": {
                                "type": "string",
                                "description": "Portfolio name"
                            },
                            "assets": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "symbol": {"type": "string", "description": "Stock symbol (e.g., AAPL)"},
                                        "name": {"type": "string", "description": "Asset name"},
                                        "quantity": {"type": "number", "description": "Number of shares/units"},
                                        "current_price": {"type": "number", "description": "Current price (optional, will fetch real-time)"},
                                        "asset_type": {"type": "string", "enum": ["stock", "bond", "etf", "crypto", "realestate", "commodities"]},
                                        "sector": {"type": "string", "description": "Industry sector"},
                                        "region": {"type": "string", "description": "Geographic region"},
                                        "currency": {"type": "string", "description": "Currency code"}
                                    },
                                    "required": ["symbol", "name", "quantity"]
                                }
                            },
                            "total_contributions": {"type": "number", "description": "Total amount invested"},
                            "risk_tolerance": {"type": "string", "enum": ["conservative", "moderate", "aggressive"]},
                            "investment_horizon": {"type": "number", "description": "Investment time horizon in years"}
                        },
                        "required": ["name", "assets"]
                    }
                ),
                Tool(
                    name="analyze_portfolio",
                    description="Perform comprehensive portfolio analysis with real-time market data",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "portfolio_name": {
                                "type": "string",
                                "description": "Name of portfolio to analyze"
                            }
                        },
                        "required": ["portfolio_name"]
                    }
                ),
                Tool(
                    name="update_portfolio_prices",
                    description="Update portfolio with current market prices",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "portfolio_name": {
                                "type": "string",
                                "description": "Portfolio name to update"
                            }
                        },
                        "required": ["portfolio_name"]
                    }
                ),
                Tool(
                    name="get_portfolio_summary",
                    description="Get portfolio summary and holdings",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "portfolio_name": {
                                "type": "string",
                                "description": "Portfolio name"
                            }
                        },
                        "required": ["portfolio_name"]
                    }
                ),
                Tool(
                    name="get_real_time_quote",
                    description="Get real-time market data for a symbol",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "symbol": {
                                "type": "string",
                                "description": "Stock symbol (e.g., AAPL, GOOGL)"
                            }
                        },
                        "required": ["symbol"]
                    }
                ),
                Tool(
                    name="get_market_overview",
                    description="Get major market indices overview",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="search_symbols",
                    description="Search for stock symbols by company name",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Company name or search term"
                            },
                            "limit": {
                                "type": "number",
                                "description": "Maximum number of results",
                                "default": 10
                            }
                        },
                        "required": ["query"]
                    }
                ),
                Tool(
                    name="list_portfolios",
                    description="List all available portfolios",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="delete_portfolio",
                    description="Delete a portfolio",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "portfolio_name": {
                                "type": "string",
                                "description": "Portfolio name to delete"
                            }
                        },
                        "required": ["portfolio_name"]
                    }
                )
            ]
            
            return ListToolsResult(tools=tools)
        
        @self.server.list_resources()
        async def list_resources() -> ListResourcesResult:
            """List available portfolio resources"""
            resources = [
                Resource(
                    uri="portfolio://portfolios",
                    name="Portfolio List",
                    description="List of all available portfolios",
                    mimeType="application/json"
                ),
                Resource(
                    uri="portfolio://market-overview",
                    name="Market Overview",
                    description="Current market indices and overview",
                    mimeType="application/json"
                ),
                Resource(
                    uri="portfolio://analysis/{portfolio_name}",
                    name="Portfolio Analysis",
                    description="Detailed analysis for a specific portfolio",
                    mimeType="application/json"
                )
            ]
            
            return ListResourcesResult(resources=resources)
        
        @self.server.read_resource()
        async def read_resource(uri: str) -> ReadResourceResult:
            """Read portfolio resource content"""
            try:
                if uri == "portfolio://portfolios":
                    portfolios = await self.portfolio_agent.list_portfolios()
                    return ReadResourceResult(
                        contents=[TextContent(
                            type="text",
                            text=json.dumps({
                                "portfolios": portfolios,
                                "count": len(portfolios),
                                "last_updated": datetime.now().isoformat()
                            }, indent=2)
                        )]
                    )
                
                elif uri == "portfolio://market-overview":
                    market_data = await self.market_service.get_market_indices()
                    market_overview = {}
                    for symbol, data in market_data.items():
                        if data:
                            market_overview[symbol] = asdict(data)
                    
                    return ReadResourceResult(
                        contents=[TextContent(
                            type="text",
                            text=json.dumps({
                                "market_overview": market_overview,
                                "timestamp": datetime.now().isoformat(),
                                "data_sources": ["Yahoo Finance", "Finnhub", "Alpha Vantage", "Vfinance"]
                            }, indent=2)
                        )]
                    )
                
                elif uri.startswith("portfolio://analysis/"):
                    portfolio_name = uri.replace("portfolio://analysis/", "")
                    try:
                        analysis = await self.portfolio_agent.analyze_portfolio(portfolio_name)
                        return ReadResourceResult(
                            contents=[TextContent(
                                type="text",
                                text=json.dumps(asdict(analysis), indent=2)
                            )]
                        )
                    except Exception as e:
                        return ReadResourceResult(
                            contents=[TextContent(
                                type="text",
                                text=json.dumps({"error": str(e)}, indent=2)
                            )]
                        )
                
                else:
                    return ReadResourceResult(
                        contents=[TextContent(
                            type="text",
                            text=json.dumps({"error": f"Unknown resource: {uri}"}, indent=2)
                        )]
                    )
                    
            except Exception as e:
                logger.error(f"Error reading resource {uri}: {e}")
                return ReadResourceResult(
                    contents=[TextContent(
                        type="text",
                        text=json.dumps({"error": str(e)}, indent=2)
                    )]
                )
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
            """Handle tool calls"""
            try:
                if name == "create_portfolio":
                    portfolio = await self.portfolio_agent.create_portfolio(arguments)
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps({
                                "status": "success",
                                "portfolio_name": portfolio.name,
                                "message": f"Portfolio '{portfolio.name}' created with {len(portfolio.assets)} assets",
                                "total_value": portfolio.total_value,
                                "created_at": portfolio.created_date.isoformat()
                            }, indent=2)
                        )]
                    )
                
                elif name == "analyze_portfolio":
                    portfolio_name = arguments.get("portfolio_name")
                    analysis = await self.portfolio_agent.analyze_portfolio(portfolio_name)
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps(asdict(analysis), indent=2)
                        )]
                    )
                
                elif name == "update_portfolio_prices":
                    portfolio_name = arguments.get("portfolio_name")
                    if portfolio_name in self.portfolio_agent.portfolios:
                        portfolio = self.portfolio_agent.portfolios[portfolio_name]
                        symbols = [asset.symbol for asset in portfolio.assets]
                        
                        # Update prices with real-time data
                        updated_prices = await self.market_service.update_portfolio_prices(symbols)
                        
                        # Update portfolio assets with new prices
                        for asset in portfolio.assets:
                            if asset.symbol in updated_prices:
                                asset.current_price = updated_prices[asset.symbol]
                        
                        portfolio.last_updated = datetime.now()
                        
                        return CallToolResult(
                            content=[TextContent(
                                type="text",
                                text=json.dumps({
                                    "status": "success",
                                    "portfolio_name": portfolio_name,
                                    "updated_assets": len(updated_prices),
                                    "new_total_value": portfolio.total_value,
                                    "updated_at": portfolio.last_updated.isoformat()
                                }, indent=2)
                            )]
                        )
                    else:
                        return CallToolResult(
                            content=[TextContent(
                                type="text",
                                text=json.dumps({"error": f"Portfolio '{portfolio_name}' not found"}, indent=2)
                            )]
                        )
                
                elif name == "get_portfolio_summary":
                    portfolio_name = arguments.get("portfolio_name")
                    summary = await self.portfolio_agent.get_portfolio_summary(portfolio_name)
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps(summary, indent=2)
                        )]
                    )
                
                elif name == "get_real_time_quote":
                    symbol = arguments.get("symbol")
                    quote = await self.market_service.get_quote(symbol)
                    
                    if quote:
                        return CallToolResult(
                            content=[TextContent(
                                type="text",
                                text=json.dumps(asdict(quote), indent=2)
                            )]
                        )
                    else:
                        return CallToolResult(
                            content=[TextContent(
                                type="text",
                                text=json.dumps({"error": f"No data found for symbol {symbol}"}, indent=2)
                            )]
                        )
                
                elif name == "get_market_overview":
                    market_data = await self.market_service.get_market_indices()
                    market_overview = {}
                    for symbol, data in market_data.items():
                        if data:
                            market_overview[symbol] = asdict(data)
                    
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps({
                                "market_overview": market_overview,
                                "timestamp": datetime.now().isoformat()
                            }, indent=2)
                        )]
                    )
                
                elif name == "search_symbols":
                    query = arguments.get("query")
                    limit = arguments.get("limit", 10)
                    symbols = await self.market_service.search_symbols(query, limit)
                    
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps({
                                "query": query,
                                "symbols": symbols,
                                "count": len(symbols)
                            }, indent=2)
                        )]
                    )
                
                elif name == "list_portfolios":
                    portfolios = await self.portfolio_agent.list_portfolios()
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps({
                                "portfolios": portfolios,
                                "count": len(portfolios)
                            }, indent=2)
                        )]
                    )
                
                elif name == "delete_portfolio":
                    portfolio_name = arguments.get("portfolio_name")
                    success = await self.portfolio_agent.delete_portfolio(portfolio_name)
                    
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps({
                                "status": "success" if success else "failed",
                                "portfolio_name": portfolio_name,
                                "message": f"Portfolio '{portfolio_name}' {'deleted' if success else 'not found'}"
                            }, indent=2)
                        )]
                    )
                
                else:
                    return CallToolResult(
                        content=[TextContent(
                            type="text",
                            text=json.dumps({"error": f"Unknown tool: {name}"}, indent=2)
                        )]
                    )
                    
            except Exception as e:
                logger.error(f"Error calling tool {name}: {e}")
                return CallToolResult(
                    content=[TextContent(
                        type="text",
                        text=json.dumps({"error": str(e), "traceback": traceback.format_exc()}, indent=2)
                    )]
                )
    
    async def run(self):
        """Run the MCP server"""
        logger.info("Starting Portfolio Analysis MCP Server...")
        
        # Use the proper MCP server startup pattern
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name="portfolio-analysis-agent",
                    server_version="1.0.0",
                    capabilities=self.server.get_capabilities(
                        notification_options=NotificationOptions(),
                        experimental_capabilities=None,
                    ),
                ),
            )

async def main():
    """Main entry point"""
    try:
        mcp_server = PortfolioMCPServer()
        await mcp_server.run()
    except KeyboardInterrupt:
        logger.info("Portfolio Analysis MCP Server stopped by user")
    except Exception as e:
        logger.error(f"Error running MCP server: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
