# Portfolio Analysis Agent

Comprehensive portfolio management, analysis, and visualization system for financial planning and investment optimization.

## 🎯 Features

### 1. Portfolio Creation & Management
- **Multi-asset Support**: Stocks, bonds, ETFs, crypto, real estate, commodities
- **Flexible Configuration**: Risk tolerance, investment horizon, target allocations
- **Currency Support**: Multi-currency portfolio tracking
- **Sector Classification**: Industry and sector-based analysis

### 2. Portfolio Analysis
- **Performance Metrics**: Total return, annualized return, volatility
- **Risk Assessment**: Sharpe ratio, concentration risk, risk tolerance matching
- **Diversification Scoring**: 0-100 scale based on asset and sector diversity
- **Allocation Analysis**: Asset type and sector allocation breakdowns

### 3. Portfolio Management & Diversification
- **Rebalancing Recommendations**: Quarterly portfolio rebalancing suggestions
- **Risk-Based Allocation**: Recommendations based on risk tolerance
- **Concentration Analysis**: Identify over-concentrated positions
- **Diversification Optimization**: Suggestions for improving portfolio diversity

### 4. Portfolio Analysis Dashboard with Visualizations
- **Interactive Charts**: Pie charts for asset and sector allocation
- **Holdings Table**: Detailed portfolio holdings with values
- **Performance Metrics**: Real-time portfolio statistics
- **Risk Visualization**: Risk assessment and diversification scores
- **Responsive Design**: Works on desktop, tablet, and mobile

## 🚀 Quick Start

### 1. Setup Environment
```bash
cd workflows
python setup_portfolio.py
```

### 2. Start Portfolio Agent
```bash
source portfolio_venv/bin/activate
python portfolio_analysis_agent.py
```

### 3. Start Dashboard
```bash
source portfolio_venv/bin/activate
streamlit run portfolio_dashboard.py
```

### 4. Access Dashboard
Open http://localhost:8501 in your browser

## 📊 API Endpoints

### Portfolio Management
- **POST** `/portfolio/create` - Create new portfolio
- **GET** `/portfolios` - List all portfolios
- **GET** `/portfolio/{name}` - Get portfolio summary
- **DELETE** `/portfolio/{name}` - Delete portfolio

### Analysis
- **POST** `/portfolio/analyze` - Comprehensive portfolio analysis
- **GET** `/portfolio/{name}/dashboard` - Dashboard data

### System
- **GET** `/health` - Health check

## 🎯 Usage Examples

### Create Portfolio
```python
import requests

portfolio_data = {
    "name": "My Retirement Portfolio",
    "assets": [{
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "quantity": 100,
        "current_price": 150.0,
        "asset_type": "stock",
        "sector": "Technology"
    }],
    "total_contributions": 15000,
    "risk_tolerance": "moderate",
    "investment_horizon": 10
}

response = requests.post("http://localhost:8003/portfolio/create", json=portfolio_data)
```

### Analyze Portfolio
```python
response = requests.post("http://localhost:8003/portfolio/analyze", 
                        json={"portfolio_name": "My Retirement Portfolio"})

analysis = response.json()["analysis"]
print(f"Total Return: {analysis['total_return']:.2f}%")
print(f"Sharpe Ratio: {analysis['sharpe_ratio']:.3f}")
print(f"Diversification Score: {analysis['diversification_score']:.0f}/100")
```

## 📈 Dashboard Features

### Portfolio Overview
- Total portfolio value and asset count
- Risk tolerance and investment horizon
- Diversification score and primary asset type

### Visualizations
- **Asset Allocation Pie Chart**: Visual breakdown by asset type
- **Sector Allocation Pie Chart**: Industry diversification visualization
- **Holdings Table**: Detailed list of all portfolio assets

### Risk Analysis
- Volatility and Sharpe ratio metrics
- Concentration risk assessment
- Risk tolerance alignment analysis

### Recommendations
- Personalized portfolio optimization suggestions
- Rebalancing recommendations
- Diversification improvement ideas

## 🔧 Configuration

### Portfolio Settings
- **Risk Tolerance**: conservative, moderate, aggressive
- **Investment Horizon**: 1-50 years
- **Asset Types**: stock, bond, etf, crypto, realestate, commodities
- **Regions**: US, EU, Asia, Global
- **Currencies**: USD, EUR, GBP, JPY

### Analysis Parameters
- **Market Data**: Mock historical returns and volatility
- **Risk Metrics**: Standard deviation, Sharpe ratio
- **Diversification**: Asset type and sector scoring
- **Recommendations**: Risk-based and allocation-based

## 📊 Technical Details

### Data Models
- **Asset**: Individual holding with price, quantity, type
- **Portfolio**: Collection of assets with metadata
- **AnalysisResult**: Comprehensive analysis with metrics and recommendations

### Calculations
- **Portfolio Return**: (Current Value - Contributions) / Contributions
- **Volatility**: Weighted average of asset volatilities
- **Sharpe Ratio**: (Portfolio Return - Risk Free Rate) / Volatility
- **Diversification**: Asset type diversity (60%) + sector diversity (40%)

### API Response Format
```json
{
  "status": "success",
  "analysis": {
    "total_value": 25000.00,
    "total_return": 66.67,
    "annualized_return": 0.08,
    "volatility": 0.15,
    "sharpe_ratio": 0.400,
    "diversification_score": 75.0,
    "risk_metrics": {
      "concentration_risk": "Medium",
      "max_allocation": 35.0,
      "risk_level": "Medium",
      "risk_tolerance_match": "Good Match"
    },
    "recommendations": [
      "Consider diversifying across different asset types",
      "Review and rebalance your portfolio quarterly"
    ],
    "visualizations": {
      "asset_allocation_chart": {...},
      "holdings_table": {...}
    }
  }
}
```

## 🛠️ Development

### File Structure
```
workflows/
├── portfolio_analysis_agent.py    # FastAPI backend
├── portfolio_dashboard.py        # Streamlit frontend
├── portfolio_requirements.txt   # Python dependencies
├── setup_portfolio.py          # Setup script
└── README_PORTFOLIO.md        # This documentation
```

### Dependencies
- **Backend**: FastAPI, Uvicorn, Pydantic
- **Frontend**: Streamlit, Plotly, Pandas
- **Analysis**: NumPy, Requests
- **Visualization**: Plotly Express for interactive charts

## 🔍 Troubleshooting

### Common Issues
- **Port Conflicts**: Ensure ports 8003 and 8501 are available
- **Import Errors**: Run setup script to install dependencies
- **Connection Issues**: Check if Portfolio Agent is running on port 8003

### Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
python portfolio_analysis_agent.py
```

## 📈 Performance

### Scalability
- **Portfolio Storage**: In-memory (can be extended to database)
- **Calculation Speed**: Real-time analysis for portfolios up to 100 assets
- **Concurrent Users**: Multiple users supported via FastAPI

### Security
- **Input Validation**: Pydantic models for API validation
- **Error Handling**: Comprehensive error responses
- **Data Privacy**: No external data storage required

## 🚀 Future Enhancements

### Planned Features
- **Historical Data Integration**: Real market data APIs
- **Portfolio Optimization**: Mean-variance optimization algorithms
- **Backtesting**: Historical performance analysis
- **Export Features**: PDF reports, CSV export
- **Multi-User Support**: User authentication and portfolio sharing

### Integration Opportunities
- **Broker APIs**: Direct portfolio synchronization
- **Market Data Feeds**: Real-time price updates
- **Tax Calculations**: Cost basis and tax impact analysis
- **Goal Planning**: Retirement and savings goal tracking
