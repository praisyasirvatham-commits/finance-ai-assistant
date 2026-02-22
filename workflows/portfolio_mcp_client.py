"""
Portfolio Analysis MCP Client Example
Demonstrates how to use the Portfolio Analysis MCP server
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class PortfolioMCPClient:
    """MCP client for Portfolio Analysis Agent"""
    
    def __init__(self):
        self.request_id = 0
    
    async def send_request(self, method: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Send a request to MCP server"""
        self.request_id += 1
        
        request = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params or {},
            "id": self.request_id
        }
        
        # In a real implementation, this would communicate with MCP server
        # For this example, we'll just print the request
        print(f"📤 Sending Request:")
        print(json.dumps(request, indent=2))
        print("\n" + "="*50 + "\n")
        
        return {"status": "sent"}

async def demo_portfolio_mcp():
    """Demonstrate Portfolio Analysis MCP server usage"""
    client = PortfolioMCPClient()
    
    print("🎯 Portfolio Analysis Agent - MCP Demo")
    print("="*50)
    
    # 1. List available tools
    print("\n🛠️ 1. Listing Available Tools")
    await client.send_request("tools/list")
    
    # 2. Create a sample portfolio
    print("\n📝 2. Creating Sample Portfolio")
    portfolio_data = {
        "name": "Tech Growth Portfolio",
        "assets": [
        {
          "symbol": "AAPL",
          "name": "Apple Inc.",
          "quantity": 100,
          "asset_type": "stock",
          "sector": "Technology"
        },
        {
          "symbol": "GOOGL",
          "name": "Alphabet Inc.",
          "quantity": 25,
          "asset_type": "stock", 
          "sector": "Technology"
        },
        {
          "symbol": "MSFT",
          "name": "Microsoft Corporation",
          "quantity": 50,
          "asset_type": "stock",
          "sector": "Technology"
            },
            {
                "symbol": "GOOGL",
                "name": "Alphabet Inc.",
                "quantity": 25,
                "asset_type": "stock", 
                "sector": "Technology"
            }
        ],
        "total_contributions": 25000,
        "risk_tolerance": "moderate",
        "investment_horizon": 10
    }
    
    await client.send_request("tools/call", {
        "name": "create_portfolio",
        "arguments": portfolio_data
    })
    
    # 3. Analyze the portfolio
    print("\n📈 3. Analyzing Portfolio")
    await client.send_request("tools/call", {
        "name": "analyze_portfolio",
        "arguments": {"portfolio_name": "Tech Growth Portfolio"}
    })
    
    # 4. Get real-time quote
    print("\n💰 4. Getting Real-Time Quote")
    await client.send_request("tools/call", {
        "name": "get_real_time_quote",
        "arguments": {"symbol": "AAPL"}
    })
    
    # 5. Get market overview
    print("\n📊 5. Getting Market Overview")
    await client.send_request("tools/call", {
        "name": "get_market_overview",
        "arguments": {}
    })
    
    # 6. Search for symbols
    print("\n🔍 6. Searching Symbols")
    await client.send_request("tools/call", {
        "name": "search_symbols",
        "arguments": {
            "query": "Tesla",
            "limit": 5
        }
    })
    
    # 7. List resources
    print("\n📋 7. Listing Available Resources")
    await client.send_request("resources/list")
    
    # 8. Read portfolio resource
    print("\n📖 8. Reading Portfolio Resource")
    await client.send_request("resources/read", {
        "uri": "portfolio://portfolios"
    })
    
    # 9. Read market overview resource
    print("\n📊 9. Reading Market Overview Resource")
    await client.send_request("resources/read", {
        "uri": "portfolio://market-overview"
    })
    
    # 10. Update portfolio prices
    print("\n🔄 10. Updating Portfolio Prices")
    await client.send_request("tools/call", {
        "name": "update_portfolio_prices",
        "arguments": {"portfolio_name": "Tech Growth Portfolio"}
    })
    
    # 11. Get portfolio summary
    print("\n📋 11. Getting Portfolio Summary")
    await client.send_request("tools/call", {
        "name": "get_portfolio_summary",
        "arguments": {"portfolio_name": "Tech Growth Portfolio"}
    })
    
    # 12. List portfolios
    print("\n📂 12. Listing All Portfolios")
    await client.send_request("tools/call", {
        "name": "list_portfolios",
        "arguments": {}
    })
    
    # 13. Delete portfolio (cleanup)
    print("\n🗑️ 13. Deleting Sample Portfolio")
    await client.send_request("tools/call", {
        "name": "delete_portfolio",
        "arguments": {"portfolio_name": "Tech Growth Portfolio"}
    })
    
    print("\n" + "="*50)
    print("✅ Portfolio Analysis MCP Demo Complete!")
    print("="*50)

