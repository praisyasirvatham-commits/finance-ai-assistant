#!/usr/bin/env python3
"""
Setup script for Portfolio Analysis MCP Server
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ Success!")
        if result.stdout:
            print("Output:", result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("❌ Error!")
        print("Error message:", e.stderr)
        return False

def main():
    """Main setup function"""
    print("🚀 Portfolio Analysis MCP Server Setup")
    print("This script will set up the Portfolio Analysis MCP Server environment.")
    
    # Check if Python 3.8+ is available
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version}")
    
    # Check for .env file
    env_file = Path(".env")
    if not env_file.exists():
        print("\n⚠️  .env file not found!")
        print("Please copy .env.example to .env and add your API keys:")
        print("- FINNHUB_API_KEY (optional)")
        print("- ALPHA_VANTAGE_API_KEY (optional)")  
        print("- VFINANCE_API_KEY (optional)")
        print("\nNote: Yahoo Finance works without API keys")
        print("Continuing with Yahoo Finance only...")
    else:
        print("✅ .env file found")
    
    # Create virtual environment if it doesn't exist
    venv_path = Path("portfolio_mcp_venv")
    if not venv_path.exists():
        print("\n📦 Creating virtual environment...")
        if not run_command(f"{sys.executable} -m venv portfolio_mcp_venv", "Create virtual environment"):
            sys.exit(1)
    else:
        print("✅ Virtual environment already exists")
    
    # Determine activation script
    if os.name == 'nt':  # Windows
        activate_cmd = "portfolio_mcp_venv\\Scripts\\activate"
        pip_cmd = "portfolio_mcp_venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        activate_cmd = "source portfolio_mcp_venv/bin/activate"
        pip_cmd = "portfolio_mcp_venv/bin/pip"
    
    # Upgrade pip
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrade pip"):
        print("⚠️  Warning: Could not upgrade pip")
    
    # Install requirements
    print("\n📚 Installing Portfolio MCP packages...")
    if not run_command(f"{pip_cmd} install -r portfolio_requirements.txt", "Install portfolio MCP requirements"):
        print("❌ Failed to install requirements!")
        sys.exit(1)
    
    # Create necessary directories
    directories = ["logs", "data"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    # Print setup completion message
    print("\n" + "="*60)
    print("🎉 PORTFOLIO MCP SERVER SETUP COMPLETED!")
    print("="*60)
    print("\n📋 Next Steps:")
    print("1. Configure API keys in .env file (optional)")
    print("2. Start Portfolio MCP Server:")
    print(f"   {activate_cmd} && python portfolio_mcp_server.py")
    print("\n3. Test MCP Server:")
    print(f"   {activate_cmd} && python portfolio_mcp_client.py demo")
    print("\n4. Interactive Mode:")
    print(f"   {activate_cmd} && python portfolio_mcp_client.py interactive")
    
    print("\n📊 Available MCP Tools:")
    print("   • create_portfolio - Create investment portfolios")
    print("   • analyze_portfolio - Comprehensive portfolio analysis")
    print("   • update_portfolio_prices - Update with real-time data")
    print("   • get_portfolio_summary - Get portfolio holdings")
    print("   • get_real_time_quote - Real-time market data")
    print("   • get_market_overview - Market indices overview")
    print("   • search_symbols - Search for stock symbols")
    print("   • list_portfolios - List all portfolios")
    print("   • delete_portfolio - Remove portfolios")
    
    print("\n📋 Available MCP Resources:")
    print("   • portfolio://portfolios - List all portfolios")
    print("   • portfolio://market-overview - Market indices data")
    print("   • portfolio://analysis/{name} - Portfolio analysis results")
    
    print("\n🔗 MCP Configuration:")
    print("   Server Name: portfolio-analysis-agent")
    print("   Server Version: 1.0.0")
    print("   Real-time Data: Yahoo Finance, Finnhub, Alpha Vantage, Vfinance")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
