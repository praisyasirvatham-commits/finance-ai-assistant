"""
Data Ingestion Pipeline for Investopedia and Bogleheads Wiki
Scrapes and processes financial education content for the RAG system
"""

import asyncio
import logging
import re
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from pathlib import Path
import json
import time

import requests
from bs4 import BeautifulSoup
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

# Download NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class WebDocument:
    """Represents a scraped web document"""
    title: str
    content: str
    url: str
    source: str
    metadata: Dict[str, Any]

class DataIngestionPipeline:
    """Pipeline for ingesting financial education content"""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.persist_directory = persist_directory
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.vector_db = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(allow_reset=True)
        )
        self.collection = self.vector_db.get_or_create_collection(
            name="financial_education",
            metadata={"description": "Financial education from Investopedia and Bogleheads"}
        )
        
        # Common financial terms to prioritize
        self.financial_terms = {
            'investing', 'stocks', 'bonds', 'portfolio', 'diversification', 'risk',
            'return', 'asset allocation', 'index fund', 'etf', 'mutual fund',
            'retirement', '401k', 'ira', 'compound interest', 'inflation',
            'market', 'bull', 'bear', 'dividend', 'capital gains', 'tax',
            'dollar cost averaging', 'rebalancing', 'expense ratio', 'volatility'
        }
    
    async def ingest_investopedia_terms(self, terms: List[str]) -> int:
        """Ingest specific Investopedia terms"""
        ingested_count = 0
        
        for term in terms:
            try:
                # Construct Investopedia URL
                url = f"https://www.investopedia.com/terms/{term[0]}/{term}.asp"
                
                logger.info(f"Scraping Investopedia: {term}")
                doc = await self._scrape_investopedia_page(url, term)
                
                if doc:
                    chunks = self._chunk_document(doc)
                    await self._add_chunks_to_db(chunks)
                    ingested_count += len(chunks)
                
                # Rate limiting
                await asyncio.sleep(1)
                
            except Exception as e:
                logger.error(f"Error ingesting {term}: {e}")
                continue
        
        return ingested_count
    
    async def ingest_sec_investor_guidance(self, terms: List[str]) -> int:
        """Ingest SEC investor guidance content"""
        ingested_count = 0
        
        for term in terms:
            try:
                # Construct SEC EDGAR search URL
                url = f"https://www.sec.gov/edgar/searchedgar/companysearch.html"
                
                logger.info(f"Scraping SEC investor guidance: {term}")
                doc = await self._scrape_sec_page(url, term)
                
                if doc:
                    chunks = self._chunk_document(doc)
                    await self._add_chunks_to_db(chunks)
                    ingested_count += len(chunks)
                
                # Rate limiting
                await asyncio.sleep(2)
                
            except Exception as e:
                logger.error(f"Error ingesting {term}: {e}")
                continue
        
        return ingested_count
    
    async def ingest_bogleheads_pages(self, pages: List[str]) -> int:
        ingested_count = 0
        
        for page in pages:
            try:
                url = f"https://www.bogleheads.org/wiki/{page}"
                
                logger.info(f"Scraping Bogleheads: {page}")
                doc = await self._scrape_bogleheads_page(url, page)
                
                if doc:
                    chunks = self._chunk_document(doc)
                    await self._add_chunks_to_db(chunks)
                    ingested_count += len(chunks)
                
                # Rate limiting
                await asyncio.sleep(1)
                
            except Exception as e:
                logger.error(f"Error ingesting {page}: {e}")
                continue
        
        return ingested_count
    
    async def _scrape_investopedia_page(self, url: str, term: str) -> Optional[WebDocument]:
        """Scrape a single Investopedia page"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract title
            title_tag = soup.find('h1') or soup.find('title')
            title = title_tag.get_text().strip() if title_tag else term.replace('-', ' ').title()
            
            # Extract main content
            content_div = soup.find('div', class_='comp mntl-sc-page mntl-sc-page--base') or \
                         soup.find('div', class_='article__content') or \
                         soup.find('main') or \
                         soup.find('div', id='main-content')
            
            if not content_div:
                # Fallback to finding paragraphs
                paragraphs = soup.find_all('p')
                content = '\n'.join([p.get_text().strip() for p in paragraphs if p.get_text().strip()])
            else:
                # Remove unwanted elements
                for unwanted in content_div.find_all(['script', 'style', 'nav', 'footer', 'aside']):
                    unwanted.decompose()
                
                content = content_div.get_text().strip()
            
            # Clean content
            content = self._clean_text(content)
            
            if len(content) < 100:  # Skip very short content
                return None
            
            return WebDocument(
                title=title,
                content=content,
                url=url,
                source="Investopedia",
                metadata={
                    "term": term,
                    "difficulty": self._estimate_difficulty(content),
                    "topic": self._categorize_content(content),
                    "word_count": len(content.split())
                }
            )
            
        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            return None
    
    async def _scrape_sec_page(self, url: str, term: str) -> Optional[WebDocument]:
        """Scrape SEC investor education page"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=30) as response:
                    if response.status != 200:
                        logger.warning(f"Failed to fetch SEC page: {response.status}")
                        return None
                    
                    html = await response.text()
                    soup = BeautifulSoup(html, 'html.parser')
                    
                    # Extract main content
                    content_div = soup.find('div', class_='entry-content') or soup.find('main') or soup.find('div', id='content')
                    if not content_div:
                        content_div = soup.find('body')
                    
                    if content_div:
                        # Clean the text
                        text = content_div.get_text(separator=' ', strip=True)
                        text = self._clean_text(text)
                        
                        if len(text) > 500:
                            return WebDocument(
                                content=text,
                                source="SEC Investor.gov",
                                url=url,
                                metadata={
                                    "topic": "regulatory_guidance",
                                    "difficulty": "intermediate",
                                    "term": term,
                                    "word_count": len(text.split())
                                }
                            )
        except Exception as e:
            logger.error(f"Error scraping SEC page {url}: {e}")
        
        return None
    
    async def _scrape_bogleheads_page(self, url: str, page: str) -> Optional[WebDocument]:
        """Scrape a single Bogleheads wiki page"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract title
            title_tag = soup.find('h1') or soup.find('title')
            title = title_tag.get_text().strip() if title_tag else page.replace('_', ' ').title()
            
            # Extract main content (wiki content is usually in div#mw-content-text)
            content_div = soup.find('div', id='mw-content-text') or \
                         soup.find('div', class_='mw-body-content') or \
                         soup.find('main')
            
            if not content_div:
                return None
            
            # Remove unwanted elements
            for unwanted in content_div.find_all(['script', 'style', 'nav', 'footer', 'aside', 'table']):
                unwanted.decompose()
            
            content = content_div.get_text().strip()
            content = self._clean_text(content)
            
            if len(content) < 100:
                return None
            
            return WebDocument(
                title=title,
                content=content,
                url=url,
                source="Bogleheads Wiki",
                metadata={
                    "page": page,
                    "difficulty": self._estimate_difficulty(content),
                    "topic": self._categorize_content(content),
                    "word_count": len(content.split())
                }
            )
            
        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            return None
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)]', '', text)
        
        # Remove multiple periods
        text = re.sub(r'\.+', '.', text)
        
        # Remove leading/trailing whitespace
        text = text.strip()
        
        return text
    
    def _estimate_difficulty(self, content: str) -> str:
        """Estimate content difficulty based on vocabulary and sentence structure"""
        sentences = sent_tokenize(content)
        words = word_tokenize(content.lower())
        
        # Simple metrics
        avg_sentence_length = len(words) / len(sentences) if sentences else 0
        complex_words = [w for w in words if len(w) > 6]
        complex_word_ratio = len(complex_words) / len(words) if words else 0
        
        # Determine difficulty
        if avg_sentence_length < 15 and complex_word_ratio < 0.1:
            return "beginner"
        elif avg_sentence_length < 20 and complex_word_ratio < 0.2:
            return "intermediate"
        else:
            return "advanced"
    
    def _categorize_content(self, content: str) -> str:
        """Categorize content based on keywords"""
        content_lower = content.lower()
        
        categories = {
            "investment_basics": ["invest", "stock", "bond", "portfolio", "diversification"],
            "retirement_planning": ["retirement", "401k", "ira", "pension", "social security"],
            "tax_optimization": ["tax", "deduction", "credit", "capital gains", "tax-loss"],
            "portfolio_strategy": ["asset allocation", "rebalancing", "index fund", "etf"],
            "basic_concepts": ["interest", "inflation", "risk", "return", "compound"],
            "market_analysis": ["market", "bull", "bear", "volatility", "correction"]
        }
        
        category_scores = {}
        for category, keywords in categories.items():
            score = sum(1 for keyword in keywords if keyword in content_lower)
            category_scores[category] = score
        
        if not any(category_scores.values()):
            return "general"
        
        return max(category_scores, key=category_scores.get)
    
    def _chunk_document(self, doc: WebDocument, chunk_size: int = 500, overlap: int = 50) -> List[Dict]:
        """Chunk document into smaller pieces"""
        sentences = sent_tokenize(doc.content)
        chunks = []
        current_chunk = ""
        chunk_id = 0
        
        for sentence in sentences:
            if len(current_chunk.split()) + len(sentence.split()) <= chunk_size:
                current_chunk += " " + sentence if current_chunk else sentence
            else:
                if current_chunk:
                    chunks.append({
                        "content": current_chunk.strip(),
                        "source": doc.source,
                        "url": doc.url,
                        "chunk_id": f"{doc.source.lower().replace(' ', '_')}_{doc.url.split('/')[-1]}_{chunk_id:03d}",
                        "metadata": {
                            **doc.metadata,
                            "title": doc.title,
                            "chunk_index": chunk_id,
                            "total_chunks": len(chunks) + 1  # Estimate
                        }
                    })
                    chunk_id += 1
                
                current_chunk = sentence
        
        # Add the last chunk
        if current_chunk:
            chunks.append({
                "content": current_chunk.strip(),
                "source": doc.source,
                "url": doc.url,
                "chunk_id": f"{doc.source.lower().replace(' ', '_')}_{doc.url.split('/')[-1]}_{chunk_id:03d}",
                "metadata": {
                    **doc.metadata,
                    "title": doc.title,
                    "chunk_index": chunk_id,
                    "total_chunks": chunks + 1
                }
            })
        
        return chunks
    
    async def _add_chunks_to_db(self, chunks: List[Dict]):
        """Add document chunks to the vector database"""
        if not chunks:
            return
        
        try:
            # Generate embeddings
            texts = [chunk["content"] for chunk in chunks]
            embeddings = self.embedding_model.encode(texts)
            
            # Prepare data for ChromaDB
            documents = [chunk["content"] for chunk in chunks]
            metadatas = [
                {
                    "source": chunk["source"],
                    "url": chunk["url"],
                    "chunk_id": chunk["chunk_id"],
                    **chunk["metadata"]
                }
                for chunk in chunks
            ]
            ids = [chunk["chunk_id"] for chunk in chunks]
            
            # Add to collection
            self.collection.add(
                documents=documents,
                embeddings=embeddings.tolist(),
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Added {len(chunks)} chunks to database")
            
        except Exception as e:
            logger.error(f"Error adding chunks to database: {e}")
            raise

async def main():
    """Main function to run the ingestion pipeline"""
    pipeline = DataIngestionPipeline()
    
    # Investopedia terms to ingest
    investopedia_terms = [
        "dollar-cost-averaging",
        "asset-allocation",
        "compound-interest",
        "diversification",
        "index-fund",
        "mutual-fund",
        "exchange-traded-fund-etf",
        "401k",
        "individual-retirement-account-ira",
        "capital-gains-tax",
        "dividend",
        "bull-market",
        "bear-market",
        "volatility",
        "expense-ratio",
        "rebalancing"
    ]
    
    # Bogleheads pages to ingest
    bogleheads_pages = [
        "Getting_started",
        "Index_funds",
        "Three-fund_portfolio",
        "Asset_allocation",
        "Tax-loss_harvesting",
        "Traditional_versus_Roth",
        "Trinity_Study",
        "Lazy_portfolios",
        "Bogleheads®_investment_philosophy",
        "Prioritizing_investments",
        "Withdrawal_methods",
        "Estate_planning"
    ]
    
    logger.info("Starting data ingestion...")
    
    # Ingest Investopedia content
    investopedia_count = await pipeline.ingest_investopedia_terms(investopedia_terms)
    logger.info(f"Ingested {investopedia_count} chunks from Investopedia")
    
    # Ingest Bogleheads content
    bogleheads_count = await pipeline.ingest_bogleheads_pages(bogleheads_pages)
    logger.info(f"Ingested {bogleheads_count} chunks from Bogleheads")
    
    total_count = investopedia_count + bogleheads_count
    logger.info(f"Total chunks ingested: {total_count}")
    
    # Get final statistics
    stats = pipeline.collection.count()
    logger.info(f"Total documents in database: {stats}")

if __name__ == "__main__":
    asyncio.run(main())