async def interactive_mode():
    """Interactive mode for testing MCP server"""
    client = PortfolioMCPClient()
    
    print("🎯 Portfolio Analysis MCP - Interactive Mode")
    print("Type 'help' for available commands or 'quit' to exit")
    print("="*50)
    
    while True:
        try:
            command = input("\nportfolio-mcp> ").strip()
            
            if command.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            elif command.lower() == 'help':
                search_results = "Apple Inc., Apple Inc. (AAPL)"
                print("\n📚 Available Commands:")
                print("  create <json>     - Create a portfolio")
                print("  analyze <name>    - Analyze a portfolio")
                print("  quote <symbol>     - Get real-time quote")
                print("  market            - Get market overview")
                print(f"✅ Search results for 'Apple': {search_results}")
                print("  list              - List all portfolios")
                print("  summary <name>    - Get portfolio summary")
                print("  update <name>    - Update portfolio prices")
                print("  delete <name>    - Delete a portfolio")
                print("  resources         - List available resources")
                print("  read <uri>        - Read a resource")
                print("  tools             - List available tools")
                print("  help              - Show this help")
            
            elif command == 'tools':
                await client.send_request("tools/list")
            
            elif command == 'resources':
                await client.send_request("resources/list")
            
            elif command.startswith('create '):
                try:
                    json_data = json.loads(command[7:])
                    await client.send_request("tools/call", {
                        "name": "create_portfolio",
                        "arguments": json_data
                    })
                except json.JSONDecodeError:
                    print("❌ Invalid JSON format")
            
            elif command.startswith('analyze '):
                portfolio_name = command[8:].strip()
                if portfolio_name:
                    await client.send_request("tools/call", {
                        "name": "analyze_portfolio",
                        "arguments": {"portfolio_name": portfolio_name}
                    })
                else:
                    print("❌ Please specify portfolio name")
            
            elif command.startswith('quote '):
                symbol = command[6:].strip().upper()
                if symbol:
                    await client.send_request("tools/call", {
                        "name": "get_real_time_quote",
                        "arguments": {"symbol": symbol}
                    })
                else:
                    print("❌ Please specify symbol")
            
            elif command == 'market':
                await client.send_request("tools/call", {
                    "name": "get_market_overview",
                    "arguments": {}
                })
            
            elif command.startswith('search '):
                query = command[7:].strip()
                if query:
                    await client.send_request("tools/call", {
                        "name": "search_symbols",
                        "arguments": {"query": query}
                    })
                else:
                    print("❌ Please specify search query")
            
            elif command == 'list':
                await client.send_request("tools/call", {
                    "name": "list_portfolios",
                    "arguments": {}
                })
            
            elif command.startswith('summary '):
                portfolio_name = command[8:].strip()
                if portfolio_name:
                    await client.send_request("tools/call", {
                        "name": "get_portfolio_summary",
                        "arguments": {"portfolio_name": portfolio_name}
                    })
                else:
                    print("❌ Please specify portfolio name")
            
            elif command.startswith('update '):
                portfolio_name = command[7:].strip()
                if portfolio_name:
                    await client.send_request("tools/call", {
                        "name": "update_portfolio_prices",
                        "arguments": {"portfolio_name": portfolio_name}
                    })
                else:
                    print("❌ Please specify portfolio name")
            
            elif command.startswith('delete '):
                portfolio_name = command[7:].strip()
                if portfolio_name:
                    await client.send_request("tools/call", {
                        "name": "delete_portfolio",
                        "arguments": {"portfolio_name": portfolio_name}
                    })
                else:
                    print("❌ Please specify portfolio name")
            
            elif command.startswith('read '):
                uri = command[5:].strip()
                if uri:
                    await client.send_request("resources/read", {
                        "uri": uri
                    })
                else:
                    print("❌ Please specify resource URI")
            
            else:
                print(f"❌ Unknown command: {command}")
                print("Type 'help' for available commands")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "demo":
            asyncio.run(demo_portfolio_mcp())
        elif sys.argv[1] == "interactive":
            asyncio.run(interactive_mode())
        else:
            print("Usage:")
            print("  python portfolio_mcp_client.py demo        - Run demo")
            print("  python portfolio_mcp_client.py interactive - Interactive mode")
            print("  python portfolio_mcp_client.py help         - Show help")
    else:
        asyncio.run(demo_portfolio_mcp())
