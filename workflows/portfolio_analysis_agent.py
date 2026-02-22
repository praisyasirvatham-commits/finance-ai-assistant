"""
Portfolio Analysis Agent
Comprehensive portfolio management, analysis, and visualization system
"""

import asyncio
import json
import logging
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
from pathlib import Path
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Asset:
    """Represents a single asset in portfolio"""
    symbol: str
    name: str
    quantity: float
    current_price: float
    asset_type: str  # stock, bond, etf, crypto, etc.
    sector: str = ""
    region: str = "US"
    currency: str = "USD"
    
    @property
    def market_value(self) -> float:
        return self.quantity * self.current_price

@dataclass
class Portfolio:
    """Represents a user's investment portfolio"""
    name: str
    assets: List[Asset]
    created_date: datetime
    last_updated: datetime
    total_contributions: float = 0.0
    risk_tolerance: str = "moderate"  # conservative, moderate, aggressive
    investment_horizon: int = 10  # years
    
    @property
    def total_value(self) -> float:
        return sum(asset.market_value for asset in self.assets)
    
    @property
    def asset_allocation(self) -> Dict[str, float]:
        """Calculate allocation by asset type"""
        allocation = {}
        total = self.total_value
        if total == 0:
            return allocation
            
        for asset in self.assets:
            allocation[asset.asset_type] = allocation.get(asset.asset_type, 0) + asset.market_value
        return {k: (v/total)*100 for k, v in allocation.items()}
    
    @property
    def sector_allocation(self) -> Dict[str, float]:
        """Calculate allocation by sector"""
        allocation = {}
        total = self.total_value
        if total == 0:
            return allocation
            
        for asset in self.assets:
            if asset.sector:
                allocation[asset.sector] = allocation.get(asset.sector, 0) + asset.market_value
        return {k: (v/total)*100 for k, v in allocation.items()}

@dataclass
class AnalysisResult:
    """Results of portfolio analysis"""
    portfolio: Portfolio
    total_value: float
    total_return: float
    annualized_return: float
    volatility: float
    sharpe_ratio: float
    diversification_score: float
    risk_metrics: Dict[str, Any]
    recommendations: List[str]
    analysis_date: datetime
    visualizations: Dict[str, Any]

