"""
Finance AI Assistant - Streamlit UI
Multi-agent orchestration system with RAG-powered Education Agent
"""

import streamlit as st
import requests
import json
import time
from typing import Dict, Any
import asyncio
import subprocess
import sys
import os

# Add workflows directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'workflows'))

# MCP Client for Portfolio Analysis
class PortfolioMCPClient:
    def __init__(self):
        self.server_path = os.path.join(os.path.dirname(__file__), 'workflows', 'portfolio_mcp_server.py')
        
    def call_mcp_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Call MCP tool via subprocess"""
        try:
            cmd = [sys.executable, self.server_path]
            process = subprocess.Popen(
                cmd, 
                stdin=subprocess.PIPE, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True,
                cwd=os.path.join(os.path.dirname(__file__), 'workflows')
            )
            
            request = {
                "jsonrpc": "2.0",
                "method": "tools/call",
                "params": {"name": tool_name, "arguments": arguments},
                "id": 1
            }
            
            stdout, stderr = process.communicate(json.dumps(request), timeout=30)
            
            if stdout:
                response = json.loads(stdout)
                return response.get("result", {})
            else:
                return {"error": stderr}
                
        except Exception as e:
            return {"error": str(e)}
    
    def list_mcp_tools(self) -> Dict[str, Any]:
        """List available MCP tools"""
        try:
            cmd = [sys.executable, self.server_path]
            process = subprocess.Popen(
                cmd, 
                stdin=subprocess.PIPE, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True,
                cwd=os.path.join(os.path.dirname(__file__), 'workflows')
            )
            
            request = {
                "jsonrpc": "2.0",
                "method": "tools/list",
                "params": {},
                "id": 1
            }
            
            stdout, stderr = process.communicate(json.dumps(request), timeout=10)
            
            if stdout:
                response = json.loads(stdout)
                return response.get("result", {})
            else:
                return {"error": stderr}
                
        except Exception as e:
            return {"error": str(e)}

# Initialize MCP client
portfolio_mcp = PortfolioMCPClient()

# Import CrewAI orchestrator
from finance_orchestrator import FinanceOrchestrator
from enhanced_intelligent_router import EnhancedIntelligentRouter
from intelligent_router import IntelligentRouter, FinanceSystem

# Initialize orchestrators
finance_orchestrator = FinanceOrchestrator()
enhanced_orchestrator = EnhancedFinanceOrchestrator()
intelligent_router = IntelligentRouter()

# Agent definitions (moved to top)
agents = {
    "education": {"name": "Education Agent", "color": "🔵", "rag": True},
    "portfolio": {"name": "Portfolio Agent", "color": "🟢", "rag": False},
    "market": {"name": "Market Insights Agent", "color": "🟣", "rag": False},
    "planning": {"name": "Planning Agent", "color": "🟠", "rag": False},
    "news": {"name": "News Analysis Agent", "color": "🔴", "rag": False},
    "communication": {"name": "Communication Agent", "color": "🟦", "rag": False}
}

def process_query_with_intelligent_routing(query: str, top_k: int, similarity_threshold: float, use_rag: bool):
    """Process query using intelligent routing"""
    
    with st.spinner("🎯 Intelligent Router: Analyzing query and selecting optimal system..."):
        # Get routing recommendation
        routing_recommendation = intelligent_router.get_routing_recommendation(query)
        
        # Display routing analysis
        st.markdown(f"""
        <div style="padding: 1.5rem; margin: 1rem 0; background: rgba(34, 197, 94, 0.1); border-radius: 12px; border-left: 4px solid #f59e0b;">
        <div style="display: flex; align-items: center; margin-bottom: 1rem;">
            🎯 <strong style="margin-left: 0.5rem;">Intelligent Routing Analysis</strong>
            <span style="margin-left: auto; font-size: 0.9rem;">
                🤖 {routing_recommendation['recommended_system'].name}
                {' 🔄 Multi-System' if routing_recommendation['intent_analysis']['complexity_analysis']['complexity_level'] == 'high' else ''}
            </span>
        </div>
        <div style="background: white; padding: 1rem; border-radius: 8px; margin-top: 0.5rem;">
            <strong>📝 Routing Reasoning:</strong> {routing_recommendation['reasoning']}<br>
            <strong>📊 Query Complexity:</strong> {routing_recommendation['intent_analysis']['complexity_analysis']['complexity_level']}<br>
            <strong>🏷️ Detected Intent:</strong> {routing_recommendation['intent_analysis']['primary_intent']}<br>
            <strong>🔍 Extracted Entities:</strong> {', '.join(routing_recommendation['intent_analysis']['entities']) if routing_recommendation['intent_analysis']['entities'] else 'None'}
        </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Display alternative systems
        if routing_recommendation['alternative_systems']:
            st.markdown("""
            <div style="margin-top: 1rem; padding: 1rem; background: rgba(249, 115, 22, 0.1); border-radius: 8px;">
                <strong>🔄 Alternative Systems:</strong>
            </div>
            """, unsafe_allow_html=True)
            
            for i, alt in enumerate(routing_recommendation['alternative_systems'], 1):
                st.markdown(f"""
                <div style="display: flex; align-items: start; margin-bottom: 0.5rem; padding-left: 1rem;">
                    <span style="font-size: 1.2rem;">{i}.</span>
                    <div style="margin-left: 0.5rem;">
                        <strong>{alt['name']}</strong><br>
                        <small style="color: #666;">{alt['reasoning']}</small>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        # Route to the recommended system
        recommended_system = routing_recommendation['recommended_system']
        
        if recommended_system == FinanceSystem.EDUCATION_RAG:
            process_query_fallback(query, top_k, similarity_threshold, use_rag)
        elif recommended_system == FinanceSystem.PORTFOLIO_MCP:
            st.info("📊 **Portfolio MCP System**: Portfolio analysis tools are available in the sidebar")
            process_query_fallback(query, top_k, similarity_threshold, use_rag)
        elif recommended_system == FinanceSystem.MARKET_DATA:
            st.info("📈 **Market Data Service**: Market analysis tools are available in the sidebar")
            process_query_fallback(query, top_k, similarity_threshold, use_rag)
        elif recommended_system == FinanceSystem.FINANCIAL_PLANNING:
            st.info("🎯 **Financial Planning Tools**: Planning tools are available in the sidebar")
            process_query_fallback(query, top_k, similarity_threshold, use_rag)
        elif recommended_system == FinanceSystem.CREWAI_ORCHESTRATOR:
            process_query_with_crewai(query, top_k, similarity_threshold, use_rag)
        elif recommended_system == FinanceSystem.ENHANCED_NLP:
            process_query_with_enhanced_nlp(query, top_k, similarity_threshold, use_rag)
        else:
            process_query_fallback(query, top_k, similarity_threshold, use_rag)

def process_query_with_enhanced_nlp(query: str, top_k: int, similarity_threshold: float, use_rag: bool):
    """Process query using enhanced NLP orchestration"""
    
    with st.spinner(" Enhanced NLP Orchestrator: Advanced natural language processing..."):
        # Use enhanced NLP orchestrator
        result = enhanced_orchestrator.process_query(query, use_rag)
        
        if result["status"] == "success":
            # Display enhanced NLP response
            classification = result.get('classification', {})
            multi_agent = classification.get('requires_multi_agent', False)
            
            st.markdown(f"""
            <div style="padding: 1.5rem; margin: 1rem 0; background: rgba(34, 197, 94, 0.1); border-radius: 12px; border-left: 4px solid #22c55e;">
            <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                 <strong style="margin-left: 0.5rem;">Enhanced NLP Orchestrator Response</strong>
                <span style="margin-left: auto; font-size: 0.9rem;">
                    {result.get('llm_used', 'Unknown LLM')}
                    {'  Multi-Agent' if multi_agent else ''}
                    {'  RAG' if result.get('rag_context') else ''}
                </span>
            </div>
            <div style="background: white; padding: 1rem; border-radius: 8px; margin-top: 0.5rem;">
                {result['response'].replace(chr(10), '<br>')}
            </div>
            <div style="margin-top: 1rem; font-size: 0.9rem; color: #666;">
                <strong> Agents Used:</strong> {', '.join([agents[a]['name'] for a in result['agents_used']])}<br>
                <strong> NLP Features:</strong> Intent Analysis, Entity Extraction, Sentiment Analysis, Multi-Agent Coordination<br>
                <strong> Query Complexity:</strong> {classification.get('complexity_analysis', {}).get('complexity_level', 'unknown')}<br>
                <strong> Detected Intent:</strong> {classification.get('primary_intent', 'unknown')}<br>
                <strong> Extracted Entities:</strong> {', '.join(classification.get('entities', []))}<br>
                {result.get('rag_context') and f"<strong> RAG Context:</strong> {result.get('rag_context')}<br>"}
            </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error(f" Enhanced NLP Error: {result.get('error', 'Unknown error')}")
            process_query_fallback(query, top_k, similarity_threshold, use_rag)

def process_query_with_crewai(query: str, top_k: int, similarity_threshold: float, use_rag: bool):
    """Process user query using CrewAI orchestration"""
    
    with st.spinner("🧠 Finance Orchestrator: Analyzing query and routing to specialists..."):
        # Use CrewAI orchestrator
        result = finance_orchestrator.process_query(query, use_rag)
        
        if result["status"] == "success":
            # Display orchestrated response
            llm_badge = f"🤖 {result.get('llm_used', 'Unknown LLM')}"
            rag_badge = "📚 RAG" if result.get('rag_context') else ""
            
            st.markdown(f"""
            <div style="padding: 1.5rem; margin: 1rem 0; background: rgba(34, 197, 94, 0.1); border-radius: 12px; border-left: 4px solid #22c55e;">
            <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                🧠 <strong style="margin-left: 0.5rem;">Finance Orchestrator Response</strong>
                <span style="margin-left: auto; font-size: 0.9rem;">
                    {llm_badge} {rag_badge}
                </span>
            </div>
            <div style="background: white; padding: 1rem; border-radius: 8px; margin-top: 0.5rem;">
                {result['response'].replace(chr(10), '<br>')}
            </div>
            <div style="margin-top: 1rem; font-size: 0.9rem; color: #666;">
                <strong>🤖 Agents Used:</strong> {', '.join([agents[a]['name'] for a in result['agents_used']])}<br>
                {result.get('mock_mode') and "<strong>� Mode:</strong> Mock Responses (No API Key)<br>"}
            </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Fallback to simple processing
            st.error(f"🚨 Orchestrator Error: {result.get('error', 'Unknown error')}")
            process_query_fallback(query, top_k, similarity_threshold, use_rag)

def process_query_fallback(query: str, top_k: int, similarity_threshold: float, use_rag: bool):
    """Process user query and display results"""
    
    # Create a placeholder for results
    results_placeholder = st.empty()
    
    # Simulate multi-agent coordination
    with results_placeholder.container():
        st.markdown("### 🔄 Agent Coordination")
        
        # Communication Agent
        st.markdown("""
        <div style="padding: 0.5rem; margin: 0.5rem 0; background: rgba(16, 185, 129, 0.1); border-radius: 8px;">
        💬 **Communication Agent**: Processing query: "{}"
        </div>
        """.format(query), unsafe_allow_html=True)
        
        time.sleep(0.5)
        
        # Orchestrator
        st.markdown("""
        <div style="padding: 0.5rem; margin: 0.5rem 0; background: rgba(139, 92, 246, 0.1); border-radius: 8px;">
        🔍 **Orchestrator**: Identifying relevant agents...
        </div>
        """, unsafe_allow_html=True)
        
        time.sleep(0.5)
        
        # Determine relevant agents
        education_keywords = ['what is', 'explain', 'define', 'invest', 'retirement', 'stock', 'bond', 'portfolio', '401k', 'ira', 'tax', 'compound interest', 'dollar cost averaging', 'index fund']
        is_education_query = any(keyword in query.lower() for keyword in education_keywords)
        
        # Debug information
        st.markdown(f"""
        <div style="padding: 0.5rem; margin: 0.5rem 0; background: rgba(59, 130, 246, 0.1); border-radius: 8px;">
        🔍 **Debug**: Query="{query.lower()}" | Education Query={is_education_query} | RAG Enabled={use_rag}
        </div>
        """, unsafe_allow_html=True)
        
        relevant_agents = []
        
        # Prioritize Education Agent for education-related queries
        if is_education_query and use_rag:
            relevant_agents.append("education")
        else:
            # Add other agents only if not an education query or RAG is disabled
            if any(word in query.lower() for word in ['invest', 'retirement']):
                relevant_agents.extend(['planning', 'portfolio'])
            if any(word in query.lower() for word in ['market', 'trend']):
                relevant_agents.append('market')
            if any(word in query.lower() for word in ['news', 'event']):
                relevant_agents.append('news')
        
        # Check for portfolio-related queries
        portfolio_keywords = ['portfolio', 'invest', 'stock', 'bond', 'etf', 'crypto', 'diversify', 'risk', 'return', 'allocation']
        if any(keyword in query.lower() for keyword in portfolio_keywords):
            relevant_agents.append('portfolio')
        
        # Default to education and communication if no specific agents matched
        if not relevant_agents:
            relevant_agents = ['education', 'communication']
        
        # Show selected agents
        st.markdown(f"""
        <div style="padding: 0.5rem; margin: 0.5rem 0; background: rgba(139, 92, 246, 0.1); border-radius: 8px;">
        🤖 **Selected Agents**: {', '.join([agents[a]['name'] for a in relevant_agents])}
        </div>
        """, unsafe_allow_html=True)
        
        # Process with each agent
        for agent_type in relevant_agents:
            agent_info = agents[agent_type]
            
            if agent_type == 'portfolio':
                # Use Portfolio Analysis MCP
                try:
                    # Try to extract portfolio name from query
                    portfolio_name = "default"
                    if "portfolio" in query.lower():
                        # Simple extraction - in real app, use NLP
                        words = query.split()
                        for i, word in enumerate(words):
                            if word.lower() == "portfolio" and i + 1 < len(words):
                                portfolio_name = words[i + 1]
                                break
                    
                    # Call portfolio analysis
                    result = portfolio_mcp.call_mcp_tool("analyze_portfolio", {"portfolio_name": portfolio_name})
                    
                    if "error" not in result:
                        st.markdown(f"""
                        <div style="padding: 1rem; margin: 0.5rem 0; background: rgba(34, 197, 94, 0.1); border-radius: 8px; border-left: 4px solid #22c55e;">
                        🤖 **{agent_info['color']} {agent_info['name']}**: Portfolio analysis complete<br><br>
                        📊 **Analysis**: {result.get('summary', 'Portfolio analysis completed successfully')}<br>
                        💰 **Total Value**: ${result.get('total_value', 0):,.2f}<br>
                        📈 **Expected Return**: {result.get('expected_return', 0):.2%}<br>
                        ⚠️ **Risk Level**: {result.get('risk_level', 'Moderate')}<br>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div style="padding: 1rem; margin: 0.5rem 0; background: rgba(239, 68, 68, 0.1); border-radius: 8px; border-left: 4px solid #ef4444;">
                        🤖 **{agent_info['color']} {agent_info['name']}**: Portfolio analysis failed - {result['error']}
                        </div>
                        """, unsafe_allow_html=True)
                        
                except Exception as e:
                    st.markdown(f"""
                    <div style="padding: 1rem; margin: 0.5rem 0; background: rgba(239, 68, 68, 0.1); border-radius: 8px; border-left: 4px solid #ef4444;">
                    🤖 **{agent_info['color']} {agent_info['name']}**: Portfolio analysis error - {str(e)}
                    </div>
                    """, unsafe_allow_html=True)
            
            elif agent_type == 'education' and use_rag:
                # Call RAG API
                try:
                    with st.spinner(f"🤖 {agent_info['name']}: Searching knowledge base..."):
                        rag_response = requests.post(
                            "http://localhost:8002/query",
                            json={
                                "query": query,
                                "top_k": top_k,
                                "similarity_threshold": similarity_threshold
                            },
                            timeout=10
                        )
                    
                    if rag_response.status_code == 200:
                        rag_data = rag_response.json()
                        
                        # Display RAG response
                        st.markdown(f"""
                        <div class="rag-response">
                            📚 <strong>{agent_info['color']} {agent_info['name']} RAG Response:</strong><br><br>
                            {rag_data['answer']}<br><br>
                            <strong>📊 Sources:</strong> {', '.join([f"{s['source']} ({s['similarity']*100:.1f}% similarity)" for s in rag_data['sources']])}<br>
                            <strong>🎯 Confidence:</strong> {rag_data['confidence']*100:.1f}%<br>
                            {rag_data['sources'] and f"<strong>🔗 Primary Source:</strong> <a href='{rag_data['sources'][0]['url']}' target='_blank' class='source-link'>{rag_data['sources'][0]['source']}</a>"}
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.error(f"❌ {agent_info['color']} {agent_info['name']}: API Error")
                        
                except Exception as e:
                    st.error(f"❌ {agent_info['color']} {agent_info['name']}: {str(e)}")
            else:
                # Simulated response for other agents
                with st.spinner(f"🤖 {agent_info['color']} {agent_info['name']}: Processing..."):
                    time.sleep(1)
                    
                st.markdown(f"""
                <div style="padding: 0.5rem; margin: 0.5rem 0; background: rgba(107, 114, 128, 0.1); border-radius: 8px;">
                🤖 **{agent_info['color']} {agent_info['name']}**: Analysis complete
                </div>
                """, unsafe_allow_html=True)
        
        time.sleep(1)
        
        # Final synthesis
        st.markdown("""
        <div style="padding: 1rem; margin: 1rem 0; background: rgba(34, 197, 94, 0.1); border-radius: 8px; border-left: 4px solid #22c55e;">
        ✅ <strong>Orchestrator</strong>: Synthesizing comprehensive response...<br><br>
        💬 <strong>Final Response</strong>: {}
        </div>
        """.format(
            "Based on your query, I recommend considering your investment goals, risk tolerance, and time horizon. " +
            ("The Education Agent has retrieved relevant content from Investopedia and Bogleheads wiki to provide accurate, well-sourced information." if is_education_query and use_rag else
            "The Education Agent suggests learning fundamentals first, while the Planning Agent recommends creating a structured financial plan.")
        ), unsafe_allow_html=True)

# Configure page
st.set_page_config(
    page_title="Finance AI Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
.agent-card {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(147, 51, 234, 0.1) 100%);
    border: 1px solid rgba(59, 130, 246, 0.2);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 0.5rem 0;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}

.agent-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(59, 130, 246, 0.15);
}

.status-indicator {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-left: 8px;
}

.status-active {
    background-color: #10b981;
    animation: pulse 2s infinite;
}

.status-inactive {
    background-color: #6b7280;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

.rag-response {
    background: rgba(59, 130, 246, 0.05);
    border-left: 3px solid #3b82f6;
    padding: 1rem;
    margin: 1rem 0;
    border-radius: 8px;
}

.source-link {
    color: #60a5fa;
    text-decoration: none;
}

.source-link:hover {
    text-decoration: underline;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
# 🧠 Finance AI Assistant
## Multi-Agent Orchestration System with RAG-Powered Education Agent
""")

# Sidebar for agent status
with st.sidebar:
    st.markdown("### 🤖 Agent Status")
    
    # Agent status indicators
    agents = {
        "education": {"name": "Education Agent", "color": "🔵", "rag": True},
        "portfolio": {"name": "Portfolio Agent", "color": "🟢", "rag": False},
        "market": {"name": "Market Insights Agent", "color": "🟣", "rag": False},
        "planning": {"name": "Planning Agent", "color": "🟠", "rag": False},
        "news": {"name": "News Analysis Agent", "color": "🔴", "rag": False},
        "communication": {"name": "Communication Agent", "color": "🟦", "rag": False}
    }
    
    for agent_id, agent_info in agents.items():
        col1, col2 = st.columns([1, 4])
        with col1:
            status_class = "status-active" if agent_id == "education" else "status-inactive"
            st.markdown(f'<div class="status-indicator {status_class}"></div>', unsafe_allow_html=True)
        with col2:
            rag_badge = " 📚 RAG" if agent_info["rag"] else ""
            st.markdown(f"**{agent_info['color']} {agent_info['name']}**{rag_badge}")
    
    st.markdown("---")
    st.markdown("### 📊 Portfolio Analysis")
    
    # Portfolio Analysis Section
    portfolio_view = st.selectbox("Select View", ["Query", "Create Portfolio", "Market Data"])
    
    if portfolio_view == "Create Portfolio":
        st.markdown("**Create New Portfolio**")
        
        portfolio_name = st.text_input("Portfolio Name")
        
        # Asset input
        st.markdown("**Add Assets**")
        asset_symbol = st.text_input("Symbol (e.g., AAPL)")
        asset_name = st.text_input("Company Name")
        asset_quantity = st.number_input("Quantity", min_value=0.0, value=100.0)
        asset_type = st.selectbox("Asset Type", ["stock", "bond", "etf", "crypto"])
        asset_sector = st.text_input("Sector (optional)")
        
        if st.button("➕ Add Asset"):
            if asset_symbol and asset_name and asset_quantity > 0:
                if 'portfolio_assets' not in st.session_state:
                    st.session_state.portfolio_assets = []
                
                st.session_state.portfolio_assets.append({
                    "symbol": asset_symbol.upper(),
                    "name": asset_name,
                    "quantity": asset_quantity,
                    "asset_type": asset_type,
                    "sector": asset_sector
                })
                st.success(f"Added {asset_symbol.upper()} to portfolio")
        
        # Display assets
        if 'portfolio_assets' in st.session_state and st.session_state.portfolio_assets:
            st.markdown("**Current Assets:**")
            for asset in st.session_state.portfolio_assets:
                st.markdown(f"- {asset['symbol']}: {asset['quantity']} shares")
        
        # Portfolio settings
        risk_tolerance = st.selectbox("Risk Tolerance", ["conservative", "moderate", "aggressive"])
        investment_horizon = st.number_input("Investment Horizon (years)", min_value=1, max_value=50, value=10)
        
        if st.button("🚀 Create Portfolio") and portfolio_name:
            if 'portfolio_assets' in st.session_state and st.session_state.portfolio_assets:
                portfolio_data = {
                    "name": portfolio_name,
                    "assets": st.session_state.portfolio_assets,
                    "risk_tolerance": risk_tolerance,
                    "investment_horizon": investment_horizon
                }
                
                result = portfolio_mcp.call_mcp_tool("create_portfolio", portfolio_data)
                
                if "error" not in result:
                    st.success(f"Portfolio '{portfolio_name}' created successfully!")
                    st.session_state.portfolio_assets = []
                else:
                    st.error(f"Error: {result['error']}")
            else:
                st.error("Please add at least one asset")
    
    elif portfolio_view == "Market Data":
        st.markdown("**Market Data**")
        
        # Real-time quote
        symbol = st.text_input("Stock Symbol", placeholder="AAPL")
        if st.button("📈 Get Quote"):
            if symbol:
                result = portfolio_mcp.call_mcp_tool("get_real_time_quote", {"symbol": symbol.upper()})
                
                if "error" not in result:
                    st.markdown(f"""
                    **{symbol.upper()}**
                    - Price: ${result.get('current_price', 0):.2f}
                    - Change: {result.get('change', 0):+.2f} ({result.get('change_percent', 0):+.2f}%)
                    - Volume: {result.get('volume', 0):,}
                    """)
                else:
                    st.error(f"Error: {result['error']}")
        
        # Market overview
        if st.button("📊 Market Overview"):
            result = portfolio_mcp.call_mcp_tool("get_market_overview", {})
            
            if "error" not in result:
                st.markdown("**Market Indices:**")
                for index, data in result.items():
                    st.markdown(f"- {index}: {data.get('current_price', 0):.2f}")
            else:
                st.error(f"Error: {result['error']}")
        
        # Symbol search
        search_query = st.text_input("Search Symbols", placeholder="Apple")
        if st.button("🔍 Search"):
            if search_query:
                result = portfolio_mcp.call_mcp_tool("search_symbols", {"query": search_query, "limit": 5})
                
                if "error" not in result:
                    st.markdown("**Search Results:**")
                    for symbol in result:
                        st.markdown(f"- {symbol}")
                else:
                    st.error(f"Error: {result['error']}")
    
    elif portfolio_view == "Query":
        st.markdown("**Portfolio Analysis**")
        
        # List portfolios
        if st.button("📋 List Portfolios"):
            result = portfolio_mcp.call_mcp_tool("list_portfolios", {})
            
            if "error" not in result:
                st.markdown("**Available Portfolios:**")
                for portfolio in result:
                    st.markdown(f"- {portfolio}")
            else:
                st.error(f"Error: {result['error']}")
        
        # Portfolio analysis
        portfolio_name = st.text_input("Portfolio Name", placeholder="Tech Growth Portfolio")
        analysis_query = st.text_area("Analysis Query", placeholder="How is my portfolio performing?")
        
        if st.button("📈 Analyze Portfolio"):
            if portfolio_name and analysis_query:
                result = portfolio_mcp.call_mcp_tool("analyze_portfolio", {"portfolio_name": portfolio_name})
                
                if "error" not in result:
                    st.success("Analysis complete!")
                    st.json(result)
                else:
                    st.error(f"Error: {result['error']}")
        
        # Portfolio summary
        if st.button("📊 Get Summary"):
            if portfolio_name:
                result = portfolio_mcp.call_mcp_tool("get_portfolio_summary", {"portfolio_name": portfolio_name})
                
                if "error" not in result:
                    st.success("Portfolio summary retrieved!")
                    st.json(result)
                else:
                    st.error(f"Error: {result['error']}")
        
        # Update prices
        if st.button("🔄 Update Prices"):
            if portfolio_name:
                result = portfolio_mcp.call_mcp_tool("update_portfolio_prices", {"portfolio_name": portfolio_name})
                
                if "error" not in result:
                    st.success("Portfolio prices updated!")
                else:
                    st.error(f"Error: {result['error']}")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 💬 Ask a Question")
    
    # Query input
    query = st.text_area(
        "Enter your financial question:",
        placeholder="e.g., What is dollar cost averaging? How do I calculate compound interest?",
        height=100,
        key="query_input"
    )
    
    # Query parameters
    col_param1, col_param2, col_param3, col_param4 = st.columns(4)
    with col_param1:
        top_k = st.slider("Top Results", min_value=1, max_value=10, value=3)
    with col_param2:
        similarity_threshold = st.slider("Similarity Threshold", min_value=0.0, max_value=1.0, value=0.0, step=0.1)
    with col_param3:
        use_rag = st.checkbox("Use RAG System", value=True)
    with col_param4:
        use_crewai = st.checkbox("🧠 Use CrewAI Orchestrator", value=True, help="Enable intelligent agent orchestration")
        use_enhanced_nlp = st.checkbox("🧠 Use Enhanced NLP Processing", value=False, help="Enable advanced natural language understanding and generation")
        use_intelligent_routing = st.checkbox("🎯 Use Intelligent Routing", value=False, help="Enable smart system routing based on query analysis")
    
    # Process query button
    if st.button("🚀 Process Query", type="primary", use_container_width=True):
        if query.strip():
            with st.spinner("🔄 Processing your query..."):
                if use_intelligent_routing:
                    process_query_with_intelligent_routing(query, top_k, similarity_threshold, use_rag)
                elif use_enhanced_nlp:
                    process_query_with_enhanced_nlp(query, top_k, similarity_threshold, use_rag)
                elif use_crewai:
                    process_query_with_crewai(query, top_k, similarity_threshold, use_rag)
                else:
                    process_query_fallback(query, top_k, similarity_threshold, use_rag)
        else:
            st.error("⚠️ Please enter a question first.")

with col2:
    st.markdown("### 📊 System Stats")
    
    # Check API health
    try:
        response = requests.get("http://localhost:8002/health", timeout=2)
        if response.status_code == 200:
            st.success("✅ Education Agent Online")
            
            # Get stats
            stats_response = requests.get("http://localhost:8002/stats", timeout=2)
            if stats_response.status_code == 200:
                stats = stats_response.json()
                st.metric("Documents", stats.get("total_documents", 0))
                st.metric("Collection", stats.get("collection_name", "N/A"))
                st.metric("Model", "MiniLM-L6-v2")
        else:
            st.error("❌ Education Agent Offline")
    except:
        st.error("❌ Cannot connect to Education Agent")
    
    st.markdown("---")
    st.markdown("### 🎯 Quick Actions")
    
    if st.button("📚 Test RAG System"):
        test_query = "What is dollar cost averaging?"
        with st.spinner("🔄 Testing RAG system..."):
            process_query(test_query, 3, 0.0, True)
    
    if st.button("🔄 Refresh Status"):
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
### 🎯 About This System

This Finance AI Assistant demonstrates **multi-agent orchestration** with a **RAG-powered Education Agent** that provides:

- 📚 **Real Knowledge**: Investopedia & Bogleheads wiki data
- 🎯 **Semantic Search**: Advanced vector similarity matching  
- 📊 **Source Transparency**: Citations and confidence scores
- 🤖 **Agent Coordination**: Multiple specialized AI agents
- 🔄 **Real-time Updates**: Live status and processing

**Education Agent Features:**
- Vector database with ChromaDB
- Sentence transformer embeddings
- Intelligent document chunking
- Source citation and confidence scoring
""")

# Instructions
st.markdown("---")
with st.expander("🚀 How to Use"):
    st.markdown("""
    1. **Start Education Agent**: Run `python education_agent.py` in terminal
    2. **Ask Questions**: Enter financial queries in the text area
    3. **Adjust Parameters**: Use sliders to control search behavior
    4. **View Results**: See coordinated agent responses with RAG data
    5. **Check Sources**: Click links to verify information
    
    **Sample Queries:**
    - "What is dollar cost averaging?"
    - "How does compound interest work?"
    - "Explain index funds"
    - "What is the 4% rule?"
    - "How should I start investing for retirement?"
    """)
