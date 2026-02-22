# Portfolio Analysis MCP Server

Comprehensive portfolio management and analysis system with real-time market data, available through the Model Context Protocol (MCP).

## 🎯 Features

### MCP Tools Available

#### Portfolio Management
- **`create_portfolio`** - Create investment portfolios with real-time market data
- **`analyze_portfolio`** - Comprehensive portfolio analysis with risk metrics
- **`update_portfolio_prices`** - Update portfolio with current market prices
- **`get_portfolio_summary`** - Get portfolio holdings and summary
- **`list_portfolios`** - List all available portfolios
- **`delete_portfolio`** - Remove portfolios

#### Market Data
- **`get_real_time_quote`** - Real-time market data for any symbol
- **`get_market_overview`** - Major market indices (S&P 500, NASDAQ, etc.)
- **`search_symbols`** - Search for stock symbols by company name

### MCP Resources Available

- **`portfolio://portfolios`** - List all portfolios with metadata
- **`portfolio://market-overview`** - Current market indices and overview
- **`portfolio://analysis/{name}`** - Detailed analysis for specific portfolio

## 🚀 Quick Start

### 1. Setup Environment
```bash
cd workflows
python setup_portfolio_mcp.py
```

### 2. Start MCP Server
```bash
source portfolio_mcp_venv/bin/activate
python portfolio_mcp_server.py
```

### 3. Test MCP Server
```bash
# Demo mode
source portfolio_mcp_venv/bin/activate
python portfolio_mcp_client.py demo

# Interactive mode
source portfolio_mcp_venv/bin/activate
python portfolio_mcp_client.py interactive
```

## 📊 MCP Client Configuration

Add to your MCP client configuration:

```json
{
  "mcpServers": {
    "portfolio-analysis": {
      "command": "python",
      "args": ["/path/to/finance-ai-assistant/workflows/portfolio_mcp_server.py"],
      "cwd": "/path/to/finance-ai-assistant/workflows"
    }
  }
}
```

## 🛠️ Tool Usage Examples

### Create Portfolio
```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "create_portfolio",
    "arguments": {
      "name": "Tech Growth Portfolio",
      "assets": [
        {
          "symbol": "AAPL",
          "name": "Apple Inc.",
          "quantity": 100,
          "asset_type": "stock",
          "sector": "Technology"
        },
        {
          "symbol": "MSFT",
          "name": "Microsoft Corporation", 
          "quantity": 50,
          "asset_type": "stock",
          "sector": "Technology"
        }
      ],
      "risk_tolerance": "moderate",
      "investment_horizon": 10
    }
  },
  "id": 1
}
```

### Analyze Portfolio
```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "analyze_portfolio",
    "arguments": {
      "portfolio_name": "Tech Growth Portfolio"
    }
  },
  "id": 2
}
```

### Get Real-Time Quote
```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "get_real_time_quote",
    "arguments": {
      "symbol": "AAPL"
    }
  },
  "id": 3
}
```

### Market Overview
```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "get_market_overview",
    "arguments": {}
  },
  "id": 4
}
```

## 📈 Real-Time Market Data Integration

### Data Sources
- **Yahoo Finance** (Free) - Primary source, no API key required
- **Finnhub** (Free tier: 60/minute) - Backup for real-time data
- **Alpha Vantage** (Free tier: 5/minute) - Economic indicators
- **Vfinance** (Free tier) - Comprehensive market analytics

### Features
- **Automatic Failover** - Switches between APIs if one fails
- **Rate Limiting** - Intelligent API call management
- **Real-Time Updates** - Live price feeds for portfolio assets
- **Beta Integration** - Uses real beta values in risk calculations
- **Market Data Caching** - Reduces API calls and improves performance

## 🔧 Configuration

### Environment Variables
```bash
# Optional API keys for enhanced data
FINNHUB_API_KEY=your_finnhub_key
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key
VFINANCE_API_KEY=your_vfinance_key

# Server configuration
PORTFOLIO_API_PORT=8004  # If running HTTP version
LOG_LEVEL=INFO
```

### Portfolio Types Supported
- **stocks** - Common stocks and ETFs
- **bonds** - Government and corporate bonds
- **etfs** - Exchange-traded funds
- **crypto** - Cryptocurrencies
- **realestate** - Real estate investments
- **commodities** - Gold, oil, agricultural products

