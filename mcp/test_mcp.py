#!/usr/bin/env python3
"""
Simple test for MCP server functionality
"""

import asyncio
import json
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp_server import MCPEducationAgent, MCPEducationConfig

async def test_mcp_tools():
    """Test MCP tools functionality"""
    print("🧪 Testing MCP Server Tools...")
    
    config = MCPEducationConfig()
    agent = MCPEducationAgent(config)
    
    # Initialize the agent
    await agent.agent.initialize()
    print("✅ Agent initialized successfully")
    
    # Test query tool
    print("\n🔍 Testing query_financial_education tool...")
    query_result = await agent._handle_query({
        "query": "What is dollar cost averaging?",
        "top_k": 3,
        "similarity_threshold": 0.0
    })
    print(f"✅ Query result: {len(query_result.content[0].text)} characters")
    
    # Test stats tool
    print("\n📊 Testing get_education_stats tool...")
    stats_result = await agent._handle_get_stats({})
    print(f"✅ Stats result: {len(stats_result.content[0].text)} characters")
    
    # Test topics tool
    print("\n📋 Testing get_financial_topics tool...")
    topics_result = await agent._handle_get_topics({})
    print(f"✅ Topics result: {len(topics_result.content[0].text)} characters")
    
    print("\n🎉 All MCP tools working successfully!")

if __name__ == "__main__":
    asyncio.run(test_mcp_tools())
