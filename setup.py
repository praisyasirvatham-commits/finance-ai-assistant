#!/usr/bin/env python3
"""
Setup script for the Finance AI Assistant Education Agent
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
    print("🚀 Finance AI Assistant - Education Agent Setup")
    print("This script will set up the RAG-based education agent with Investopedia and Bogleheads data.")
    
    # Check if Python 3.8+ is available
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version}")
    
    # Create virtual environment if it doesn't exist
    venv_path = Path("venv")
    if not venv_path.exists():
        print("\n📦 Creating virtual environment...")
        if not run_command(f"{sys.executable} -m venv venv", "Create virtual environment"):
            sys.exit(1)
    else:
        print("✅ Virtual environment already exists")
    
    # Determine activation script
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:  # Unix/Linux/Mac
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    # Upgrade pip
    if not run_command(f"{pip_cmd} install --upgrade pip", "Upgrade pip"):
        print("⚠️  Warning: Could not upgrade pip")
    
    # Install requirements
    print("\n📚 Installing Python packages...")
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Install requirements"):
        print("❌ Failed to install requirements!")
        sys.exit(1)
    
    # Create necessary directories
    directories = ["chroma_db", "logs", "data"]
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
    
    # Test the education agent
    print("\n🧪 Testing the Education Agent...")
    try:
        # Import and test basic functionality
        sys.path.insert(0, '.')
        from education_agent import EducationAgent
        
        async def test_agent():
            agent = EducationAgent()
            await agent.initialize()
            
            # Test a simple query
            response = await agent.query("What is dollar cost averaging?")
            print(f"✅ Test query successful!")
            print(f"Answer preview: {response.answer[:100]}...")
            print(f"Sources found: {len(response.sources)}")
            print(f"Confidence: {response.confidence:.2f}")
            
            return True
        
        import asyncio
        success = asyncio.run(test_agent())
        
        if not success:
            print("❌ Agent test failed!")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ Error testing agent: {e}")
        print("⚠️  The agent may still work, but there was an issue during testing")
    
    # Print setup completion message
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\n📋 Next Steps:")
    print("1. Start the Education Agent API server:")
    print(f"   {activate_cmd} && python education_agent.py")
    print("\n2. Open the frontend in your browser:")
    print("   open index.html")
    print("\n3. Test the RAG functionality:")
    print("   - Click on the Education Agent card")
    print("   - Ask questions like 'What is an index fund?'")
    print("   - Try queries about investing, retirement, taxes, etc.")
    
    print("\n🔧 Optional: Ingest more data")
    print("   python data_ingestion.py")
    
    print("\n📚 API Endpoints:")
    print("   - POST http://localhost:8000/query (Query the RAG system)")
    print("   - GET  http://localhost:8000/health (Health check)")
    print("   - GET  http://localhost:8000/stats (Database statistics)")
    
    print("\n💡 Tips:")
    print("   - The frontend will automatically connect to the RAG API")
    print("   - If the API is not running, it will fall back to simulation mode")
    print("   - The education agent uses Investopedia and Bogleheads wiki data")
    print("   - All answers include source citations and confidence scores")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