class PortfolioAnalysisAgent:
    """Main portfolio analysis agent with real-time market data"""
    
    def __init__(self):
        self.portfolios: Dict[str, Portfolio] = {}
        self.market_integration = MarketDataIntegration()
        self.market_data: Dict[str, Dict] = {}  # Cached market data
        self._initialize_market_data()
    
    def _initialize_market_data(self):
        """Initialize mock market data for analysis"""
        # Mock historical returns and volatility data
        self.market_data = {
            "stocks": {"avg_return": 0.10, "volatility": 0.20, "risk_free_rate": 0.02},
            "bonds": {"avg_return": 0.05, "volatility": 0.08, "risk_free_rate": 0.02},
            "etfs": {"avg_return": 0.08, "volatility": 0.15, "risk_free_rate": 0.02},
            "crypto": {"avg_return": 0.15, "volatility": 0.60, "risk_free_rate": 0.02},
            "realestate": {"avg_return": 0.07, "volatility": 0.12, "risk_free_rate": 0.02},
            "commodities": {"avg_return": 0.06, "volatility": 0.25, "risk_free_rate": 0.02}
        }
    
    async def create_portfolio(self, portfolio_data: Dict[str, Any]) -> Portfolio:
        """Create a new portfolio from user input with real-time market data"""
        try:
            # Get symbols from portfolio data
            symbols = [asset["symbol"] for asset in portfolio_data.get("assets", [])]
            
            # Fetch real-time market data
            if symbols:
                market_prices = await self.market_integration.update_portfolio_prices(symbols)
                logger.info(f"Updated prices for {len(symbols)} symbols")
            
            # Parse assets with real-time prices
            assets = []
            for asset_data in portfolio_data.get("assets", []):
                symbol = asset_data["symbol"]
                
                # Use real-time price if available, otherwise use provided price
                current_price = market_prices.get(symbol, float(asset_data.get("current_price", 0)))
                
                asset = Asset(
                    symbol=symbol,
                    name=asset_data["name"],
                    quantity=float(asset_data["quantity"]),
                    current_price=current_price,
                    asset_type=asset_data["asset_type"],
                    sector=asset_data.get("sector", ""),
                    region=asset_data.get("region", "US"),
                    currency=asset_data.get("currency", "USD")
                )
                assets.append(asset)
            
            # Create portfolio
            portfolio = Portfolio(
                name=portfolio_data["name"],
                assets=assets,
                created_date=datetime.fromisoformat(portfolio_data.get("created_date", datetime.now().isoformat())),
                last_updated=datetime.now(),
                total_contributions=float(portfolio_data.get("total_contributions", 0)),
                risk_tolerance=portfolio_data.get("risk_tolerance", "moderate"),
                investment_horizon=int(portfolio_data.get("investment_horizon", 10))
            )
            
            self.portfolios[portfolio.name] = portfolio
            logger.info(f"Created portfolio: {portfolio.name} with {len(assets)} assets")
            
            return portfolio
            
        except Exception as e:
            logger.error(f"Error creating portfolio: {e}")
            raise ValueError(f"Invalid portfolio data: {e}")
    
    async def analyze_portfolio(self, portfolio_name: str) -> AnalysisResult:
        """Perform comprehensive portfolio analysis"""
        if portfolio_name not in self.portfolios:
            raise ValueError(f"Portfolio '{portfolio_name}' not found")
        
        portfolio = self.portfolios[portfolio_name]
        
        # Calculate basic metrics
        total_value = portfolio.total_value
        total_return = self._calculate_total_return(portfolio)
        
        # Calculate portfolio metrics
        portfolio_return, portfolio_volatility = self._calculate_portfolio_metrics(portfolio)
        sharpe_ratio = self._calculate_sharpe_ratio(portfolio_return, portfolio_volatility)
        diversification_score = self._calculate_diversification_score(portfolio)
        
        # Risk analysis
        risk_metrics = self._analyze_risk(portfolio)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(portfolio, risk_metrics, diversification_score)
        
        # Create visualizations data
        visualizations = self._create_visualizations(portfolio)
        
        result = AnalysisResult(
            portfolio=portfolio,
            total_value=total_value,
            total_return=total_return,
            annualized_return=portfolio_return,
            volatility=portfolio_volatility,
            sharpe_ratio=sharpe_ratio,
            diversification_score=diversification_score,
            risk_metrics=risk_metrics,
            recommendations=recommendations,
            analysis_date=datetime.now(),
            visualizations=visualizations
        )
        
        logger.info(f"Analyzed portfolio: {portfolio_name}")
        return result
    
    def _calculate_total_return(self, portfolio: Portfolio) -> float:
        """Calculate total portfolio return"""
        if portfolio.total_contributions == 0:
            return 0.0
        return ((portfolio.total_value - portfolio.total_contributions) / portfolio.total_contributions) * 100
    
    def _calculate_portfolio_metrics(self, portfolio: Portfolio) -> Tuple[float, float]:
        """Calculate portfolio expected return and volatility using real-time market data"""
        if not portfolio.assets:
            return 0.0, 0.0
        
        # Get real-time market data for portfolio assets
        symbols = [asset.symbol for asset in portfolio.assets]
        market_metrics = asyncio.run(self.market_integration.get_portfolio_metrics(symbols))
        
        # Weighted average of asset returns and volatilities
        total_value = portfolio.total_value
        weighted_return = 0.0
        weighted_volatility = 0.0
        
        for asset in portfolio.assets:
            weight = asset.market_value / total_value
            asset_metrics = market_metrics.get(asset.symbol, {})
            
            # Use real-time beta if available, otherwise use historical averages
            asset_type = asset.asset_type.lower()
            if asset_type in ["stock", "etf"]:
                avg_return = 0.10  # Use historical average as base
                volatility = 0.20
                if asset_metrics.get("beta"):
                    # Adjust return based on beta and market conditions
                    beta = asset_metrics["beta"]
                    avg_return = 0.02 + beta * 0.08  # CAPM: Risk-free + Beta * Market Premium
            elif asset_type == "bond":
                avg_return = 0.05
                volatility = 0.08
            elif asset_type == "crypto":
                avg_return = 0.15
                volatility = 0.60
            elif asset_type == "realestate":
                avg_return = 0.07
                volatility = 0.12
            else:
                avg_return = 0.08
                volatility = 0.15
            
            weighted_return += weight * avg_return
            weighted_volatility += weight * volatility
        
        return weighted_return, weighted_volatility
    
    def _calculate_sharpe_ratio(self, portfolio_return: float, portfolio_volatility: float) -> float:
        """Calculate Sharpe ratio using real-time risk-free rate"""
        if portfolio_volatility == 0:
            return 0.0
        
        # Get real-time risk-free rate
        risk_free_rate = asyncio.run(self.market_integration.get_risk_free_rate())
        return (portfolio_return - risk_free_rate) / portfolio_volatility
    
    def _calculate_diversification_score(self, portfolio: Portfolio) -> float:
        """Calculate diversification score (0-100)"""
        if not portfolio.assets:
            return 0.0
        
        # Count unique asset types and sectors
        asset_types = set(asset.asset_type for asset in portfolio.assets)
        sectors = set(asset.sector for asset in portfolio.assets if asset.sector)
        
        # Base score on diversity
        type_score = min(len(asset_types) * 20, 60)  # Max 60 points for asset types
        sector_score = min(len(sectors) * 10, 40)  # Max 40 points for sectors
        
        return type_score + sector_score
    
    def _analyze_risk(self, portfolio: Portfolio) -> Dict[str, Any]:
        """Analyze portfolio risk metrics"""
        asset_allocation = portfolio.asset_allocation
        
        # Concentration risk
        max_allocation = max(asset_allocation.values()) if asset_allocation else 0
        concentration_risk = "High" if max_allocation > 50 else "Medium" if max_allocation > 30 else "Low"
        
        # Asset type risk
        high_risk_assets = asset_allocation.get("crypto", 0) + asset_allocation.get("stocks", 0)
        risk_level = "High" if high_risk_assets > 70 else "Medium" if high_risk_assets > 40 else "Low"
        
        # Risk tolerance match
        risk_match = self._assess_risk_tolerance_match(portfolio.risk_tolerance, risk_level)
        
        return {
            "concentration_risk": concentration_risk,
            "max_allocation": max_allocation,
            "risk_level": risk_level,
            "risk_tolerance_match": risk_match,
            "asset_allocation": asset_allocation
        }
    
    def _assess_risk_tolerance_match(self, tolerance: str, risk_level: str) -> str:
        """Assess if portfolio matches risk tolerance"""
        risk_mapping = {"conservative": "Low", "moderate": "Medium", "aggressive": "High"}
        expected_risk = risk_mapping.get(tolerance, "Medium")
        return "Good Match" if risk_level == expected_risk else "Misaligned"
    
    def _generate_recommendations(self, portfolio: Portfolio, risk_metrics: Dict, diversification_score: float) -> List[str]:
        """Generate personalized recommendations"""
        recommendations = []
        
        # Diversification recommendations
        if diversification_score < 50:
            recommendations.append("Consider diversifying across different asset types to reduce risk")
        
        # Concentration recommendations
        if risk_metrics["max_allocation"] > 40:
            recommendations.append("Your portfolio is concentrated. Consider reducing exposure to your largest holding")
        
        # Risk tolerance recommendations
        if risk_metrics["risk_tolerance_match"] == "Misaligned":
            recommendations.append(f"Your portfolio risk ({risk_metrics['risk_level']}) doesn't match your {portfolio.risk_tolerance} risk tolerance")
        
        # Asset allocation recommendations
        asset_allocation = portfolio.asset_allocation
        if asset_allocation.get("bonds", 0) < 20 and portfolio.risk_tolerance == "conservative":
            recommendations.append("Consider increasing bond allocation for conservative risk profile")
        
        if asset_allocation.get("stocks", 0) < 50 and portfolio.risk_tolerance == "aggressive":
            recommendations.append("Consider increasing stock allocation for aggressive growth potential")
        
        # Rebalancing recommendations
        recommendations.append("Review and rebalance your portfolio quarterly to maintain target allocation")
        
        return recommendations
    
    def _create_visualizations(self, portfolio: Portfolio) -> Dict[str, Any]:
        """Create visualization data for dashboard"""
        return {
            "asset_allocation_chart": {
                "type": "pie",
                "data": [
                    {"label": asset_type, "value": percentage}
                    for asset_type, percentage in portfolio.asset_allocation.items()
                ]
            },
            "sector_allocation_chart": {
                "type": "pie",
                "data": [
                    {"label": sector, "value": percentage}
                    for sector, percentage in portfolio.sector_allocation.items()
                ]
            },
            "holdings_table": {
                "type": "table",
                "data": [
                    {
                        "symbol": asset.symbol,
                        "name": asset.name,
                        "quantity": asset.quantity,
                        "price": asset.current_price,
                        "value": asset.market_value,
                        "type": asset.asset_type,
                        "sector": asset.sector
                    }
                    for asset in portfolio.assets
                ]
            }
        }
    
    async def get_portfolio_summary(self, portfolio_name: str) -> Dict[str, Any]:
        """Get portfolio summary without full analysis"""
        if portfolio_name not in self.portfolios:
            raise ValueError(f"Portfolio '{portfolio_name}' not found")
        
        portfolio = self.portfolios[portfolio_name]
        
        return {
            "name": portfolio.name,
            "total_value": portfolio.total_value,
            "asset_count": len(portfolio.assets),
            "asset_allocation": portfolio.asset_allocation,
            "sector_allocation": portfolio.sector_allocation,
            "last_updated": portfolio.last_updated.isoformat(),
            "risk_tolerance": portfolio.risk_tolerance,
            "investment_horizon": portfolio.investment_horizon
        }
    
    async def list_portfolios(self) -> List[str]:
        """List all available portfolios"""
        return list(self.portfolios.keys())
    
    async def delete_portfolio(self, portfolio_name: str) -> bool:
        """Delete a portfolio"""
        if portfolio_name in self.portfolios:
            del self.portfolios[portfolio_name]
            logger.info(f"Deleted portfolio: {portfolio_name}")
            return True
        return False
    
    def get_dashboard_data(self, portfolio_name: str) -> Dict[str, Any]:
        """Get comprehensive dashboard data"""
        if portfolio_name not in self.portfolios:
            return {"error": "Portfolio not found"}
        
        portfolio = self.portfolios[portfolio_name]
        
        return {
            "portfolio_info": {
                "name": portfolio.name,
                "total_value": portfolio.total_value,
                "asset_count": len(portfolio.assets),
                "created_date": portfolio.created_date.isoformat(),
                "last_updated": portfolio.last_updated.isoformat()
            },
            "visualizations": self._create_visualizations(portfolio),
            "quick_stats": {
                "largest_holding": max(portfolio.assets, key=lambda a: a.market_value).name if portfolio.assets else None,
                "most_common_type": max(portfolio.asset_allocation.items(), key=lambda x: x[1])[0] if portfolio.asset_allocation else None,
                "diversification_score": self._calculate_diversification_score(portfolio)
            }
        }

