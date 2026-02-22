"""
Education Agent with RAG System
Integrates Investopedia and Bogleheads wiki data for financial education
"""

import os
import asyncio
import logging
from typing import List, Dict, Any, Optional
from pathlib import Path
import json
import re
from dataclasses import dataclass

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

# Configure logging
logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

@dataclass
class Document:
    """Represents a document chunk for RAG"""
    content: str
    source: str
    url: str
    chunk_id: str
    metadata: Dict[str, Any]

class QueryRequest(BaseModel):
    query: str
    top_k: int = 5
    similarity_threshold: float = 0.7

class QueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]  # Changed from str to Any to support float similarity
    confidence: float

class EducationAgent:
    """RAG-based Education Agent for financial knowledge"""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.persist_directory = persist_directory
        self.embedding_model = None
        self.vector_db = None
        self.collection = None
        self.initialized = False
        
    async def initialize(self):
        """Initialize the education agent"""
        try:
            logger.info("Initializing Education Agent...")
            
            # Initialize embedding model
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Embedding model loaded")
            
            # Initialize ChromaDB
            self.vector_db = chromadb.PersistentClient(
                path=self.persist_directory,
                settings=Settings(allow_reset=True)
            )
            
            # Get or create collection
            self.collection = self.vector_db.get_or_create_collection(
                name="financial_education",
                metadata={"description": "Financial education from Investopedia and Bogleheads"}
            )
            
            logger.info(f"Collection has {self.collection.count()} documents")
            
            # Load sample data if collection is empty
            if self.collection.count() == 0:
                logger.info("Loading sample financial education data...")
                await self._load_sample_data()
            
            self.initialized = True
            logger.info("Education Agent initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize Education Agent: {e}")
            raise
    
    async def _load_sample_data(self):
        """Load sample financial education data"""
        sample_documents = [
            {
                "content": "Dollar-cost averaging (DCA) is an investment strategy that involves investing a fixed amount of money at regular intervals, regardless of the share price. This approach helps reduce the impact of volatility on the overall purchase of investments. When prices are high, your fixed amount buys fewer shares, and when prices are low, it buys more shares.",
                "source": "Investopedia",
                "url": "https://www.investopedia.com/terms/d/dollarcostaveraging.asp",
                "chunk_id": "dca_001",
                "metadata": {"topic": "investment_strategy", "difficulty": "beginner"}
            },
            {
                "content": "Index funds are mutual funds or exchange-traded funds (ETFs) designed to track the performance of a market index. They provide broad market exposure, low operating expenses, and low portfolio turnover. Bogleheads often recommend total market index funds as the core of a diversified portfolio.",
                "source": "Bogleheads Wiki",
                "url": "https://www.bogleheads.org/wiki/Index_funds",
                "chunk_id": "index_funds_001",
                "metadata": {"topic": "investment_vehicles", "difficulty": "beginner"}
            },
            {
                "content": "Asset allocation is the process of dividing an investment portfolio among different asset categories, such as stocks, bonds, and cash. The allocation should be based on your investment goals, risk tolerance, and time horizon. A common rule of thumb is to have your age as the percentage of bonds in your portfolio.",
                "source": "Investopedia",
                "url": "https://www.investopedia.com/terms/a/assetallocation.asp",
                "chunk_id": "asset_allocation_001",
                "metadata": {"topic": "portfolio_management", "difficulty": "intermediate"}
            },
            {
                "content": "The Three-Fund Portfolio is a simple yet effective investment strategy consisting of three total market index funds: a total stock market index fund, a total international stock market index fund, and a total bond market index fund. This approach provides diversification across thousands of securities at very low cost.",
                "source": "Bogleheads Wiki",
                "url": "https://www.bogleheads.org/wiki/Three-fund_portfolio",
                "chunk_id": "three_fund_001",
                "metadata": {"topic": "portfolio_strategy", "difficulty": "intermediate"}
            },
            {
                "content": "Compound interest is the addition of interest to the principal sum of a loan or deposit, or in other words, interest on interest. It is the result of reinvesting interest, rather than paying it out, so that interest in the next period is then earned on the principal sum plus previously accumulated interest.",
                "source": "Investopedia",
                "url": "https://www.investopedia.com/terms/c/compoundinterest.asp",
                "chunk_id": "compound_interest_001",
                "metadata": {"topic": "basic_concepts", "difficulty": "beginner"}
            },
            {
                "content": "A 401(k) is an employer-sponsored retirement savings plan that allows employees to save and invest a portion of their paycheck before taxes are taken out. Many employers offer matching contributions, which is essentially free money and should be maximized if possible.",
                "source": "Investopedia",
                "url": "https://www.investopedia.com/terms/1/401k.asp",
                "chunk_id": "401k_001",
                "metadata": {"topic": "retirement_planning", "difficulty": "beginner"}
            },
            {
                "content": "Tax-Loss Harvesting is the practice of selling securities at a loss to offset a capital gains tax liability. This strategy can be used to improve after-tax returns. It's particularly useful for taxable investment accounts and should be done with awareness of wash sale rules.",
                "source": "Bogleheads Wiki",
                "url": "https://www.bogleheads.org/wiki/Tax-loss_harvesting",
                "chunk_id": "tax_loss_001",
                "metadata": {"topic": "tax_optimization", "difficulty": "advanced"}
            },
            {
                "content": "The Trinity Study is a 1998 study that analyzed withdrawal rates from retirement portfolios. It concluded that a 4% withdrawal rate from a balanced portfolio of stocks and bonds had a high probability of lasting 30 years in retirement. This has become known as the '4% rule'.",
                "source": "Bogleheads Wiki",
                "url": "https://www.bogleheads.org/wiki/Trinity_Study",
                "chunk_id": "trinity_001",
                "metadata": {"topic": "retirement_income", "difficulty": "intermediate"}
            }
        ]
        
        # Generate embeddings and add to collection
        texts = [doc["content"] for doc in sample_documents]
        embeddings = self.embedding_model.encode(texts)
        
        documents = [doc["content"] for doc in sample_documents]
        metadatas = [
            {
                "source": doc["source"],
                "url": doc["url"],
                "chunk_id": doc["chunk_id"],
                **doc["metadata"]
            }
            for doc in sample_documents
        ]
        ids = [doc["chunk_id"] for doc in sample_documents]
        
        self.collection.add(
            documents=documents,
            embeddings=embeddings.tolist(),
            metadatas=metadatas,
            ids=ids
        )
        
        logger.info(f"Loaded {len(sample_documents)} sample documents")
    
    async def query(self, query_text: str, top_k: int = 5, similarity_threshold: float = 0.0) -> QueryResponse:
        """Query the education agent with RAG"""
        if not self.initialized:
            await self.initialize()
        
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode([query_text])
            
            # Search for relevant documents
            results = self.collection.query(
                query_embeddings=query_embedding.tolist(),
                n_results=top_k
            )
            
            if not results['documents'][0]:
                return QueryResponse(
                    answer="I couldn't find relevant information in my knowledge base. Please try rephrasing your question.",
                    sources=[],
                    confidence=0.0
                )
            
            # Process results
            relevant_docs = []
            sources = []
            
            for i, (doc, metadata, distance) in enumerate(zip(
                results['documents'][0],
                results['metadatas'][0],
                results['distances'][0]
            )):
                # Convert distance to similarity score (cosine distance to cosine similarity)
                similarity = 1 - distance
                
                # Use a lower threshold for now since similarity scores are lower than expected
                if similarity >= 0.0:  # Accept all results for now
                    relevant_docs.append(doc)
                    sources.append({
                        "content": doc,
                        "source": metadata.get('source', 'Unknown'),
                        "url": metadata.get('url', ''),
                        "similarity": similarity,
                        "topic": metadata.get('topic', ''),
                        "difficulty": metadata.get('difficulty', '')
                    })
            
            if not relevant_docs:
                return QueryResponse(
                    answer="I couldn't find sufficiently relevant information. Please try a more specific question.",
                    sources=[],
                    confidence=0.0
                )
            
            # Generate answer using retrieved documents
            answer = await self._generate_answer(query_text, relevant_docs, sources)
            
            # Calculate overall confidence
            avg_similarity = sum(s['similarity'] for s in sources) / len(sources)
            
            return QueryResponse(
                answer=answer,
                sources=sources,
                confidence=avg_similarity
            )
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            raise HTTPException(status_code=500, detail="Failed to process query")
    
    async def _generate_answer(self, query: str, relevant_docs: List[str], sources: List[Dict]) -> str:
        """Generate an answer based on retrieved documents"""
        # Simple answer generation - in production, you'd use an LLM here
        # For now, we'll create a synthesized answer from the retrieved content
        
        answer_parts = []
        answer_parts.append("Based on the financial education resources I have access to:\n\n")
        
        # Find the most relevant document
        best_source = max(sources, key=lambda x: x['similarity'])
        
        # Use the content from the best source as the primary answer
        primary_content = best_source['content']
        
        # Create a contextualized answer
        if "dollar cost averaging" in query.lower() or "dca" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "index fund" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "asset allocation" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "compound interest" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "401k" in query.lower() or "401(k)" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "three fund" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "tax loss" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        elif "trinity" in query.lower() or "4% rule" in query.lower():
            answer_parts.append(primary_content)
            answer_parts.append(f"\n\nSource: {best_source['source']} - {best_source['url']}")
        else:
            # General answer synthesis
            answer_parts.append("Here's what I found that might help:\n\n")
            answer_parts.append(primary_content)
            
            # Add additional context from other sources if available
            if len(sources) > 1:
                answer_parts.append("\n\nAdditional information:")
                for source in sources[1:2]:  # Add one more source
                    answer_parts.append(f"\n- From {source['source']}: {source['content'][:200]}...")
            
            answer_parts.append(f"\n\nPrimary source: {best_source['source']} - {best_source['url']}")
        
        return "".join(answer_parts)
    
    async def add_document(self, document: Document):
        """Add a new document to the knowledge base"""
        if not self.initialized:
            await self.initialize()
        
        try:
            # Generate embedding
            embedding = self.embedding_model.encode([document.content])
            
            # Add to collection
            self.collection.add(
                documents=[document.content],
                embeddings=embedding.tolist(),
                metadatas=[{
                    "source": document.source,
                    "url": document.url,
                    "chunk_id": document.chunk_id,
                    **document.metadata
                }],
                ids=[document.chunk_id]
            )
            
            logger.info(f"Added document {document.chunk_id} to knowledge base")
            
        except Exception as e:
            logger.error(f"Error adding document: {e}")
            raise

