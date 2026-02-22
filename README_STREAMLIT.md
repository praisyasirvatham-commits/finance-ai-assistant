# Finance AI Assistant - Streamlit UI

A modern, interactive web interface for the Finance AI Assistant multi-agent system with RAG-powered Education Agent.

## 🎯 Features

### Interactive Streamlit Interface
- **Real-time Agent Status**: Live status indicators for all 6 agents
- **Query Processing**: Advanced input with parameter controls
- **RAG Integration**: Live connection to Education Agent API
- **Visual Feedback**: Progress indicators and animations
- **Responsive Design**: Works on desktop and mobile

### Enhanced User Experience
- **Parameter Controls**: Adjust top_k and similarity threshold
- **Agent Coordination**: Visual step-by-step processing
- **Source Display**: Clickable links with similarity scores
- **System Monitoring**: Live API health checks
- **Quick Actions**: Test buttons and refresh options

## 🚀 Quick Start

### 1. Install Dependencies
```bash
# Create virtual environment
python3 -m venv streamlit_env

# Activate environment
source streamlit_env/bin/activate  # On Windows: streamlit_env\Scripts\activate

# Install Streamlit requirements
pip install -r streamlit_requirements.txt
```

### 2. Start Education Agent
```bash
# In one terminal, start the RAG backend
source venv/bin/activate
python education_agent.py
```

### 3. Launch Streamlit App
```bash
# In another terminal, start the UI
source streamlit_env/bin/activate
streamlit run app.py
```

### 4. Open in Browser
Navigate to `http://localhost:8501`

## 🎮 How to Use

### Main Interface
1. **Enter Query**: Type your financial question in the text area
2. **Adjust Parameters**: 
   - **Top Results**: Number of documents to retrieve (1-10)
   - **Similarity Threshold**: Minimum similarity score (0.0-1.0)
   - **Use RAG System**: Toggle for real/simulated responses
3. **Process Query**: Click "🚀 Process Query" button

### Sidebar Features
- **Agent Status**: Live indicators for all 6 agents
- **System Stats**: Document count and API health
- **Quick Actions**: Test RAG system and refresh status

### Query Examples
Try these sample queries:
- "What is dollar cost averaging?"
- "How does compound interest work?"
- "Explain index funds"
- "What is the 4% rule?"
- "How should I start investing for retirement?"

## 🔧 Technical Features

### RAG Integration
- **Live API Calls**: Real-time connection to Education Agent
- **Error Handling**: Graceful fallbacks and error messages
- **Response Formatting**: Rich display of sources and confidence
- **Parameter Passing**: Dynamic threshold and result count

### Multi-Agent Simulation
- **Visual Coordination**: Step-by-step agent processing
- **Intelligent Routing**: Query analysis for agent selection
- **Response Synthesis**: Final coordinated response
- **Status Tracking**: Real-time agent status updates

### UI/UX Enhancements
- **Custom CSS**: Professional styling and animations
- **Responsive Layout**: Multi-column design
- **Interactive Elements**: Buttons, sliders, and toggles
- **Loading States**: Spinners and progress indicators
- **Error Messages**: Clear and helpful error display

## 📊 API Integration

### Education Agent Endpoints
- **Health Check**: `GET http://localhost:8001/health`
- **Query**: `POST http://localhost:8001/query`
- **Stats**: `GET http://localhost:8001/stats`

### Request Format
```json
{
    "query": "What is dollar cost averaging?",
    "top_k": 3,
    "similarity_threshold": 0.0
}
```

### Response Format
```json
{
    "answer": "Dollar-cost averaging (DCA) is an investment strategy...",
    "sources": [
        {
            "content": "Dollar-cost averaging (DCA) is an investment strategy...",
            "source": "Investopedia",
            "url": "https://www.investopedia.com/terms/d/dollarcostaveraging.asp",
            "similarity": 0.2700304388999939,
            "topic": "investment_strategy",
            "difficulty": "beginner"
        }
    ],
    "confidence": 0.2700304388999939
}
```

## 🎨 Customization

### Styling
The app uses custom CSS for:
- **Agent Cards**: Gradient backgrounds with hover effects
- **Status Indicators**: Animated pulse effects
- **RAG Responses**: Highlighted answer sections
- **Responsive Layout**: Mobile-friendly design

### Configuration
Modify these variables in `app.py`:
- `API_BASE_URL`: Change Education Agent endpoint
- `DEFAULT_TOP_K`: Default number of results
- `DEFAULT_THRESHOLD`: Default similarity threshold

## 🐛 Troubleshooting

### Common Issues

#### Education Agent Not Connected
```bash
# Check if agent is running
curl http://localhost:8001/health

# Start the agent
source venv/bin/activate
python education_agent.py
```

#### Streamlit Not Starting
```bash
# Check dependencies
pip install -r streamlit_requirements.txt

# Clear cache
streamlit cache clear

# Restart with specific port
streamlit run app.py --server.port 8502
```

#### Query Not Working
```bash
# Test API directly
curl -X POST http://localhost:8001/query \
  -H "Content-Type: application/json" \
  -d '{"query":"test","top_k":3,"similarity_threshold":0.0}'
```

## 🚀 Production Deployment

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY streamlit_requirements.txt .
RUN pip install -r streamlit_requirements.txt

# Copy app
COPY app.py .

# Expose port
EXPOSE 8501

# Run Streamlit
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

### Cloud Deployment
- **Streamlit Cloud**: Direct deployment from GitHub
- **Heroku**: Using Streamlit template
- **AWS**: EC2 instance with Docker
- **Azure**: App Service with container

## 📱 Mobile Support

The Streamlit interface is fully responsive:
- **Touch-Friendly**: Large buttons and controls
- **Readable Text**: Optimized font sizes
- **Compact Layout**: Efficient use of screen space
- **Fast Loading**: Optimized for mobile networks

## 🔮 Future Enhancements

### Planned Features
- **Real-time Charts**: Investment portfolio visualizations
- **File Upload**: Document analysis capabilities
- **User Profiles**: Personalized query history
- **Advanced Filters**: Topic and difficulty filtering
- **Export Options**: PDF and CSV report generation

### Integration Opportunities
- **Trading APIs**: Real market data integration
- **Banking APIs**: Account aggregation
- **News APIs**: Live financial news feeds
- **Calculator Tools**: Built-in financial calculators

---

**Note**: This Streamlit interface provides a modern, interactive way to experience the Finance AI Assistant with real RAG capabilities and multi-agent coordination.
