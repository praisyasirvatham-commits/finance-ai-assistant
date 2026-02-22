#!/usr/bin/env python3
"""
Simple test script to debug the education agent
"""

import asyncio
import sys
sys.path.insert(0, '.')

from education_agent import EducationAgent

async def test_agent():
    print("🧪 Testing Education Agent...")
    
    try:
        # Initialize agent
        agent = EducationAgent()
        await agent.initialize()
        print("✅ Agent initialized successfully")
        
        # Test query
        print("🔍 Testing query...")
        response = await agent.query("What is dollar cost averaging?", top_k=3, similarity_threshold=0.5)
        
        print(f"📝 Answer: {response.answer}")
        print(f"📊 Confidence: {response.confidence}")
        print(f"📚 Sources: {len(response.sources)}")
        
        for i, source in enumerate(response.sources):
            print(f"  Source {i+1}: {source['source']} - {source['similarity']:.3f}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_agent())
