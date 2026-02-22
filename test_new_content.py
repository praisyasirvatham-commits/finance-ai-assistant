"""
Test script to verify new RAG content is accessible
"""

import asyncio
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from education_agent import EducationAgent

async def test_content():
    """Test the new SEC and MPT content"""
    agent = EducationAgent()
    await agent.initialize()
    
    print(f"📚 Total documents: {agent.collection.count()}")
    
    # Test SEC content
    print("\n🏛️ Testing SEC content...")
    try:
        result = await agent.query("mutual fund fees", top_k=3, similarity_threshold=0.0)
        print(f"SEC Query Result: {result.answer[:200]}...")
        print(f"Sources: {len(result.sources)}")
        for source in result.sources:
            print(f"  - {source['source']}: {source['similarity']:.3f}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test MPT content
    print("\n📈 Testing MPT content...")
    try:
        result = await agent.query("efficient frontier", top_k=3, similarity_threshold=0.0)
        print(f"MPT Query Result: {result.answer[:200]}...")
        print(f"Sources: {len(result.sources)}")
        for source in result.sources:
            print(f"  - {source['source']}: {source['similarity']:.3f}")
    except Exception as e:
        print(f"Error: {e}")
    
    # List all documents
    print("\n📋 All documents in database:")
    try:
        all_docs = agent.collection.get(include=['metadatas', 'documents'])
        for i, (doc, metadata) in enumerate(zip(all_docs['documents'], all_docs['metadatas'])):
            print(f"{i+1}. {metadata.get('source', 'Unknown')} - {metadata.get('title', 'No title')}")
            print(f"   Topic: {metadata.get('topic', 'N/A')}")
            print(f"   Content preview: {doc[:100]}...")
            print()
    except Exception as e:
        print(f"Error listing documents: {e}")

if __name__ == "__main__":
    asyncio.run(test_content())
