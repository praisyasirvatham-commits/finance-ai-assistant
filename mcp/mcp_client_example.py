"""
Example MCP Client for Finance Education Agent
Demonstrates how to use the MCP server with various tools
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class MCPClient:
    """Simple MCP client for testing the Finance Education Agent"""
    
    def __init__(self):
        self.request_id = 0
    
    async def send_request(self, method: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Send a request to the MCP server"""
        self.request_id += 1
        
        request = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params or {},
            "id": self.request_id
        }
        
        # In a real implementation, this would communicate with the MCP server
        # For this example, we'll just print the request
        print(f"📤 Sending Request:")
        print(json.dumps(request, indent=2))
        print("\n" + "="*50 + "\n")
        
        return {"status": "sent"}

async def demo_mcp_usage():
    """Demonstrate MCP server usage"""
    client = MCPClient()
    
    print("🎯 Finance Education Agent - MCP Demo")
    print("="*50)
    
    # 1. List available tools
    print("\n🔧 1. Listing Available Tools")
    await client.send_request("tools/list")
    
    # 2. Query financial education
    print("\n📚 2. Query Financial Education")
    await client.send_request("tools/call", {
        "name": "query_financial_education",
        "arguments": {
            "query": "What is dollar cost averaging and how does it work?",
            "top_k": 3,
            "similarity_threshold": 0.0
        }
    })
    
    # 3. Get education stats
    print("\n📊 3. Get Education Statistics")
    await client.send_request("tools/call", {
        "name": "get_education_stats",
        "arguments": {}
    })
    
    # 4. Search by topic
    print("\n🔍 4. Search by Topic")
    await client.send_request("tools/call", {
        "name": "search_by_topic",
        "arguments": {
            "topic": "investing",
            "limit": 5
        }
    })
    
    # 5. Get available topics
    print("\n📋 5. Get Available Topics")
    await client.send_request("tools/call", {
        "name": "get_financial_topics",
        "arguments": {}
    })
    
    # 6. Add a new document
    print("\n➕ 6. Add New Document")
    await client.send_request("tools/call", {
        "name": "add_financial_document",
        "arguments": {
            "content": "A Roth IRA is a retirement account where you pay taxes on money going into the account, but all future withdrawals are tax-free. This makes it ideal for young investors who expect to be in a higher tax bracket in retirement.",
            "source": "Investopedia",
            "url": "https://www.investopedia.com/terms/r/rothira.asp",
            "title": "Roth IRA",
            "topic": "retirement_planning",
            "difficulty": "beginner"
        }
    })
    
    # 7. List resources
    print("\n📁 7. List Available Resources")
    await client.send_request("resources/list")
    
    # 8. Get stats resource
    print("\n📈 8. Get Stats Resource")
    await client.send_request("resources/read", {
        "uri": "finance://education/stats"
    })

async def interactive_demo():
    """Interactive demo for testing specific queries"""
    client = MCPClient()
    
    print("🎯 Interactive Finance Education MCP Demo")
    print("="*50)
    print("Enter your financial questions (or 'quit' to exit):")
    
    while True:
        query = input("\n❓ Your question: ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break
        
        if not query:
            continue
        
        print(f"\n🔍 Searching for: {query}")
        await client.send_request("tools/call", {
            "name": "query_financial_education",
            "arguments": {
                "query": query,
                "top_k": 3,
                "similarity_threshold": 0.0
            }
        })

def print_usage_examples():
    """Print example usage patterns"""
    examples = [
        {
            "description": "Basic financial concept query",
            "request": {
                "tool": "query_financial_education",
                "arguments": {
                    "query": "What is compound interest?",
                    "top_k": 3,
                    "similarity_threshold": 0.0
                }
            }
        },
        {
            "description": "Investment strategy query",
            "request": {
                "tool": "query_financial_education",
                "arguments": {
                    "query": "Explain the three-fund portfolio strategy",
                    "top_k": 5,
                    "similarity_threshold": 0.1
                }
            }
        },
        {
            "description": "Retirement planning query",
            "request": {
                "tool": "query_financial_education",
                "arguments": {
                    "query": "How does the 4% rule work for retirement?",
                    "top_k": 3,
                    "similarity_threshold": 0.0
                }
            }
        },
        {
            "description": "Add custom document",
            "request": {
                "tool": "add_financial_document",
                "arguments": {
                    "content": "Diversification is the practice of spreading investments across various assets to reduce risk. By not putting all your eggs in one basket, you can minimize the impact of poor performance in any single investment.",
                    "source": "Financial Education Guide",
                    "url": "https://example.com/diversification",
                    "title": "Investment Diversification",
                    "topic": "risk_management",
                    "difficulty": "beginner"
                }
            }
        }
    ]
    
    print("📚 MCP Usage Examples")
    print("="*50)
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['description']}")
        print("   Request:")
        print(json.dumps(example['request'], indent=6))

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "demo":
            asyncio.run(demo_mcp_usage())
        elif sys.argv[1] == "interactive":
            asyncio.run(interactive_demo())
        elif sys.argv[1] == "examples":
            print_usage_examples()
        else:
            print("Usage: python mcp_client_example.py [demo|interactive|examples]")
    else:
        print("🎯 Finance Education MCP Client")
        print("\nAvailable modes:")
        print("  demo        - Run demonstration of all features")
        print("  interactive - Interactive query testing")
        print("  examples    - Show usage examples")
        print("\nUsage: python mcp_client_example.py [mode]")