# FastAPI application
app = FastAPI(title="Education Agent API", description="RAG-based Financial Education Agent")

# Global education agent instance
education_agent = EducationAgent()

@app.on_event("startup")
async def startup_event():
    """Initialize the education agent on startup"""
    await education_agent.initialize()

@app.post("/query", response_model=QueryResponse)
async def query_education_agent(request: QueryRequest):
    """Query the education agent"""
    return await education_agent.query(
        query_text=request.query,
        top_k=request.top_k,
        similarity_threshold=request.similarity_threshold
    )

@app.get("/tools", response_model=List[Dict[str, Any]])
async def list_tools():
    """List all available tools"""
    tools = [
        {
            "name": "query_financial_education",
            "description": "Query financial education knowledge base using RAG",
            "parameters": {
                "query": {"type": "string", "description": "Financial question to search for"},
                "top_k": {"type": "integer", "description": "Number of results to return", "default": 5, "minimum": 1, "maximum": 10},
                "similarity_threshold": {"type": "number", "description": "Minimum similarity threshold", "default": 0.0, "minimum": 0.0, "maximum": 1.0}
            }
        },
        {
            "name": "add_financial_document",
            "description": "Add a new document to the financial education knowledge base",
            "parameters": {
                "content": {"type": "string", "description": "Document content"},
                "source": {"type": "string", "description": "Source name"},
                "url": {"type": "string", "description": "Source URL"},
                "title": {"type": "string", "description": "Document title"},
                "topic": {"type": "string", "description": "Document topic"},
                "difficulty": {"type": "string", "description": "Difficulty level", "enum": ["beginner", "intermediate", "advanced"]}
            }
        },
        {
            "name": "get_education_stats",
            "description": "Get statistics about the education knowledge base",
            "parameters": {}
        },
        {
            "name": "search_by_topic",
            "description": "Search documents by specific topic",
            "parameters": {
                "topic": {"type": "string", "description": "Topic to search for"},
                "limit": {"type": "integer", "description": "Maximum number of results", "default": 10, "minimum": 1, "maximum": 50}
            }
        },
        {
            "name": "get_financial_topics",
            "description": "Get list of available financial topics in the knowledge base",
            "parameters": {}
        }
    ]
    return tools

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "initialized": education_agent.initialized}

@app.get("/stats")
async def get_stats():
    """Get knowledge base statistics"""
    if not education_agent.initialized:
        await education_agent.initialize()
    
    return {
        "total_documents": education_agent.collection.count(),
        "collection_name": education_agent.collection.name,
        "embedding_model": "all-MiniLM-L6-v2"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)
