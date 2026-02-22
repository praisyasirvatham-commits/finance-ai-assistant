"""
Portfolio Analysis Dashboard
Streamlit interface for portfolio management and analysis
"""

import streamlit as st
import requests
import json
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

# Configure page
st.set_page_config(
    page_title="Portfolio Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration
API_BASE = "http://localhost:8003"

def create_portfolio_section():
    """Section for creating new portfolios"""
    st.header("📝 Create New Portfolio")
    
    with st.form("create_portfolio_form"):
        portfolio_name = st.text_input("Portfolio Name*", placeholder="My Retirement Portfolio")
        
        st.subheader("Add Assets")
        
        # Asset input
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            symbol = st.text_input("Symbol*", placeholder="AAPL")
            asset_type = st.selectbox("Asset Type*", ["stock", "bond", "etf", "crypto", "realestate", "commodities"])
        
        with col2:
            name = st.text_input("Name*", placeholder="Apple Inc.")
            quantity = st.number_input("Quantity*", min_value=0.0, step=0.01, value=100.0)
        
        with col3:
            current_price = st.number_input("Current Price*", min_value=0.0, step=0.01, value=150.0)
            sector = st.text_input("Sector", placeholder="Technology")
        
        with col4:
            region = st.selectbox("Region", ["US", "EU", "Asia", "Global"])
            currency = st.selectbox("Currency", ["USD", "EUR", "GBP", "JPY"])
        
        # Portfolio settings
        st.subheader("Portfolio Settings")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            total_contributions = st.number_input("Total Contributions ($)", min_value=0.0, step=100.0, value=15000.0)
        
        with col2:
            risk_tolerance = st.selectbox("Risk Tolerance*", ["conservative", "moderate", "aggressive"])
        
        with col3:
            investment_horizon = st.number_input("Investment Horizon (years)*", min_value=1, max_value=50, value=10)
        
        # Submit button
        submitted = st.form_submit_button("Create Portfolio", type="primary")
        
        if submitted and portfolio_name and symbol and name and quantity > 0 and current_price > 0:
            portfolio_data = {
                "name": portfolio_name,
                "assets": [{
                    "symbol": symbol,
                    "name": name,
                    "quantity": quantity,
                    "current_price": current_price,
                    "asset_type": asset_type,
                    "sector": sector,
                    "region": region,
                    "currency": currency
                }],
                "total_contributions": total_contributions,
                "risk_tolerance": risk_tolerance,
                "investment_horizon": investment_horizon
            }
            
            try:
                response = requests.post(f"{API_BASE}/portfolio/create", json=portfolio_data)
                if response.status_code == 200:
                    st.success(f"✅ Portfolio '{portfolio_name}' created successfully!")
                    st.rerun()
                else:
                    st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
            except Exception as e:
                st.error(f"❌ Connection error: {e}")

def portfolio_list_section():
    """Section for listing and managing portfolios"""
    st.header("📋 Your Portfolios")
    
    try:
        response = requests.get(f"{API_BASE}/portfolios")
        if response.status_code == 200:
            portfolios = response.json().get("portfolios", [])
            
            if portfolios:
                for portfolio_name in portfolios:
                    with st.expander(f"📊 {portfolio_name}"):
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            if st.button(f"📈 Analyze", key=f"analyze_{portfolio_name}"):
                                st.session_state.selected_portfolio = portfolio_name
                                st.session_state.view = "analysis"
                                st.rerun()
                        
                        with col2:
                            if st.button(f"📊 Dashboard", key=f"dashboard_{portfolio_name}"):
                                st.session_state.selected_portfolio = portfolio_name
                                st.session_state.view = "dashboard"
                                st.rerun()
                        
                        with col3:
                            if st.button(f"🗑️ Delete", key=f"delete_{portfolio_name}"):
                                response = requests.delete(f"{API_BASE}/portfolio/{portfolio_name}")
                                if response.status_code == 200:
                                    st.success(f"✅ Portfolio '{portfolio_name}' deleted!")
                                    st.rerun()
                                else:
                                    st.error(f"❌ Error deleting portfolio")
            else:
                st.info("📝 No portfolios created yet. Create your first portfolio above!")
        else:
            st.error("❌ Could not load portfolios")
    except Exception as e:
        st.error(f"❌ Connection error: {e}")

def analysis_section():
    """Section for portfolio analysis"""
    if "selected_portfolio" not in st.session_state:
        st.warning("⚠️ Please select a portfolio from the list")
        return
    
    portfolio_name = st.session_state.selected_portfolio
    st.header(f"📈 Analysis: {portfolio_name}")
    
    try:
        response = requests.post(f"{API_BASE}/portfolio/analyze", json={"portfolio_name": portfolio_name})
        if response.status_code == 200:
            analysis = response.json()["analysis"]
            
            # Key metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Value", f"${analysis['total_value']:,.2f}")
            
            with col2:
                st.metric("Total Return", f"{analysis['total_return']:.2f}%")
            
            with col3:
                st.metric("Annual Return", f"{analysis['annualized_return']:.2%}")
            
            with col4:
                st.metric("Sharpe Ratio", f"{analysis['sharpe_ratio']:.3f}")
            
            # Risk metrics
            st.subheader("🎯 Risk Analysis")
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Volatility", f"{analysis['volatility']:.2%}")
                st.metric("Diversification Score", f"{analysis['diversification_score']:.0f}/100")
            
            with col2:
                risk_metrics = analysis['risk_metrics']
                st.write("**Risk Assessment:**")
                st.write(f"- **Risk Level:** {risk_metrics['risk_level']}")
                st.write(f"- **Concentration Risk:** {risk_metrics['concentration_risk']}")
                st.write(f"- **Max Allocation:** {risk_metrics['max_allocation']:.1f}%")
                st.write(f"- **Risk Tolerance Match:** {risk_metrics['risk_tolerance_match']}")
            
            # Recommendations
            st.subheader("💡 Recommendations")
            recommendations = analysis['recommendations']
            for i, rec in enumerate(recommendations, 1):
                st.write(f"{i}. {rec}")
            
            # Visualizations
            st.subheader("📊 Portfolio Visualizations")
            visualizations = analysis['visualizations']
            
            # Asset allocation pie chart
            if 'asset_allocation_chart' in visualizations:
                asset_data = visualizations['asset_allocation_chart']['data']
                if asset_data:
                    fig = px.pie(
                        values=[item['value'] for item in asset_data],
                        names=[item['label'] for item in asset_data],
                        title="Asset Allocation"
                    )
                    st.plotly_chart(fig, use_container_width=True)
            
            # Holdings table
            if 'holdings_table' in visualizations:
                holdings_data = visualizations['holdings_table']['data']
                if holdings_data:
                    df = pd.DataFrame(holdings_data)
                    df['value'] = df['value'].apply(lambda x: f"${x:,.2f}")
                    df['price'] = df['price'].apply(lambda x: f"${x:.2f}")
                    
                    st.write("**Holdings:**")
                    st.dataframe(df[['symbol', 'name', 'quantity', 'price', 'value', 'type', 'sector']], 
                                 use_container_width=True)
        else:
            st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
    except Exception as e:
        st.error(f"❌ Connection error: {e}")

def dashboard_section():
    """Section for portfolio dashboard"""
    if "selected_portfolio" not in st.session_state:
        st.warning("⚠️ Please select a portfolio from the list")
        return
    
    portfolio_name = st.session_state.selected_portfolio
    st.header(f"📊 Dashboard: {portfolio_name}")
    
    try:
        response = requests.get(f"{API_BASE}/portfolio/{portfolio_name}/dashboard")
        if response.status_code == 200:
            dashboard = response.json()["dashboard"]
            
            if "error" in dashboard:
                st.error(dashboard["error"])
                return
            
            portfolio_info = dashboard['portfolio_info']
            visualizations = dashboard['visualizations']
            quick_stats = dashboard['quick_stats']
            
            # Portfolio overview
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Value", f"${portfolio_info['total_value']:,.2f}")
                st.metric("Asset Count", portfolio_info['asset_count'])
            
            with col2:
                st.metric("Risk Tolerance", portfolio_info['risk_tolerance'].title())
                st.metric("Investment Horizon", f"{portfolio_info['investment_horizon']} years")
            
            with col3:
                st.metric("Diversification Score", f"{quick_stats['diversification_score']:.0f}/100")
                if quick_stats['most_common_type']:
                    st.metric("Primary Asset Type", quick_stats['most_common_type'].title())
            
            # Visualizations
            st.subheader("📈 Portfolio Visualizations")
            
            # Asset allocation chart
            if 'asset_allocation_chart' in visualizations:
                asset_data = visualizations['asset_allocation_chart']['data']
                if asset_data:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        fig = px.pie(
                            values=[item['value'] for item in asset_data],
                            names=[item['label'] for item in asset_data],
                            title="Asset Allocation"
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    
                    with col2:
                        # Sector allocation if available
                        if 'sector_allocation_chart' in visualizations:
                            sector_data = visualizations['sector_allocation_chart']['data']
                            if sector_data:
                                fig = px.pie(
                                    values=[item['value'] for item in sector_data],
                                    names=[item['label'] for item in sector_data],
                                    title="Sector Allocation"
                                )
                                st.plotly_chart(fig, use_container_width=True)
            
            # Holdings table
            if 'holdings_table' in visualizations:
                holdings_data = visualizations['holdings_table']['data']
                if holdings_data:
                    st.subheader("💼 Holdings Detail")
                    df = pd.DataFrame(holdings_data)
                    df['value'] = df['value'].apply(lambda x: f"${x:,.2f}")
                    df['price'] = df['price'].apply(lambda x: f"${x:.2f}")
                    df['quantity'] = df['quantity'].apply(lambda x: f"{x:,.2f}")
                    
                    st.dataframe(df[['symbol', 'name', 'quantity', 'price', 'value', 'type', 'sector']], 
                                 use_container_width=True)
        else:
            st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")
    except Exception as e:
        st.error(f"❌ Connection error: {e}")

def main():
    """Main application"""
    st.title("📊 Portfolio Analysis Dashboard")
    st.markdown("Comprehensive portfolio management, analysis, and visualization system")
    
    # Check API connection
    try:
        response = requests.get(f"{API_BASE}/health", timeout=2)
        if response.status_code == 200:
            st.success("✅ Portfolio Analysis Agent Online")
        else:
            st.error("❌ Portfolio Analysis Agent Offline")
    except:
        st.error("❌ Cannot connect to Portfolio Analysis Agent")
    
    # Initialize session state
    if "view" not in st.session_state:
        st.session_state.view = "create"
    if "selected_portfolio" not in st.session_state:
        st.session_state.selected_portfolio = None
    
    # Navigation
    st.sidebar.title("🧭 Navigation")
    view = st.sidebar.selectbox(
        "Choose View",
        ["Create Portfolio", "My Portfolios", "Portfolio Analysis", "Portfolio Dashboard"],
        index=["create", "list", "analysis", "dashboard"].index(st.session_state.view)
    )
    
    if view != st.session_state.view:
        st.session_state.view = view
    
    # Display sections based on view
    if st.session_state.view == "create":
        create_portfolio_section()
    elif st.session_state.view == "list":
        portfolio_list_section()
    elif st.session_state.view == "analysis":
        analysis_section()
    elif st.session_state.view == "dashboard":
        dashboard_section()
    
    # Footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("**📊 Portfolio Analysis Agent**")
    st.sidebar.markdown("- Portfolio creation & management")
    st.sidebar.markdown("- Risk analysis & metrics")
    st.sidebar.markdown("- Diversification scoring")
    st.sidebar.markdown("- Visual dashboard")
    st.sidebar.markdown(f"- API: {API_BASE}")

if __name__ == "__main__":
    main()
