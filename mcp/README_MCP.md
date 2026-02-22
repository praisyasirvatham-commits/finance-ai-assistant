# Finance Education Agent - MCP Server

Model Context Protocol (MCP) implementation for the Finance Education Agent with RAG capabilities.

## 🎯 Overview

This MCP server provides financial education capabilities through the Model Context Protocol, allowing AI assistants to access accurate, sourced financial information from Investopedia and Bogleheads wiki data.

## 🚀 Features

### MCP Tools
- **`query_financial_education`**: RAG-powered financial knowledge queries
- **`add_financial_document`**: Add new documents to knowledge base
- **`get_education_stats`**: Get knowledge base statistics
- **`search_by_topic`**: Search documents by specific topics
- **`get_financial_topics`**: List available financial topics

### MCP Resources
- **`finance://education/stats`**: Knowledge base statistics
- **`finance://education/topics`**: Available financial topics

### RAG Capabilities
- **Vector Search**: Semantic similarity matching
- **Source Citations**: Investopedia & Bogleheads wiki
- **Confidence Scoring**: Quality metrics for responses
- **Topic Classification**: Automatic content categorization
- **Difficulty Assessment**: Content complexity levels

## 📦 Installation

### 1. Install Dependencies
```bash
# Create virtual environment
python3 -m venv mcp_env
source mcp_env/bin/activate  # On Windows: mcp_env\Scripts\activate

# Install MCP requirements
pip install -r mcp_requirements.txt
```

### 2. Initialize Knowledge Base
```bash
# The server will automatically initialize with sample data
# Or run the data ingestion pipeline for more content
python data_ingestion.py
```

## 🎮 Usage

### Starting the MCP Server
```bash
# Run the MCP server
python mcp/mcp_server.py
```

### MCP Client Configuration

Add to your MCP client configuration (e.g., Claude Desktop, Cursor, etc.):

```json
{
  "mcpServers": {
    "finance-education": {
      "command": "python",
      "args": ["/path/to/finance-ai-assistant/mcp/mcp_server.py"],
      "cwd": "/path/to/finance-ai-assistant"
    }
  }
}
```

## 🔧 MCP Tools Reference

### query_financial_education
Query the financial education knowledge base using RAG.

**Parameters:**
- `query` (string, required): Financial question to search for
- `top_k` (integer, optional): Number of results (1-10, default: 5)
- `similarity_threshold` (number, optional): Minimum similarity (0.0-1.0, default: 0.0)

**Example:**
```json
{
  "tool": "query_financial_education",
  "arguments": {
    "query": "What is dollar cost averaging?",
    "top_k": 3,
    "similarity_threshold": 0.0
  }
}
```

**Response:**
```
Query: What is dollar cost averaging?

Answer: Based on the financial education resources I have access to:
Dollar-cost averaging (DCA) is an investment strategy that involves investing a fixed amount of money at regular intervals, regardless of the share price...

Confidence: 0.270

Sources:
1. Investopedia
   URL: https://www.investopedia.com/terms/d/dollarcostaveraging.asp
   Similarity: 0.270
   Topic: investment_strategy
   Difficulty: beginner
   Content: Dollar-cost averaging (DCA) is an investment strategy...
```

### add_financial_document
Add a new document to the knowledge base.

**Parameters:**
- `content` (string, required): Document content
- `source` (string, required): Source name
- `url` (string, required): Source URL
- `title` (string, optional): Document title
- `topic` (string, optional): Document topic
- `difficulty` (string, optional): Difficulty level (beginner/intermediate/advanced)

**Example:**
```json
{
  "tool": "add_financial_document",
  "arguments": {
    "content": "ETFs are investment funds that trade on stock exchanges...",
    "source": "Investopedia",
    "url": "https://www.investopedia.com/terms/e/etf.asp",
    "title": "Exchange-Traded Fund (ETF)",
    "topic": "investment_vehicles",
    "difficulty": "beginner"
  }
}
```

### get_education_stats
Get statistics about the knowledge base.

**Parameters:** None

**Response:**
```json
{
  "total_documents": 8,
  "topics": {
    "investment_strategy": 2,
    "basic_concepts": 1,
    "investment_vehicles": 1,
    "portfolio_management": 1,
    "portfolio_strategy": 1,
    "tax_optimization": 1,
    "retirement_income": 1
  },
  "difficulties": {
    "beginner": 5,
    "intermediate": 2,
    "advanced": 1
  },
  "sources": {
    "Investopedia": 5,
    "Bogleheads Wiki": 3
  },
  "embedding_model": "all-MiniLM-L6-v2",
  "collection_name": "financial_education"
}
```

### search_by_topic
Search documents by specific topic.

**Parameters:**
- `topic` (string, required): Topic to search for
- `limit` (integer, optional): Maximum results (1-50, default: 10)

**Example:**
```json
{
  "tool": "search_by_topic",
  "arguments": {
    "topic": "investing",
    "limit": 5
  }
}
```

### get_financial_topics
Get list of available financial topics.

