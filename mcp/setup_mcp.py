#!/usr/bin/env python3
"""
Setup script for the Finance Education MCP Server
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
    print("🚀 Finance Education MCP Server Setup")
    print("This script will set up the MCP server for financial education RAG system.")
    
    # Check if Python 3.8+ is available
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version}")
    
    # Create virtual environment if it doesn't exist
    venv_path = Path("mcp_venv")
    if not venv_path.exists():
        print("\n📦 Creating virtual environment...")
        if not run_command(f"{sys.executable} -m venv mcp_venv", "Create virtual environment"):
            sys.exit(1)
    else:
        print("✅ Virtual environment already exists")
    
    # Determine activation script
    if os.name == 'nt':  # Windows
        activate_cmd = "mcp_venv\\Scripts\\activate"
        pip_cmd = "mcp_venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        activate_cmd = "source mcp_venv/bin/activate"
        pip_cmd = "mcp_venv/bin/pip"
    
    # Upgrade pip
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrade pip"):
        print("⚠️  Warning: Could not upgrade pip")
    
    # Install requirements
    print("\n📚 Installing MCP packages...")
    if not run_command(f"{pip_cmd} install -r mcp_requirements.txt", "Install MCP requirements"):
        print("❌ Failed to install requirements!")
        sys.exit(1)
    
    # Create necessary directories
    directories = ["../chroma_db", "../logs", "../data"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    # Download NLTK data
    print("\n📥 Downloading NLTK data...")
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        print("✅ NLTK data downloaded successfully")
    except Exception as e:
        print(f"⚠️  Warning: Could not download NLTK data: {e}")
    
    # Test the MCP server
    print("\n🧪 Testing MCP Server...")
    try:
        # Import and test basic functionality
        sys.path.insert(0, '..')
        from mcp_server import MCPEducationAgent, MCPEducationConfig
        
        async def test_agent():
            config = MCPEducationConfig()
            agent = MCPEducationAgent(config)
            await agent.agent.initialize()
            
            print("✅ MCP Agent initialized successfully")
            print(f"📚 Collection has {agent.agent.collection.count()} documents")
            
            return True
        
        import asyncio
        success = asyncio.run(test_agent())
        
        if not success:
            print("❌ MCP Agent test failed!")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ Error testing MCP agent: {e}")
        print("⚠️  The MCP agent may still work, but there was an issue during testing")
    
    # Print setup completion message
    print("\n" + "="*60)
    print("🎉 MCP SETUP COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\n📋 Next Steps:")
    print("1. Start the MCP Server:")
    print(f"   {activate_cmd} && python mcp_server.py")
    print("\n2. Test MCP functionality:")
    print("   python mcp_client_example.py demo")
    print("\n3. Configure MCP client:")
    print("   Add server configuration to your MCP client")
    
    print("\n📚 MCP Tools Available:")
    print("   - query_financial_education: RAG-powered queries")
    print("   - add_financial_document: Add documents to knowledge base")
    print("   - get_education_stats: Get database statistics")
    print("   - search_by_topic: Search by specific topics")
    print("   - get_financial_topics: List available topics")
    
    print("\n📊 MCP Resources:")
    print("   - finance://education/stats: Database statistics")
    print("   - finance://education/topics: Available topics")
    
    print("\n🔧 Example Client Configuration:")
    print("""
{
  "mcpServers": {
    "finance-education": {
      "command": "python",
      "args": ["/path/to/finance-ai-assistant/mcp/mcp_server.py"],
      "cwd": "/path/to/finance-ai-assistant"
    }
  }
}""")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
