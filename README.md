# Finance AI Assistant - Multi-Agent Orchestration System

A comprehensive finance AI assistant with intelligent workflow routing, multi-agent coordination, and real LLM integration for handling various financial tasks and queries.

## 🚀 Features

### 🧠 CrewAI Orchestrator
**Intelligent Workflow Router** that coordinates multiple specialized agents:

#### 1. **Education Agent** 🎓
- **Role**: Finance Education Expert
- **Handles**: General financial education queries
- **Capabilities**: Investment basics, financial literacy, risk management
- **LLM Integration**: Google Gemini/OpenAI GPT + RAG

#### 2. **Portfolio Analysis Agent** 📊
- **Role**: Portfolio Analysis Specialist  
- **Handles**: Portfolio reviews and optimization
- **Capabilities**: Risk analysis, diversification, performance tracking
- **LLM Integration**: Google Gemini/OpenAI GPT

#### 3. **Market Insights Agent** 📈
- **Role**: Market Insights Analyst
- **Handles**: Market analysis and trend insights
- **Capabilities**: Real-time data, technical analysis, market sentiment
- **LLM Integration**: Google Gemini/OpenAI GPT

#### 4. **Financial Planning Agent** 🎯
- **Role**: Financial Planning Advisor
- **Handles**: Goal setting and retirement planning
- **Capabilities**: Goal setting, retirement planning, budget optimization
- **LLM Integration**: Google Gemini/OpenAI GPT

#### 5. **Orchestrator Agent** 🤖
- **Role**: Finance Orchestrator
- **Handles**: Agent coordination and response synthesis
- **Capabilities**: Multi-agent coordination, response synthesis, task management
- **LLM Integration**: Google Gemini/OpenAI GPT

### � Intelligent Workflow Architecture

**Complete Processing Pipeline:**
```
User Query → Workflow Router → Appropriate Agent(s) → RAG Retrieval → LLM Processing → Response Generation → User Interface
```

#### **1. User Query → Workflow Router** �
- **Intelligent Classification**: Keyword-based query routing
- **Multi-Agent Support**: Can route to multiple agents simultaneously
- **Default Fallback**: Routes to education agent if no match

#### **2. Workflow Router → Appropriate Agent(s)** 🤖
- **Dynamic Selection**: Routes to Education, Portfolio, Market, or Planning agents
- **Multi-Agent Coordination**: Multiple agents can work on complex queries
- **Specialized Expertise**: Each agent has domain-specific knowledge

#### **3. Appropriate Agent(s) → RAG Retrieval** 📚
- **Context Integration**: RAG system for education queries
- **Knowledge Base**: Connected to localhost:8002 vector database
- **Enhanced Responses**: Combines retrieved knowledge with LLM processing

#### **4. RAG Retrieval → LLM Processing** 🧠
- **Multi-LLM Support**: Google Gemini (primary) + OpenAI GPT (fallback)
- **Real Intelligence**: Actual LLM-powered responses (not mock)
- **Error Handling**: Graceful fallback when APIs unavailable

#### **5. LLM Processing → Response Generation** 💬
- **CrewAI Orchestration**: Agents work together via CrewAI framework
- **Response Synthesis**: Orchestrator combines agent outputs
- **Context Integration**: Merges RAG context with agent responses

#### **6. Response Generation → User Interface** 🖥️
- **Rich Display**: Streamlit interface with agent attribution
- **LLM Attribution**: Shows which LLM provided responses
- **Agent Tracking**: Displays which specialists participated

### 🌐 Streamlit Web Interface

#### **Main Features**
- **🧠 CrewAI Toggle**: Switch between orchestrated and fallback processing
- **📚 RAG Integration**: Toggle knowledge base retrieval
- **🤖 LLM Display**: Shows active LLM (Gemini/GPT/Mock)
- **📊 Agent Attribution**: Displays participating specialists
- **🔧 Configuration**: Top-k results, similarity thresholds

#### **Portfolio Analysis Integration**
- **📈 MCP Server**: Model Context Protocol for portfolio tools
- **📊 Real-time Data**: Market data integration
- **💼 Portfolio Management**: Create, analyze, optimize portfolios

## 🛠️ Technology Stack

### **Core Framework**
- **🤖 CrewAI**: Multi-agent orchestration framework
- **🧠 Google Gemini**: Primary LLM (gemini-2.0-flash)
- **🤖 OpenAI GPT**: Fallback LLM (gpt-3.5-turbo)
- **📚 RAG System**: Vector database for knowledge retrieval
- **🌐 Streamlit**: Web interface framework

### **Integration Components**
- **🔄 LiteLLM**: LLM provider abstraction layer
- **📡 MCP Protocol**: Model Context Protocol for tool integration
- **🗄️ ChromaDB**: Vector database for RAG
- **🌐 FastAPI**: RAG education backend
- **📊 Market APIs**: Real-time financial data sources

### **Dependencies**
```
crewai>=1.9.3
streamlit>=1.28.0
google-generativeai>=0.8.6
openai>=1.83.0
litellm>=1.81.13
requests>=2.31.0
pandas>=2.0.0
numpy>=1.24.0
```

## 📁 Project Structure

```
finance-ai-assistant/
├── 📄 README.md                    # Updated documentation
├── 🌐 app.py                       # Streamlit web interface
├── 🧠 finance_orchestrator.py     # CrewAI orchestration system
├── 🎓 education_agent.py           # RAG education backend
├── 📊 workflows/                   # Portfolio analysis tools
│   ├── 🤖 portfolio_mcp_server.py  # MCP portfolio server
│   ├── � market_data_service.py   # Real-time market data
│   └── � portfolio_dashboard.py    # Portfolio management UI
├── 📁 mcp/                        # General MCP server
│   ├── 🤖 mcp_server.py            # MCP server implementation
│   └── 📋 mcp_requirements.txt     # MCP dependencies
├── � chroma_db/                   # Vector database storage
├── � streamlit_env/               # Python virtual environment
├── � requirements.txt             # Python dependencies
├── � .env                        # Environment variables (API keys)
└── 📁 logs/                        # Application logs
```

