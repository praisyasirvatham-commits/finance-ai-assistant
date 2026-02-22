"""
Finance AI Assistant - CrewAI Orchestrator
Intelligent workflow routing and response synthesis
"""

from crewai import Agent, Task, Crew, Process
from typing import List, Dict, Any
import requests
import json
import os
import re
from collections import Counter

# Import Google Gemini
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

# Try the new package
try:
    import google.genai as genai_v2
    GENAI_V2_AVAILABLE = True
except ImportError:
    GENAI_V2_AVAILABLE = False

class FinanceOrchestrator:
    def __init__(self):
        # Setup LLM
        self.setup_llm()
        self.setup_agents()
        
    def setup_llm(self):
        """Setup Google Gemini LLM"""
        # Try to get Gemini API key from environment
        gemini_key = os.getenv("GEMINI_API_KEY")
        
        if gemini_key and GEMINI_AVAILABLE:
            try:
                # Use legacy google.generativeai package
                genai.configure(api_key=gemini_key)
                self.gemini_model = genai.GenerativeModel('gemini-2.0-flash')
                self.use_gemini = True
                self.use_genai_v2 = False
                print("✅ Google Gemini LLM initialized")
            except Exception as e:
                print(f"⚠️ Gemini setup failed: {e}")
                self.use_gemini = False
        else:
            print("⚠️ Gemini API key not found or package not available")
            self.use_gemini = False
            
        # Fallback to OpenAI if available
        if not self.use_gemini:
            openai_key = os.getenv("OPENAI_API_KEY")
            if openai_key:
                self.llm = "gpt-3.5-turbo"
                print("✅ OpenAI LLM configured")
            else:
                # Set mock LLM to prevent CrewAI errors
                self.llm = "mock-llm"
                # Set mock environment variables to prevent errors
                os.environ["OPENAI_API_KEY"] = "sk-mock-key-for-testing"
                print("⚠️ No LLM configured - using mock responses")
    
    def call_gemini(self, prompt: str) -> str:
        """Call Google Gemini for response"""
        try:
            if self.use_genai_v2:
                # Use new google.genai package
                response = self.gemini_model.generate_content(prompt)
                return response.text
            else:
                # Use legacy google.generativeai package
                response = self.gemini_model.generate_content(prompt)
                return response.text
        except Exception as e:
            print(f"❌ Gemini error: {e}")
            return None
    
    def setup_agents(self):
        """Setup specialized finance agents"""
        
        # Common agent configuration
        agent_config = {
            'verbose': False,
            'allow_delegation': False
        }
        
        # Only set LLM if available
        if self.use_gemini:
            agent_config['llm'] = "gemini/gemini-2.0-flash"
        elif self.llm and self.llm != "mock-llm":
            agent_config['llm'] = self.llm
        else:
            # No LLM configured - agents will work without LLM
            pass
        
        # Education Agent
        self.education_agent = Agent(
            role='Finance Education Expert',
            goal='Provide clear, educational explanations about finance concepts',
            backstory='You are an expert financial educator with deep knowledge of investment principles, financial planning, and market concepts.',
            **agent_config
        )
        
        # Portfolio Agent
        self.portfolio_agent = Agent(
            role='Portfolio Analysis Specialist',
            goal='Analyze investment portfolios and provide optimization recommendations',
            backstory='You are a seasoned portfolio manager with expertise in asset allocation, risk management, and investment strategy.',
            **agent_config
        )
        
        # Market Agent
        self.market_agent = Agent(
            role='Market Insights Analyst',
            goal='Provide market analysis and trend insights',
            backstory='You are a market analyst with deep understanding of market dynamics, technical analysis, and economic indicators.',
            **agent_config
        )
        
        # Planning Agent
        self.planning_agent = Agent(
            role='Financial Planning Advisor',
            goal='Create comprehensive financial plans and retirement strategies',
            backstory='You are a certified financial planner specializing in retirement planning, tax optimization, and long-term wealth building.',
            **agent_config
        )
        
        # Orchestrator Agent
        orchestrator_config = agent_config.copy()
        orchestrator_config['allow_delegation'] = True
        
        self.orchestrator = Agent(
            role='Finance Orchestrator',
            goal='Coordinate multiple finance agents to provide comprehensive, synthesized answers',
            backstory='You are an expert at analyzing queries, routing to appropriate specialists, and synthesizing their responses into coherent, actionable advice.',
            **orchestrator_config
        )
    
    def classify_query(self, query: str) -> List[str]:
        """Advanced NLP-based query classification with semantic understanding"""
        
        # Preprocess query
        query_processed = self.preprocess_query(query)
        query_lower = query_processed.lower()
        
        # Initialize agents and confidence scores
        agent_scores = {
            'education': 0.0,
            'portfolio': 0.0,
            'market': 0.0,
            'planning': 0.0
        }
        
        # Enhanced keyword matching with semantic patterns
        education_patterns = [
            # Direct questions
            r'\b(what|who|where|when|why|how)\b.*\b(is|are|was|were|do|does|did|can|could|should|would)\b',
            r'\b(explain|define|describe|tell me|show me|help me understand)\b',
            # Learning concepts
            r'\b(learn|understand|study|teach|educate|concept|principle|basics|fundamentals|introduction|tutorial|guide)\b',
            # Financial education terms
            r'\b(meaning|definition|example|overview|summary|breakdown)\b'
        ]
        
        portfolio_patterns = [
            # Investment actions
            r'\b(invest|investing|investment|buy|sell|trade|trading|portfolio|allocation|diversify)\b',
            # Asset types
            r'\b(stock|bond|etf|mutual fund|crypto|cryptocurrency|asset|securities)\b',
            # Portfolio management
            r'\b(risk|return|performance|volatility|correlation|rebalance|optimize)\b',
            # Financial metrics
            r'\b(yield|dividend|interest|capital|gain|loss|profit|roi)\b'
        ]
        
        market_patterns = [
            # Market analysis
            r'\b(market|markets|marketplace|stock market|financial market)\b',
            # Economic indicators
            r'\b(economy|economic|recession|inflation|interest rates|gdp|unemployment)\b',
            # Market trends
            r'\b(trend|trending|bull|bear|bullish|bearish|volatile|volatility)\b',
            # Technical analysis
            r'\b(technical|fundamental|analysis|chart|graph|indicator|signal)\b'
        ]
        
        planning_patterns = [
            # Future planning
            r'\b(plan|planning|future|goal|target|objective|strategy)\b',
            # Retirement and savings
            r'\b(retire|retirement|save|saving|nest egg|pension|401k|ira)\b',
            # Financial planning
            r'\b(budget|budgeting|expense|income|cash flow|financial planning)\b',
            # Life events
            r'\b(college|education|house|home|car|wedding|family)\b'
        ]
        
        # Calculate scores based on pattern matches
        pattern_groups = [
            ('education', education_patterns),
            ('portfolio', portfolio_patterns),
            ('market', market_patterns),
            ('planning', planning_patterns)
        ]
        
        for agent_name, patterns in pattern_groups:
            for pattern in patterns:
                matches = re.findall(pattern, query_lower, re.IGNORECASE)
                if matches:
                    # Weight by match type and complexity
                    weight = 1.0
                    if any(word in query_lower for word in ['what', 'how', 'why', 'explain']):
                        weight = 1.5  # Higher weight for questions
                    if len(matches[0]) > 10:  # Longer matches get higher weight
                        weight = 1.2
                    agent_scores[agent_name] += weight * len(matches)
        
        # Semantic context analysis
        semantic_context = self.analyze_semantic_context(query_processed)
        for agent, score in semantic_context.items():
            agent_scores[agent] += score
        
        # Query complexity analysis
        complexity_score = self.analyze_query_complexity(query_processed)
        
        # Multi-agent detection for complex queries
        multi_agent_indicators = [
            r'\b(and|also|plus|in addition|furthermore|additionally)\b',
            r'\b(both|multiple|several|different|various)\b',
            r'\b(compare|versus|vs|or|either)\b'
        ]
        
        multi_agent_boost = 0.0
        for indicator in multi_agent_indicators:
            if re.search(indicator, query_lower, re.IGNORECASE):
                multi_agent_boost = 0.5
                break
        
        # Apply multi-agent boost
        if multi_agent_boost > 0:
            top_agents = sorted(agent_scores.items(), key=lambda x: x[1], reverse=True)[:2]
            for agent, score in top_agents:
                agent_scores[agent] += multi_agent_boost
        
        # Determine agents needed based on scores
        threshold = 0.5  # Minimum score to activate agent
        agents_needed = [agent for agent, score in agent_scores.items() if score >= threshold]
        
        # Ensure at least one agent
        if not agents_needed:
            agents_needed = ['education']
        
        # Sort by confidence (highest first)
        agents_needed.sort(key=lambda x: agent_scores[x], reverse=True)
        
        return agents_needed
    
    def preprocess_query(self, query: str) -> str:
        """Preprocess query for better NLP analysis"""
        # Remove extra whitespace and normalize
        query = re.sub(r'\s+', ' ', query.strip())
        
        # Expand common contractions
        contractions = {
            "what's": "what is",
            "how's": "how is",
            "don't": "do not",
            "won't": "will not",
            "can't": "cannot",
            "should've": "should have",
            "could've": "could have"
        }
        
        for contraction, expansion in contractions.items():
            query = query.replace(contraction, expansion)
        
        return query
    
    def analyze_semantic_context(self, query: str) -> Dict[str, float]:
        """Analyze semantic context of the query"""
        context_scores = {
            'education': 0.0,
            'portfolio': 0.0,
            'market': 0.0,
            'planning': 0.0
        }
        
        # Financial concepts mapping
        concept_mappings = {
            # Education concepts
            'definition': 'education',
            'meaning': 'education',
            'tutorial': 'education',
            'learning': 'education',
            'understanding': 'education',
            
            # Portfolio concepts
            'investment': 'portfolio',
            'allocation': 'portfolio',
            'diversification': 'portfolio',
            'risk management': 'portfolio',
            'asset': 'portfolio',
            
            # Market concepts
            'trend': 'market',
            'analysis': 'market',
            'forecast': 'market',
            'prediction': 'market',
            'economic': 'market',
            
            # Planning concepts
            'retirement': 'planning',
            'savings': 'planning',
            'budget': 'planning',
            'financial plan': 'planning',
            'goal': 'planning'
        }
        
        words = query.lower().split()
        for word in words:
            for concept, agent in concept_mappings.items():
                if concept in word or word in concept:
                    context_scores[agent] += 0.3
        
        return context_scores
    
    def analyze_query_complexity(self, query: str) -> float:
        """Analyze query complexity for agent selection"""
        complexity = 0.0
        
        # Length complexity
        word_count = len(query.split())
        if word_count > 10:
            complexity += 0.2
        if word_count > 20:
            complexity += 0.3
        
        # Question complexity
        question_words = ['what', 'how', 'why', 'when', 'where', 'which', 'who']
        question_count = sum(1 for word in question_words if word in query.lower())
        if question_count > 1:
            complexity += 0.2 * question_count
        
        # Conditional complexity
        conditional_words = ['if', 'when', 'unless', 'provided that', 'assuming']
        for word in conditional_words:
            if word in query.lower():
                complexity += 0.3
        
        return complexity
    
    def create_mock_response(self, query: str, agents_needed: List[str]) -> str:
        """Create mock response for testing without LLM"""
        responses = {
            'education': f"📚 **Educational Explanation**: {query} is an important financial concept that involves understanding key principles and best practices.",
            'portfolio': f"📊 **Portfolio Analysis**: Based on your query about {query}, I recommend diversifying across different asset classes and maintaining a balanced risk profile.",
            'market': f"📈 **Market Analysis**: Current market conditions regarding {query} show positive trends with careful monitoring recommended.",
            'planning': f"🎯 **Financial Planning**: For {query}, creating a structured plan with clear milestones and regular reviews is essential."
        }
        
        # Combine responses from needed agents
        combined_response = []
        for agent in agents_needed:
            if agent in responses:
                combined_response.append(responses[agent])
        
        if not combined_response:
            combined_response.append(responses['education'])
        
        return "\n\n".join(combined_response)
    
    def create_gemini_response(self, query: str, agents_needed: List[str], rag_context: str = "") -> str:
        """Create response using Google Gemini"""
        if not self.use_gemini:
            return None
            
        # Build prompt based on agents needed
        agent_prompts = {
            'education': "Provide a clear educational explanation",
            'portfolio': "Analyze portfolio implications and give investment advice",
            'market': "Provide market analysis and trend insights",
            'planning': "Give financial planning advice and strategies"
        }
        
        prompt_parts = []
        for agent in agents_needed:
            if agent in agent_prompts:
                prompt_parts.append(f"As a {agent.replace('_', ' ').title()} expert, {agent_prompts[agent]}.")
        
        prompt = f"""
You are a coordinated team of financial experts. Based on the user query: "{query}"

{' '.join(prompt_parts)}

{rag_context if rag_context else ''}

Please provide a comprehensive, unified response that addresses all aspects of the query. Be clear, educational, and actionable.
"""
        
        try:
            response = self.call_gemini(prompt)
            return response
        except Exception as e:
            print(f"❌ Gemini response error: {e}")
            return None
    
    def process_query(self, query: str, use_rag: bool = True) -> Dict[str, Any]:
        """Process query using CrewAI orchestration or LLM responses"""
        
        # Classify query
        agents_needed = self.classify_query(query)
        
        # Get RAG context for education queries
        rag_context = ""
        if use_rag and 'education' in agents_needed:
            try:
                rag_response = requests.post(
                    "http://localhost:8002/query",
                    json={
                        "query": query,
                        "top_k": 3,
                        "similarity_threshold": 0.0
                    },
                    timeout=10
                )
                if rag_response.status_code == 200:
                    rag_data = rag_response.json()
                    rag_context = rag_data.get('answer', '')
            except:
                pass
        
        # Try Google Gemini first
        if self.use_gemini:
            gemini_response = self.create_gemini_response(query, agents_needed, rag_context)
            if gemini_response:
                return {
                    "status": "success",
                    "response": gemini_response,
                    "agents_used": agents_needed,
                    "rag_context": rag_context,
                    "llm_used": "Google Gemini"
                }
        
        # Try CrewAI if OpenAI key is available
        elif self.llm and self.llm.startswith("gpt"):
            try:
                # Create tasks
                tasks = self.create_tasks(query, agents_needed)
                
                # Add RAG context to education task if available
                if rag_context and tasks:
                    tasks[0].description += f"\n\nAdditional Context: {rag_context}"
                
                # Create crew
                crew = Crew(
                    agents=[
                        self.education_agent if 'education' in agents_needed else None,
                        self.portfolio_agent if 'portfolio' in agents_needed else None,
                        self.market_agent if 'market' in agents_needed else None,
                        self.planning_agent if 'planning' in agents_needed else None,
                        self.orchestrator
                    ],
                    tasks=tasks,
                    process=Process.sequential,
                    verbose=False
                )
                
                # Execute crew
                result = crew.kickoff()
                return {
                    "status": "success",
                    "response": str(result),
                    "agents_used": agents_needed,
                    "rag_context": rag_context,
                    "llm_used": "OpenAI GPT"
                }
            except Exception as e:
                # Fallback to mock response
                pass
        
        # Mock response fallback
        mock_response = self.create_mock_response(query, agents_needed)
        if rag_context:
            mock_response += f"\n\n📚 **RAG Context**: {rag_context}"
        
        return {
            "status": "success",
            "response": mock_response,
            "agents_used": agents_needed,
            "rag_context": rag_context,
            "llm_used": "Mock Responses",
            "mock_mode": True
        }
    
    def create_tasks(self, query: str, agents_needed: List[str]) -> List[Task]:
        """Create tasks for appropriate agents"""
        tasks = []
        
        if 'education' in agents_needed:
            education_task = Task(
                description=f"Provide educational explanation for: {query}",
                agent=self.education_agent,
                expected_output="Clear, educational explanation with examples and key concepts"
            )
            tasks.append(education_task)
        
        if 'portfolio' in agents_needed:
            portfolio_task = Task(
                description=f"Analyze portfolio-related query: {query}",
                agent=self.portfolio_agent,
                expected_output="Portfolio analysis with specific recommendations and risk assessment"
            )
            tasks.append(portfolio_task)
        
        if 'market' in agents_needed:
            market_task = Task(
                description=f"Provide market analysis for: {query}",
                agent=self.market_agent,
                expected_output="Market insights with current trends and data-driven analysis"
            )
            tasks.append(market_task)
        
        if 'planning' in agents_needed:
            planning_task = Task(
                description=f"Create financial planning advice for: {query}",
                agent=self.planning_agent,
                expected_output="Comprehensive financial plan with actionable steps"
            )
            tasks.append(planning_task)
        
        # Synthesis task
        synthesis_task = Task(
            description=f"Synthesize all expert responses into a comprehensive answer for: {query}",
            agent=self.orchestrator,
            expected_output="Unified, coherent response that combines all expert insights",
            context=tasks
        )
        tasks.append(synthesis_task)
        
        return tasks