# API Endpoints for FastAPI integration
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Portfolio Analysis Agent API", version="1.0.0")

class PortfolioCreateRequest(BaseModel):
    name: str
    assets: List[Dict[str, Any]]
    created_date: Optional[str] = None
    total_contributions: Optional[float] = 0.0
    risk_tolerance: Optional[str] = "moderate"
    investment_horizon: Optional[int] = 10

class PortfolioAnalysisRequest(BaseModel):
    portfolio_name: str

from market_data_service import MarketDataIntegration
agent = PortfolioAnalysisAgent()

@app.post("/portfolio/create")
async def create_portfolio(request: PortfolioCreateRequest):
    """Create a new portfolio"""
    try:
        portfolio = await agent.create_portfolio(request.dict())
        return {"status": "success", "portfolio_name": portfolio.name, "message": f"Portfolio '{portfolio.name}' created successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/portfolio/analyze")
async def analyze_portfolio(request: PortfolioAnalysisRequest):
    """Analyze a portfolio"""
    try:
        result = await agent.analyze_portfolio(request.portfolio_name)
        return {
            "status": "success",
            "analysis": {
                "portfolio_name": result.portfolio.name,
                "total_value": result.total_value,
                "total_return": result.total_return,
                "annualized_return": result.annualized_return,
                "volatility": result.volatility,
                "sharpe_ratio": result.sharpe_ratio,
                "diversification_score": result.diversification_score,
                "risk_metrics": result.risk_metrics,
                "recommendations": result.recommendations,
                "analysis_date": result.analysis_date.isoformat(),
                "visualizations": result.visualizations
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/portfolio/{portfolio_name}")
async def get_portfolio_summary(portfolio_name: str):
    """Get portfolio summary"""
    try:
        summary = await agent.get_portfolio_summary(portfolio_name)
        return {"status": "success", "portfolio": summary}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/portfolio/{portfolio_name}/dashboard")
async def get_portfolio_dashboard(portfolio_name: str):
    """Get portfolio dashboard data"""
    try:
        dashboard = agent.get_dashboard_data(portfolio_name)
        return {"status": "success", "dashboard": dashboard}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/portfolios")
async def list_portfolios():
    """List all portfolios"""
    portfolios = await agent.list_portfolios()
    return {"status": "success", "portfolios": portfolios}

@app.delete("/portfolio/{portfolio_name}")
async def delete_portfolio(portfolio_name: str):
    """Delete a portfolio"""
    success = await agent.delete_portfolio(portfolio_name)
    if success:
        return {"status": "success", "message": f"Portfolio '{portfolio_name}' deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail=f"Portfolio '{portfolio_name}' not found")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "agent": "portfolio_analysis", "portfolios_count": len(agent.portfolios)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