## 🚀 Getting Started

### **1. Environment Setup**
```bash
# Clone repository
git clone <repository-url>
cd finance-ai-assistant

# Create virtual environment
python -m venv streamlit_env
source streamlit_env/bin/activate  # On Windows: streamlit_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### **2. LLM Configuration**
```bash
# Option 1: Google Gemini (Recommended)
export GEMINI_API_KEY='your-gemini-api-key'

# Option 2: OpenAI GPT (Fallback)
export OPENAI_API_KEY='your-openai-api-key'

# Option 3: Use mock responses (no API key needed)
# Leave both unset for mock mode
```

### **3. Start Services**
```bash
# Start RAG education service (terminal 1)
python education_agent.py

# Start Streamlit app (terminal 2)
streamlit run app.py --server.port 8503
```

### **4. Access Interface**
- **Main App**: http://localhost:8503
- **RAG Service**: http://localhost:8002
- **Portfolio MCP**: Integrated in sidebar

## 🎯 Use Cases & Examples

### **Financial Education** 🎓
```python
query = "What is dollar cost averaging?"
# Routes: Education Agent → RAG Retrieval → LLM Processing → Response
```

### **Portfolio Analysis** 📊
```python
query = "How should I diversify my portfolio?"
# Routes: Portfolio Agent → LLM Processing → Response
```

### **Market Insights** 📈
```python
query = "What are current market trends?"
# Routes: Market Agent → LLM Processing → Response
```

### **Financial Planning** 🎯
```python
query = "How much should I save for retirement?"
# Routes: Planning Agent → LLM Processing → Response
```

### **Multi-Agent Coordination** 🤖
```python
query = "Should I invest in stocks for retirement?"
# Routes: Education + Portfolio + Planning Agents → LLM Processing → Synthesized Response
```

## 🔧 Configuration Options

### **Streamlit Interface Controls**
- **🧠 Use CrewAI Orchestrator**: Toggle intelligent routing
- **� Use RAG System**: Enable knowledge base retrieval
- **📊 Top Results**: Control RAG retrieval count (1-10)
- **🎯 Similarity Threshold**: Fine-tune RAG matching (0.0-1.0)

### **LLM Provider Selection**
- **Priority Order**: Gemini → OpenAI GPT → Mock Responses
- **Automatic Fallback**: Seamless switching on API errors
- **Quota Management**: Handles rate limits gracefully

### **Agent Behavior**
- **Verbose Mode**: Toggle agent processing logs
- **Delegation**: Agents can delegate to orchestrator
- **Context Sharing**: RAG context integrated across agents

## 📊 System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                     │
│                 (Streamlit Web App)                      │
├─────────────────────────────────────────────────────────────┤
│                 CrewAI Orchestrator                      │
│          (Workflow Router + Agent Coordination)            │
├─────────────────────────────────────────────────────────────┤
│  Education  │ Portfolio  │ Market  │ Planning  │      │
│  Agent      │ Agent      │ Agent   │ Agent     │ Agent │      │
│  (RAG+LLM)  │ (LLM)      │ (LLM)   │ (LLM)     │ (LLM)  │
├─────────────────────────────────────────────────────────────┤
│                   LLM Provider Layer                      │
│        Google Gemini │ OpenAI GPT │ Mock Responses          │
├─────────────────────────────────────────────────────────────┤
│                Knowledge & Data Layer                     │
│      RAG System    │ Market APIs  │ Portfolio Tools        │
│   (ChromaDB)     │ (Real-time)   │ (MCP Protocol)         │
└─────────────────────────────────────────────────────────────┘
```

## 🔮 Advanced Features

### **Multi-LLM Support**
- **Google Gemini**: Primary LLM with fast responses
- **OpenAI GPT**: Reliable fallback option
- **Mock Responses**: Testing and development mode
- **Automatic Switching**: Based on availability and quotas

### **RAG Integration**
- **Vector Database**: ChromaDB for semantic search
- **Knowledge Retrieval**: Context-aware responses
- **Similarity Matching**: Configurable threshold
- **Top-k Selection**: Control result count

### **MCP Protocol Support**
- **Portfolio Tools**: Specialized financial analysis
- **Market Data**: Real-time price feeds
- **Tool Integration**: Extensible plugin system
- **Standardized Interface**: Model Context Protocol

## 🚨 Error Handling & Reliability

### **Graceful Degradation**
- **API Errors**: Automatic fallback to alternative LLMs
- **Rate Limits**: Quota management and retry logic
- **Network Issues**: Mock responses when services unavailable
- **Always Available**: System works even without external APIs

### **Monitoring & Logging**
- **LLM Attribution**: Shows which provider responded
- **Agent Tracking**: Displays participating specialists
- **Performance Metrics**: Response times and success rates
- **Error Reporting**: Detailed error messages and recovery

## 🤝 Contributing

This project demonstrates advanced AI orchestration concepts. Contributions welcome for:
- **New Agent Types**: Tax, insurance, crypto specialists
- **LLM Providers**: Claude, Anthropic, local models
- **Data Sources**: Additional market data providers
- **UI Improvements**: Enhanced visualizations and interactions

## 📄 License

Educational and demonstration purposes. Free to use and modify.

---

**Note**: This is a production-ready multi-agent system with real LLM integration. Unlike typical demos, this system provides actual intelligent responses through Google Gemini/OpenAI GPT with graceful fallback to ensure reliability.