## 📊 Analysis Capabilities

### Risk Metrics
- **Portfolio Volatility** - Weighted average of asset volatilities
- **Sharpe Ratio** - Risk-adjusted returns using real-time rates
- **Beta Analysis** - Market sensitivity calculations
- **Diversification Score** - Asset and sector diversity scoring

### Performance Metrics
- **Total Return** - Portfolio performance over time
- **Annualized Return** - Yearly performance metrics
- **Asset Allocation** - Breakdown by type and sector
- **Concentration Risk** - Identify over-weighted positions

### Recommendations
- **Rebalancing** - Quarterly portfolio rebalancing suggestions
- **Risk Alignment** - Match portfolio to risk tolerance
- **Diversification** - Improve portfolio diversity
- **Optimization** - Asset allocation recommendations

## 🔍 Interactive Client Commands

When running `python portfolio_mcp_client.py interactive`:

```bash
# Create portfolio
portfolio-mcp> create '{"name": "My Portfolio", "assets": [{"symbol": "AAPL", "quantity": 100, "asset_type": "stock"}]}'

# Analyze portfolio
portfolio-mcp> analyze My Portfolio

# Get real-time quote
portfolio-mcp> quote AAPL

# Market overview
portfolio-mcp> market

# Search symbols
portfolio-mcp> search Tesla

# List portfolios
portfolio-mcp> list

# Get portfolio summary
portfolio-mcp> summary My Portfolio

# Update prices
portfolio-mcp> update My Portfolio

# Delete portfolio
portfolio-mcp> delete My Portfolio

# List tools
portfolio-mcp> tools

# List resources
portfolio-mcp> resources

# Read resource
portfolio-mcp> read portfolio://portfolios
```

## 🔗 Integration Examples

### With Claude Desktop
```json
{
  "mcpServers": {
    "portfolio-analysis": {
      "command": "python",
      "args": ["/Users/username/finance-ai-assistant/workflows/portfolio_mcp_server.py"],
      "cwd": "/Users/username/finance-ai-assistant/workflows"
    }
  }
}
```

### With Cursor IDE
```json
{
  "mcpServers": {
    "portfolio-analysis": {
      "command": "python",
      "args": ["/path/to/finance-ai-assistant/workflows/portfolio_mcp_server.py"],
      "cwd": "/path/to/finance-ai-assistant/workflows"
    }
  }
}
```

## 🛠️ Development

### File Structure
```
workflows/
├── portfolio_mcp_server.py      # MCP server implementation
├── portfolio_mcp_client.py       # MCP client examples
├── portfolio_analysis_agent.py   # Core portfolio analysis logic
├── market_data_service.py      # Real-time market data integration
├── portfolio_requirements.txt    # Python dependencies
├── setup_portfolio_mcp.py      # Setup script
├── portfolio_dashboard.py        # Streamlit dashboard
└── README_PORTFOLIO_MCP.md    # This documentation
```

### Dependencies
- **MCP Protocol**: Model Context Protocol server implementation
- **Real-Time Data**: Multiple financial API integrations
- **Portfolio Analysis**: Risk metrics, diversification scoring
- **Async Operations**: Full async/await support

## 🔍 Troubleshooting

### Common Issues
- **Port Conflicts**: Ensure stdio communication is properly configured
- **API Rate Limits**: Check API key configuration and usage
- **Import Errors**: Run setup script to install dependencies
- **Market Data**: Yahoo Finance works without API keys as fallback

### Debug Mode
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
python portfolio_mcp_server.py
```

## 🚀 Future Enhancements

### Planned Features
- **Historical Analysis** - Portfolio performance over time periods
- **Backtesting** - Historical strategy testing
- **Optimization Algorithms** - Mean-variance portfolio optimization
- **Tax Calculations** - Cost basis and tax impact
- **Goal Planning** - Retirement and savings goal tracking
- **Export Features** - PDF reports, CSV export
- **Multi-Currency** - Support for international portfolios

### Integration Opportunities
- **Broker APIs** - Direct portfolio synchronization
- **Tax Software** - Integration with tax preparation tools
- **Financial Planning** - Goal-based investment planning
- **Risk Management** - Advanced risk modeling and scenario analysis
