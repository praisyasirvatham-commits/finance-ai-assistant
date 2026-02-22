#!/usr/bin/env python3
"""
Setup script for Portfolio Analysis Agent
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
    print("🚀 Portfolio Analysis Agent Setup")
    print("This script will set up the Portfolio Analysis Agent environment.")
    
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
    
    # Check if Python 3.8+ is available
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version}")
    
    # Create virtual environment if it doesn't exist
    venv_path = Path("portfolio_venv")
    if not venv_path.exists():
        print("\n📦 Creating virtual environment...")
        if not run_command(f"{sys.executable} -m venv portfolio_venv", "Create virtual environment"):
            sys.exit(1)
    else:
        print("✅ Virtual environment already exists")
    
    # Determine activation script
    if os.name == 'nt':  # Windows
        activate_cmd = "portfolio_venv\\Scripts\\activate"
        pip_cmd = "portfolio_venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        activate_cmd = "source portfolio_venv/bin/activate"
        pip_cmd = "portfolio_venv/bin/pip"
    
    # Upgrade pip
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrade pip"):
        print("⚠️  Warning: Could not upgrade pip")
    
    # Install requirements
    print("\n📚 Installing Portfolio Analysis packages...")
    if not run_command(f"{pip_cmd} install -r portfolio_requirements.txt", "Install portfolio requirements"):
        print("❌ Failed to install requirements!")
        sys.exit(1)
    
    # Create necessary directories
    directories = ["logs", "data"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    # Print setup completion message
    print("\n" + "="*60)
    print("🎉 PORTFOLIO ANALYSIS SETUP COMPLETED!")
    print("="*60)
    print("\n📋 Next Steps:")
    print("1. Configure API keys in .env file (optional)")
    print("2. Start Portfolio Analysis Agent:")
    print(f"   {activate_cmd} && python portfolio_analysis_agent.py")
    print("\n3. Start Dashboard:")
    print(f"   {activate_cmd} && streamlit run portfolio_dashboard.py")
    print("\n4. Open Dashboard:")
    print("   http://localhost:8501")
    
    print("\n📊 Available Features:")
    print("   • Real-time market data (Yahoo Finance, Finnhub, Alpha Vantage)")
    print("   • Portfolio creation and management")
    print("   • Risk analysis and metrics calculation")
    print("   • Diversification scoring")
    print("   • Interactive visualizations")
    print("   • Portfolio recommendations")
    
    print("\n🔗 API Endpoints:")
    print("   • Portfolio Agent: http://localhost:8003")
    print("   • Dashboard: http://localhost:8501")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
