# Education Agent with RAG System

A sophisticated financial education agent powered by Retrieval-Augmented Generation (RAG) that provides accurate, sourced answers using Investopedia and Bogleheads wiki data.

## 🎯 Features

### RAG-Powered Knowledge Base
- **Vector Search**: Uses sentence transformers for semantic similarity
- **ChromaDB**: Persistent vector database for efficient retrieval
- **Dual Sources**: Investopedia + Bogleheads wiki integration
- **Source Citations**: Every answer includes source references
- **Confidence Scoring**: Quality metrics for each response

### Intelligent Query Processing
- **Semantic Understanding**: Goes beyond keyword matching
- **Contextual Answers**: Provides relevant, comprehensive responses
- **Automatic Categorization**: Topics include investing, retirement, taxes, etc.
- **Difficulty Assessment**: Content rated by complexity level

### Real-Time Data Ingestion
- **Web Scraping**: Automated content extraction from financial sources
- **Text Processing**: Advanced chunking and cleaning algorithms
- **Metadata Enrichment**: Automatic topic and difficulty classification
- **Incremental Updates**: Add new content without full reindexing

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend Interface                     │
│                   (HTML/JavaScript)                        │
├─────────────────────────────────────────────────────────────┤
│                    FastAPI Backend                         │
│                 (REST API Layer)                           │
├─────────────────────────────────────────────────────────────┤
│                  Education Agent                            │
│                (RAG Orchestration)                         │
├─────────────────────────────────────────────────────────────┤
│  Embedding    │   Vector    │    Query     │   Answer      │
│  Generation   │   Database  │ Processing   │ Synthesis     │
├─────────────────────────────────────────────────────────────┤
│            External Data Sources                            │
│    Investopedia    │    Bogleheads Wiki                    │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### 1. Setup Environment
```bash
# Clone the repository
git clone <repository-url>
cd finance-ai-assistant

# Run the setup script
python setup.py
```

### 2. Start the Education Agent
```bash
# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Start the API server
python education_agent.py
```

### 3. Open the Frontend
```bash
# Open in your browser
open index.html
```

### 4. Test the System
- Click the **Education Agent** card
- Ask questions like:
  - "What is dollar cost averaging?"
  - "Explain index funds"
  - "How does compound interest work?"
  - "What is the 4% rule?"

## 📊 API Documentation

### Query Endpoint
```http
POST http://localhost:8000/query
Content-Type: application/json

{
    "query": "What is an index fund?",
    "top_k": 5,
    "similarity_threshold": 0.7
}
```

**Response:**
```json
{
    "answer": "Index funds are mutual funds or exchange-traded funds...",
    "sources": [
        {
            "content": "Index funds are mutual funds...",
            "source": "Bogleheads Wiki",
            "url": "https://www.bogleheads.org/wiki/Index_funds",
            "similarity": 0.89,
            "topic": "investment_vehicles",
            "difficulty": "beginner"
        }
    ],
    "confidence": 0.89
}
```

### Health Check
```http
GET http://localhost:8000/health
```

### Database Statistics
```http
GET http://localhost:8000/stats
```

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Configure embedding model
export EMBEDDING_MODEL="all-MiniLM-L6-v2"

# Optional: Configure database path
export CHROMA_DB_PATH="./chroma_db"

# Optional: Configure similarity threshold
export DEFAULT_SIMILARITY_THRESHOLD="0.7"
```

### Customization Options

#### Adding New Data Sources
```python
# Extend the data ingestion pipeline
async def ingest_custom_source(self, urls: List[str]) -> int:
    # Implement custom scraping logic
    pass
```

#### Custom Embedding Models
```python
# Use a different embedding model
self.embedding_model = SentenceTransformer('your-preferred-model')
```

#### Answer Synthesis
```python
# Implement custom answer generation
async def _generate_answer(self, query: str, docs: List[str]) -> str:
    # Use LLM or custom logic
    pass