**Parameters:** None

**Response:**
```json
[
  "basic_concepts",
  "investment_strategy",
  "investment_vehicles",
  "portfolio_management",
  "portfolio_strategy",
  "retirement_income",
  "tax_optimization"
]
```

## 📊 MCP Resources

### finance://education/stats
Access current knowledge base statistics.

**Usage:** Access as a standard MCP resource

### finance://education/topics
Access list of available financial topics.

**Usage:** Access as a standard MCP resource

## 🎯 Use Cases

### For AI Assistants
- **Financial Education**: Provide accurate, sourced answers to financial questions
- **Investment Guidance**: Explain investment concepts with real sources
- **Retirement Planning**: Offer retirement planning information
- **Tax Education**: Explain tax concepts and strategies

### For Financial Applications
- **Knowledge Base**: Integrate financial education into apps
- **Customer Support**: Provide accurate financial information
- **Educational Tools**: Build financial literacy applications
- **Research Assistant**: Support financial research tasks

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Configure database path
export CHROMA_DB_PATH="./chroma_db"

# Optional: Configure embedding model
export EMBEDDING_MODEL="all-MiniLM-L6-v2"

# Optional: Configure default parameters
export DEFAULT_TOP_K="5"
export DEFAULT_THRESHOLD="0.0"
```

### Custom Configuration
```python
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.mcp_server import MCPEducationConfig, MCPEducationAgent

config = MCPEducationConfig(
    persist_directory="./custom_db",
    max_results=7,
    default_threshold=0.1
)

agent = MCPEducationAgent(config)
```

## 🧪 Testing

### Test MCP Server
```bash
# Test with sample query
echo '{"jsonrpc": "2.0", "method": "tools/call", "params": {"name": "query_financial_education", "arguments": {"query": "What is an index fund?"}}, "id": 1}' | python mcp/mcp_server.py
```

### Test Individual Tools
```python
import asyncio
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.mcp_server import MCPEducationAgent

async def test():
    config = MCPEducationConfig()
    agent = MCPEducationAgent(config)
    await agent.agent.initialize()
    
    # Test query
    response = await agent._handle_query({
        "query": "What is dollar cost averaging?",
        "top_k": 3,
        "similarity_threshold": 0.0
    })
    
    print(response.content[0].text)

asyncio.run(test())
```

## 🚀 Production Deployment

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY mcp_requirements.txt .
RUN pip install -r mcp_requirements.txt

# Copy application
COPY . .

# Expose (MCP uses stdio, no port needed)
CMD ["python", "mcp/mcp_server.py"]
```

### Systemd Service
```ini
[Unit]
Description=Finance Education MCP Server
After=network.target

[Service]
Type=simple
User=finance
WorkingDirectory=/opt/finance-education
Environment=PATH=/opt/finance-education/venv/bin
ExecStart=/opt/finance-education/venv/bin/python mcp/mcp_server.py
Restart=always

[Install]
WantedBy=multi-user.target
```

## 🔍 Troubleshooting

### Common Issues

#### Server Won't Start
```bash
# Check dependencies
pip install -r mcp_requirements.txt

# Check database permissions
ls -la chroma_db/

# Test initialization
python -c "from education_agent import EducationAgent; import asyncio; asyncio.run(EducationAgent().initialize())"
```

#### No Results Found
```bash
# Check database contents
python -c "from education_agent import EducationAgent; import asyncio; agent = asyncio.run(EducationAgent()); print(agent.collection.count())"

# Lower similarity threshold
# Use similarity_threshold: 0.0 in queries
```

#### Memory Issues
```bash
# Monitor memory usage
htop

# Reduce batch size in data ingestion
# Modify chunk_size parameter in data_ingestion.py
```

### Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
python mcp/mcp_server.py
```

## 📈 Performance Optimization

### Vector Database Optimization
- Use persistent storage for embeddings
- Implement caching for frequent queries
- Consider larger embedding models for better accuracy

### Query Optimization
- Adjust similarity thresholds based on use case
- Implement query caching
- Use topic-based filtering when possible

### Resource Management
- Monitor memory usage with large document sets
- Implement document cleanup for outdated content
- Use batch processing for document ingestion

## 🔮 Future Enhancements

### Planned Features
- **Real-time Updates**: Live data ingestion from financial sources
- **Advanced Analytics**: Query analytics and usage patterns
- **Multi-language Support**: Support for international financial content
- **Custom Embeddings**: Domain-specific embedding models
- **Graph Integration**: Knowledge graph for concept relationships

### Integration Opportunities
- **Trading Platforms**: Real-time market data integration
- **Banking APIs**: Account-specific financial education
- **News Sources**: Live financial news integration
- **Educational Platforms**: LMS integration for financial literacy

## 📄 License

This MCP server is part of the Finance AI Assistant system and is provided for educational and demonstration purposes.

---

**Note**: This MCP server provides standardized access to financial education knowledge through the Model Context Protocol, enabling seamless integration with AI assistants and applications.
