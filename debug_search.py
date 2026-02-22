#!/usr/bin/env python3
"""
Debug script to check the search functionality
"""

import asyncio
import sys
sys.path.insert(0, '.')

from education_agent import EducationAgent
import numpy as np

async def debug_search():
    print("🔍 Debugging search functionality...")
    
    try:
        # Initialize agent
        agent = EducationAgent()
        await agent.initialize()
        print("✅ Agent initialized successfully")
        
        # Get all documents from collection
        print("\n📚 Checking database contents...")
        results = agent.collection.get()
        
        print(f"Total documents: {len(results['documents'])}")
        print(f"Total IDs: {len(results['ids'])}")
        print(f"Total metadata: {len(results['metadatas'])}")
        
        # Print first few documents
        for i, (doc, metadata) in enumerate(zip(results['documents'][:3], results['metadatas'][:3])):
            print(f"\n--- Document {i+1} ---")
            print(f"Content: {doc[:100]}...")
            print(f"Source: {metadata.get('source', 'Unknown')}")
            print(f"URL: {metadata.get('url', 'No URL')}")
        
        # Test embedding generation
        print("\n🧠 Testing embedding generation...")
        query = "dollar cost averaging"
        query_embedding = agent.embedding_model.encode([query])
        print(f"Query: '{query}'")
        print(f"Embedding shape: {query_embedding.shape}")
        print(f"Embedding sample: {query_embedding[0][:5]}")
        
        # Test search with very low threshold
        print("\n🔎 Testing search with low threshold...")
        search_results = agent.collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=3
        )
        
        print(f"Search results count: {len(search_results['documents'][0])}")
        print(f"Distances: {search_results['distances'][0]}")
        
        if search_results['documents'][0]:
            for i, (doc, distance, metadata) in enumerate(zip(
                search_results['documents'][0],
                search_results['distances'][0], 
                search_results['metadatas'][0]
            )):
                similarity = 1 - distance
                print(f"\n--- Result {i+1} ---")
                print(f"Document: {doc[:100]}...")
                print(f"Distance: {distance:.4f}")
                print(f"Similarity: {similarity:.4f}")
                print(f"Source: {metadata.get('source', 'Unknown')}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(debug_search())
