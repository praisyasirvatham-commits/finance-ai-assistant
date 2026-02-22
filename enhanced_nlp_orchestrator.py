#!/usr/bin/env python3
"""
Enhanced Finance AI Assistant - Advanced NLP Orchestrator
Natural Language Understanding and Generation with Multi-Agent Coordination
"""

from crewai import Agent, Task, Crew, Process
from typing import List, Dict, Any
import requests
import json
import os
import re
from collections import Counter

class EnhancedFinanceOrchestrator:
    def __init__(self):
        # Setup LLM
        self.setup_llm()
        self.setup_agents()
        
    def setup_llm(self):
        """Setup Google Gemini LLM"""
        # Try to get Gemini API key from environment
        gemini_key = os.getenv("GEMINI_API_KEY")
        
        if gemini_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=gemini_key)
                self.gemini_model = genai.GenerativeModel('gemini-2.0-flash')
                self.use_gemini = True
                print("✅ Google Gemini LLM initialized")
            except Exception as e:
                print(f"⚠️ Gemini setup failed: {e}")
                self.use_gemini = False
        else:
            print("⚠️ Gemini API key not found")
            self.use_gemini = False
            
        # Fallback to OpenAI if available
        if not self.use_gemini:
            openai_key = os.getenv("OPENAI_API_KEY")
            if openai_key:
                self.llm = "gpt-3.5-turbo"
                print("✅ OpenAI LLM configured")
            else:
                self.llm = "mock-llm"
                os.environ["OPENAI_API_KEY"] = "sk-mock-key-for-testing"
                print("⚠️ No LLM configured - using mock responses")
    
    def setup_agents(self):
        """Setup specialized finance agents"""
        
        # Common agent configuration
        agent_config = {
            'verbose': False,
            'allow_delegation': False
        }
        
        if self.use_gemini:
            agent_config['llm'] = self.gemini_model
        elif self.llm and self.llm != "mock-llm":
            agent_config['llm'] = self.llm
        else:
            pass
        
        # Education Agent
        self.education_agent = Agent(
            role='Finance Education Expert',
            goal='Provide clear, educational explanations about finance concepts with natural language',
            backstory='You are an expert financial educator who excels at explaining complex financial concepts in simple, relatable terms using analogies and real-world examples.',
            **agent_config
        )
        
        # Portfolio Agent
        self.portfolio_agent = Agent(
            role='Portfolio Analysis Specialist',
            goal='Analyze investment portfolios and provide optimization recommendations with clear explanations',
            backstory='You are a seasoned portfolio manager who provides data-driven advice with specific, actionable recommendations.',
            **agent_config
        )
        
        # Market Agent
        self.market_agent = Agent(
            role='Market Insights Analyst',
            goal='Provide market analysis and trend insights with natural language explanations',
            backstory='You are a market analyst who translates complex market data into clear, actionable insights.',
            **agent_config
        )
        
        # Planning Agent
        self.planning_agent = Agent(
            role='Financial Planning Advisor',
            goal='Create comprehensive financial plans and retirement strategies with conversational guidance',
            backstory='You are a certified financial planner who creates structured, achievable financial plans.',
            **agent_config
        )
        
        # Orchestrator Agent
        orchestrator_config = agent_config.copy()
        orchestrator_config['allow_delegation'] = True
        
        self.orchestrator = Agent(
            role='Finance Orchestrator',
            goal='Coordinate multiple finance agents to provide comprehensive, synthesized answers with natural language flow',
            backstory='You are an expert at analyzing queries, routing to appropriate specialists, and synthesizing their responses into coherent, conversational advice.',
            **orchestrator_config
        )
    
    def advanced_nlp_classification(self, query: str) -> Dict[str, Any]:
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
        
        return {
            'agents_needed': agents_needed,
            'agent_scores': agent_scores,
            'complexity_score': complexity_score,
            'multi_agent': multi_agent_boost > 0
        }
    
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
    
    def analyze_query_intent(self, query: str) -> Dict[str, Any]:
        """Analyze user query intent and context"""
        query_lower = query.lower()
        
        # Intent classification
        intent_patterns = {
            'question': r'\b(what|how|why|when|where|which|who|can|could|should|would|is|are|do|does)\b',
            'comparison': r'\b(compare|versus|vs|better|worst|best|difference|between)\b',
            'recommendation': r'\b(recommend|suggest|advise|should|could|would|consider)\b',
            'explanation': r'\b(explain|define|describe|tell me|show me|meaning|what is)\b',
            'planning': r'\b(plan|planning|strategy|steps|how to)\b'
        }
        
        intent = 'general'
        for intent_name, pattern in intent_patterns.items():
            if re.search(pattern, query_lower, re.IGNORECASE):
                intent = intent_name
                break
        
        # Entity extraction
        entities = []
        entity_patterns = {
            'amount': r'\$\d+|\d+\s*(dollars?|usd?)',
            'percentage': r'\d+%',
            'timeframe': r'\b(years?|months?|weeks?|days?|short|long|medium)\b',
            'financial_terms': r'\b(401k|ira|roth|stock|bond|etf|crypto|portfolio|diversification|risk|return|inflation|interest|retirement|savings|budget|investment)\b'
        }
        
        for entity_type, pattern in entity_patterns.items():
            matches = re.findall(pattern, query_lower, re.IGNORECASE)
            if matches:
                entities.extend([f"{entity_type}: {match}" for match in matches])
        
        # Sentiment analysis
        sentiment_words = {
            'positive': ['good', 'great', 'excellent', 'best', 'optimal', 'ideal', 'perfect'],
            'negative': ['bad', 'terrible', 'worst', 'poor', 'risk', 'danger', 'loss'],
            'uncertain': ['maybe', 'perhaps', 'possibly', 'might', 'could', 'uncertain', 'not sure']
        }
        
        sentiment = 'neutral'
        for sentiment_type, words in sentiment_words.items():
            if any(word in query_lower for word in words):
                sentiment = sentiment_type
                break
        
        return {
            'intent': intent,
            'entities': entities,
            'sentiment': sentiment,
            'complexity': 'high' if len(query.split()) > 15 else 'medium' if len(query.split()) > 8 else 'low'
        }
    
    def create_enhanced_prompt(self, query: str, agents_needed: List[str], rag_context: str = "") -> str:
        """Create enhanced prompt for better natural language generation"""
        
        # Analyze query for context
        query_analysis = self.analyze_query_intent(query)
        
        # Build enhanced prompt based on agents needed
        agent_prompts = {
            'education': "As a finance education expert, provide clear, educational explanations with examples and practical applications. Use analogies and simple language to make complex concepts understandable.",
            'portfolio': "As a portfolio analysis specialist, provide data-driven investment advice with specific recommendations, risk assessments, and actionable strategies. Include concrete examples and consider different risk profiles.",
            'market': "As a market insights analyst, provide current market analysis with trends, data points, and forward-looking insights. Use technical analysis concepts and explain market indicators clearly.",
            'planning': "As a financial planning advisor, provide comprehensive financial planning advice with specific steps, timelines, and measurable goals. Include budget recommendations and savings strategies."
        }
        
        prompt_parts = []
        for agent in agents_needed:
            if agent in agent_prompts:
                prompt_parts.append(f"As a {agent.replace('_', ' ').title()} expert, {agent_prompts[agent]}.")
        
        # Enhanced prompt with NLP considerations
        prompt = f"""
You are a coordinated team of financial experts providing comprehensive financial advice with exceptional natural language skills.

USER QUERY: "{query}"

QUERY ANALYSIS:
- Intent: {query_analysis['intent']}
- Complexity: {query_analysis['complexity']}
- Entities: {query_analysis['entities']}
- Sentiment: {query_analysis['sentiment']}

EXPERT ROLES:
{' '.join(prompt_parts)}

ADVANCED NATURAL LANGUAGE GENERATION GUIDELINES:
1. **Conversational Flow**: Write as if having a natural conversation, not just providing information
2. **Context Awareness**: Incorporate the user's specific situation, entities, and sentiment
3. **Adaptive Language**: Match your language complexity to the user's query complexity
4. **Emotional Intelligence**: Respond appropriately to the user's sentiment (positive/negative/uncertain)
5. **Actionable Advice**: Provide concrete, actionable steps with clear next actions
6. **Educational Value**: Explain concepts clearly with relevant, real-world examples
7. **Comprehensive Coverage**: Address all aspects of the user's query thoroughly
8. **Professional Yet Approachable**: Maintain expert credibility while being warm and accessible

RESPONSE STRUCTURE:
1. **Opening**: Start with a natural, conversational opening that acknowledges the user's situation
2. **Direct Answer**: Provide a clear, direct answer to the core question
3. **Detailed Explanation**: Elaborate with examples, data, and reasoning
4. **Specific Recommendations**: Give actionable steps or strategies
5. **Contextual Closing**: End with relevant next steps or follow-up considerations

{rag_context if rag_context else ''}

Please generate a comprehensive, natural-sounding response that demonstrates deep financial expertise while being conversational, empathetic, and highly helpful.
"""
        
        return prompt
    
    def enhance_response_natural_language(self, response: str, query_analysis: Dict[str, Any]) -> str:
        """Enhance response with better natural language characteristics"""
        
        # Add conversational elements based on query intent
        enhancements = []
        
        if query_analysis['intent'] == 'question':
            enhancements.append("Start with a direct answer to the question")
        
        if query_analysis['sentiment'] == 'uncertain':
            enhancements.append("Include reassuring language and acknowledge uncertainty")
        
        if query_analysis['complexity'] == 'high':
            enhancements.append("Break down complex information into digestible parts")
        
        # Add entity-specific context
        if query_analysis['entities']:
            for entity in query_analysis['entities']:
                if 'amount' in entity:
                    enhancements.append("Address the specific financial amount mentioned")
                elif 'timeframe' in entity:
                    enhancements.append("Consider the time horizon mentioned")
        
        # For now, return the original response (enhancements would be applied in real implementation)
        return response
    
    def process_query(self, query: str, use_rag: bool = True) -> Dict[str, Any]:
        """Process query using advanced NLP and CrewAI orchestration"""
        
        # Advanced NLP classification
        classification_result = self.advanced_nlp_classification(query)
        agents_needed = classification_result['agents_needed']
        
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
        
        # Try Google Gemini with enhanced NLP
        if self.use_gemini:
            enhanced_prompt = self.create_enhanced_prompt(query, agents_needed, rag_context)
            try:
                response = self.gemini_model.generate_content(enhanced_prompt)
                if response and response.text:
                    query_analysis = self.analyze_query_intent(query)
                    enhanced_response = self.enhance_response_natural_language(response.text, query_analysis)
                    return {
                        "status": "success",
                        "response": enhanced_response,
                        "agents_used": agents_needed,
                        "rag_context": rag_context,
                        "llm_used": "Google Gemini (Enhanced NLP)",
                        "classification": classification_result
                    }
            except Exception as e:
                print(f"❌ Enhanced Gemini error: {e}")
        
        # Fallback to mock responses with enhanced NLP
        mock_responses = {
            'education': f"📚 **Educational Explanation**: Based on your query about {query}, I'll provide a clear explanation with practical examples. This concept is fundamental to financial literacy and understanding it will help you make better decisions.",
            'portfolio': f"📊 **Portfolio Analysis**: Regarding your question about {query}, I recommend a diversified approach tailored to your risk tolerance and time horizon. Consider asset allocation across different classes for optimal returns.",
            'market': f"📈 **Market Analysis**: Current market conditions related to {query} show interesting patterns. I recommend monitoring key indicators and considering both technical and fundamental factors for informed decisions.",
            'planning': f"🎯 **Financial Planning**: For your {query} goals, creating a structured plan with clear milestones is essential. I suggest breaking this down into actionable steps with regular progress reviews."
        }
        
        # Combine responses from needed agents
        combined_response = []
        for agent in agents_needed:
            if agent in mock_responses:
                combined_response.append(mock_responses[agent])
        
        if not combined_response:
            combined_response.append(mock_responses['education'])
        
        final_response = "\n\n".join(combined_response)
        if rag_context:
            final_response += f"\n\n📚 **Enhanced Context**: {rag_context}"
        
        return {
            "status": "success",
            "response": final_response,
            "agents_used": agents_needed,
            "rag_context": rag_context,
            "llm_used": "Enhanced Mock Responses",
            "classification": classification_result
        }

# Test the enhanced orchestrator
if __name__ == "__main__":
    orchestrator = EnhancedFinanceOrchestrator()
    
    test_queries = [
        "What is dollar cost averaging and how does it work for retirement planning?",
        "Should I diversify my portfolio with stocks and bonds or focus on ETFs?",
        "What are current market trends affecting tech stocks and should I be concerned?",
        "How much should I save for retirement if I want to retire at 65 with $1 million?"
    ]
    
    for query in test_queries:
        print(f"\n🔍 Query: {query}")
        print("-" * 60)
        
        result = orchestrator.process_query(query, use_rag=False)
        
        print(f"🤖 Agents: {result['agents_used']}")
        print(f"🧠 LLM: {result['llm_used']}")
        print(f"📊 Classification: {result.get('classification', {}).get('multi_agent', False)}")
        print(f"💬 Response Preview: {result['response'][:200]}...")
        print("=" * 60)