```

## 📈 Performance Metrics

### Retrieval Performance
- **Query Response Time**: < 500ms (typical)
- **Index Size**: ~1000 documents (default)
- **Embedding Dimension**: 384 (MiniLM-L6-v2)
- **Similarity Algorithm**: Cosine similarity

### Quality Metrics
- **Source Coverage**: Investopedia + Bogleheads
- **Content Freshness**: Updated via ingestion pipeline
- **Accuracy**: Based on authoritative financial sources
- **Citation Rate**: 100% (all answers include sources)

## 🧪 Testing

### Unit Tests
```bash
# Run basic functionality tests
python -m pytest tests/

# Test RAG pipeline specifically
python -m pytest tests/test_rag_pipeline.py
```

### Integration Tests
```bash
# Test API endpoints
python -m pytest tests/test_api.py

# Test data ingestion
python -m pytest tests/test_ingestion.py
```

### Manual Testing
```bash
# Test with sample queries
python test_queries.py

# Performance benchmarking
python benchmark.py
```

## 🔍 Data Sources

### Investopedia Coverage
- **Investment Basics**: Stocks, bonds, mutual funds
- **Advanced Concepts**: Options, derivatives, futures
- **Financial Planning**: Retirement, taxes, estate planning
- **Market Analysis**: Technical analysis, market indicators

### Bogleheads Wiki Coverage
- **Index Investing**: Passive investment strategies
- **Portfolio Theory**: Modern portfolio theory, asset allocation
- **Retirement Planning**: Safe withdrawal rates, longevity
- **Tax Optimization**: Tax-efficient investing strategies

## 🚧 Advanced Features

### Semantic Chunking
- Intelligent text segmentation
- Context-aware chunk boundaries
- Overlapping chunks for context preservation

### Dynamic Thresholding
- Adaptive similarity thresholds
- Query-specific optimization
- Confidence-based filtering

### Multi-Source Synthesis
- Cross-source validation
- Contrasting viewpoints
- Comprehensive answer assembly

## 📝 Development Roadmap

### Phase 1: Core RAG System ✅
- [x] Basic RAG implementation
- [x] Investopedia integration
- [x] Bogleheads integration
- [x] FastAPI backend
- [x] Frontend integration

### Phase 2: Enhanced Features
- [ ] LLM-powered answer synthesis
- [ ] Real-time data updates
- [ ] Advanced query understanding
- [ ] Performance optimization

### Phase 3: Production Features
- [ ] Caching layer
- [ ] Monitoring and analytics
- [ ] A/B testing framework
- [ ] Scalability improvements

## 🤝 Contributing

### Adding New Data Sources
1. Implement scraper in `data_ingestion.py`
2. Add source-specific cleaning logic
3. Update metadata extraction
4. Test with sample queries

### Improving Answer Quality
1. Enhance `_generate_answer()` method
2. Implement better context synthesis
3. Add source validation
4. Improve confidence scoring

### Performance Optimization
1. Optimize embedding generation
2. Implement caching strategies
3. Reduce query latency
4. Scale vector operations

## 📄 License

This project is part of the Finance AI Assistant system and is provided for educational and demonstration purposes.

## 🆘 Troubleshooting

### Common Issues

#### API Connection Failed
```bash
# Check if the server is running
curl http://localhost:8000/health

# Restart the server
python education_agent.py
```

#### No Results Found
```bash
# Check database contents
curl http://localhost:8000/stats

# Reindex data
python data_ingestion.py
```

#### Slow Response Times
```bash
# Check system resources
htop

# Optimize chunk size
# Modify chunk_size parameter in _chunk_document()
```

### Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
python education_agent.py
```

### Database Reset
```bash
# Clear and rebuild database
rm -rf chroma_db/
python education_agent.py
```

---

**Note**: This education agent demonstrates advanced RAG capabilities for financial education. In production, consider additional security measures, monitoring, and scalability optimizations.
