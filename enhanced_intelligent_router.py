#!/usr/bin/env python3
"""
Enhanced Intelligent Router for Finance AI Assistant
Advanced NLP-based query classification and intelligent system routing
"""

import re
import json
from typing import Dict, List, Any, Tuple
from enum import Enum

class FinanceSystem(Enum):
    """Available Finance AI Assistant Systems"""
    EDUCATION_RAG = "Education RAG System"
    PORTFOLIO_MCP = "Portfolio Analysis MCP"
    MARKET_DATA = "Market Data Service"
    FINANCIAL_PLANNING = "Financial Planning Tools"
    CREWAI_ORCHESTRATOR = "CrewAI Multi-Agent System"
    ENHANCED_NLP = "Enhanced NLP Orchestrator"
    STREAMLIT_INTERFACE = "Streamlit Web Interface"

class EnhancedIntelligentRouter:
    """Enhanced intelligent routing system with advanced NLP capabilities"""
    
    def __init__(self):
        self.routing_rules = self._initialize_routing_rules()
        self.system_capabilities = self._initialize_system_capabilities()
    
    def _initialize_routing_rules(self) -> Dict[str, Any]:
        """Initialize intelligent routing rules"""
        return {
            # Query type patterns with enhanced NLP
            'query_patterns': {
                'education_basic': [
                    r'\b(what is|define|explain|meaning of|tell me about)\b.*(concept|principle|term|definition)',
                    r'\b(how does|how do|how to)\b.*(work|function|operate|calculate)',
                    r'\b(learn|understand|study|tutorial|guide)\b.*(investing|finance|trading|basics)',
                    r'\b(financial literacy|investment basics|stock market|bond market)\b'
                ],
                'portfolio_analysis': [
                    r'\b(analyze|review|assess|evaluate)\b.*(portfolio|allocation|diversification|risk)',
                    r'\b(optimize|improve|balance|rebalance)\b.*(portfolio|investments|assets)',
                    r'\b(performance|returns|volatility|correlation)\b.*(analysis|metrics|data)',
                    r'\b(should|recommend|suggest|advise)\b.*(invest|buy|sell|trade|allocate)'
                ],
                'market_research': [
                    r'\b(what are|how are|current|latest)\b.*(market|trends|stocks|economy|inflation)',
                    r'\b(analyze|research|look into)\b.*(market|sector|industry|company)',
                    r'\b(predict|forecast|outlook)\b.*(market|economy|interest rates)',
                    r'\b(technical|fundamental)\b.*(analysis|chart|indicators|signals)'
                ],
                'financial_planning': [
                    r'\b(plan|create|design)\b.*(budget|financial plan|savings strategy)',
                    r'\b(retire|retirement|401k|ira|pension|savings|goal|timeline)\b',
                    r'\b(save|invest|contribute)\b.*(for retirement|college|future|goals)',
                    r'\b(tax|insurance|estate|debt)\b.*(planning|strategy|management)'
                ],
                'complex_multi_domain': [
                    r'\b(compare|versus|vs)\b.*(portfolio|investment|strategy|approach)',
                    r'\b(and|also|plus|in addition|furthermore|additionally)\b.*(portfolio|market|planning|education)',
                    r'\b(integrate|combine|coordinate)\b.*(multiple|various|different)'
                ]
            }
        }
    
    def _initialize_system_capabilities(self) -> Dict[str, Any]:
        """Initialize system capability descriptions"""
        return {
            'system_descriptions': {
                FinanceSystem.EDUCATION_RAG: {
                    'name': 'Education RAG System',
                    'description': 'Knowledge-based financial education with vector database search',
                    'best_for': ['Learning financial concepts', 'Understanding definitions', 'Educational explanations'],
                    'capabilities': ['RAG retrieval', 'Knowledge base access', 'Educational content'],
                    'limitations': ['Limited to existing knowledge', 'Requires RAG service running']
                },
                FinanceSystem.PORTFOLIO_MCP: {
                    'name': 'Portfolio Analysis MCP',
                    'description': 'Model Context Protocol server for portfolio management and analysis',
                    'best_for': ['Portfolio analysis', 'Asset allocation', 'Risk assessment', 'Performance tracking'],
                    'capabilities': ['Portfolio tools', 'Real-time data', 'Market integration', 'Risk analysis'],
                    'limitations': ['Requires MCP server', 'Limited to portfolio-specific tasks']
                },
                FinanceSystem.MARKET_DATA: {
                    'name': 'Market Data Service',
                    'description': 'Real-time market data and analysis service',
                    'best_for': ['Market research', 'Trend analysis', 'Economic indicators', 'Investment research'],
                    'capabilities': ['Real-time data', 'Technical analysis', 'Market insights', 'Economic data'],
                    'limitations': ['Data-dependent', 'May require API keys', 'Limited to market data']
                },
                FinanceSystem.FINANCIAL_PLANNING: {
                    'name': 'Financial Planning Tools',
                    'description': 'Comprehensive financial planning and goal-setting tools',
                    'best_for': ['Retirement planning', 'Budget creation', 'Goal tracking', 'Tax planning'],
                    'capabilities': ['Planning tools', 'Goal management', 'Timeline tracking', 'Scenario analysis'],
                    'limitations': ['Static calculations', 'Requires user input', 'Limited to planning tasks']
                },
                FinanceSystem.CREWAI_ORCHESTRATOR: {
                    'name': 'CrewAI Multi-Agent System',
                    'description': 'Intelligent multi-agent orchestration with LLM integration',
                    'best_for': ['Complex queries', 'Multi-domain questions', 'Comprehensive analysis', 'Agent coordination'],
                    'capabilities': ['Multi-agent coordination', 'LLM integration', 'Response synthesis', 'Intelligent routing'],
                    'limitations': ['Requires LLM access', 'Complex setup', 'Potential API costs']
                },
                FinanceSystem.ENHANCED_NLP: {
                    'name': 'Enhanced NLP Orchestrator',
                    'description': 'Advanced natural language understanding and generation system',
                    'best_for': ['Natural language queries', 'Context understanding', 'Intent analysis', 'Entity extraction', 'Sentiment analysis'],
                    'capabilities': ['Advanced NLP', 'Intent recognition', 'Entity extraction', 'Sentiment analysis', 'Adaptive responses'],
                    'limitations': ['Requires NLP models', 'Higher computational cost', 'Complex implementation']
                },
                FinanceSystem.STREAMLIT_INTERFACE: {
                    'name': 'Streamlit Web Interface',
                    'description': 'User interface for accessing all finance AI assistant systems',
                    'best_for': ['User interaction', 'System control', 'Configuration management', 'Result visualization'],
                    'capabilities': ['Web interface', 'System switching', 'Configuration', 'Visualization'],
                    'limitations': ['UI-dependent', 'Requires backend services', 'Limited to interface functionality']
                }
            }
        }
    
    def analyze_query_complexity(self, query: str) -> Dict[str, Any]:
        """Analyze query complexity and characteristics"""
        query_lower = query.lower()
        
        # Complexity indicators
        complexity_indicators = {
            'word_count': len(query.split()),
            'question_count': sum(1 for q in ['what', 'how', 'why', 'when', 'where', 'which', 'who', 'can', 'could', 'should', 'would', 'is', 'are', 'do', 'does']) if q in query_lower),
            'financial_terms': len([term for term in ['portfolio', 'invest', 'market', 'retirement', 'budget', 'risk', 'return'] if term in query_lower]),
            'numbers': len(re.findall(r'\b\d+(?:\.\d+)?%?(?:dollars?|usd?|thousand|million|billion)', query_lower)),
            'conditional_words': len([word for word in ['if', 'when', 'unless', 'provided that', 'assuming'] if word in query_lower])
        }
        
        # Calculate complexity score
        complexity_score = 0
        if complexity_indicators['word_count'] > 15:
            complexity_score += 2
        elif complexity_indicators['word_count'] > 8:
            complexity_score += 1
        
        if complexity_indicators['question_count'] > 1:
            complexity_score += 1
        
        if complexity_indicators['financial_terms'] > 2:
            complexity_score += 1
        
        if complexity_indicators['numbers'] > 0:
            complexity_score += 1
        
        if complexity_indicators['conditional_words'] > 0:
            complexity_score += 1
        
        # Determine complexity level
        if complexity_score >= 4:
            complexity_level = 'high'
        elif complexity_score >= 2:
            complexity_level = 'medium'
        else:
            complexity_level = 'low'
        
        return {
            'complexity_score': complexity_score,
            'complexity_level': complexity_level,
            'indicators': complexity_indicators
        }
    
    def extract_entities(self, query: str) -> List[str]:
        """Extract financial entities from query"""
        query_lower = query.lower()
        entities = []
        
        # Enhanced entity patterns with context
        entity_patterns = {
            'amounts': r'\$\d+|\d+\s*(dollars?|usd?|thousand|million|billion)',
            'percentages': r'\d+%',
            'timeframes': r'\b(day|week|month|year|decade|short|long|medium)\b',
            'investment_types': r'\b(stock|bond|etf|mutual fund|crypto|commodity|real estate|reit)\b',
            'risk_concepts': r'\b(risk|volatility|diversification|allocation|correlation)\b',
            'planning_concepts': r'\b(retirement|401k|ira|pension|savings|budget|goal|timeline)\b',
            'market_concepts': r'\b(market|economy|inflation|interest rates|gdp|recession|bull|bear)\b'
        }
        
        for entity_type, pattern in entity_patterns.items():
            matches = re.findall(pattern, query_lower, re.IGNORECASE)
            if matches:
                entities.extend([f"{entity_type}: {match}" for match in matches])
        
        return entities
    
    def advanced_nlp_classification(self, query: str) -> Dict[str, Any]:
        """Advanced NLP classification using multiple techniques"""
        query_lower = query.lower()
        
        # 1. Pattern-based classification with enhanced patterns
        pattern_scores = {}
        
        education_patterns = [
            r'\b(what is|define|explain|meaning of|tell me about)\b.*(concept|principle|term|definition)',
            r'\b(how does|how do|how to)\b.*(work|function|operate|calculate)',
            r'\b(learn|understand|study|tutorial|guide)\b.*(investing|finance|trading|basics)',
            r'\b(financial literacy|investment basics|stock market|bond market)\b'
        ]
        
        portfolio_patterns = [
            r'\b(analyze|review|assess|evaluate)\b.*(portfolio|allocation|diversification|risk)',
            r'\b(optimize|improve|balance|rebalance)\b.*(portfolio|investments|assets)',
            r'\b(performance|returns|volatility|correlation)\b.*(analysis|metrics|data)',
            r'\b(should|recommend|suggest|advise)\b.*(invest|buy|sell|trade|allocate)'
        ]
        
        market_patterns = [
            r'\b(what are|how are|current|latest)\b.*(market|trends|stocks|economy|inflation)',
            r'\b(analyze|research|look into)\b.*(market|sector|industry|company)',
            r'\b(predict|forecast|outlook)\b.*(market|economy|interest rates)',
            r'\b(technical|fundamental)\b.*(analysis|chart|indicators|signals)'
        ]
        
        planning_patterns = [
            r'\b(plan|create|design)\b.*(budget|financial plan|savings strategy)',
            r'\b(retire|retirement|401k|ira|pension|savings|goal|timeline)\b',
            r'\b(save|invest|contribute)\b.*(for retirement|college|future|goals)',
            r'\b(tax|insurance|estate|debt)\b.*(planning|strategy|management)'
        ]
        
        # Calculate pattern-based scores
        for intent_type, patterns in {
            'education_basic': education_patterns,
            'portfolio_analysis': portfolio_patterns,
            'market_research': market_patterns,
            'financial_planning': planning_patterns
        }.items():
            for pattern in patterns:
                matches = re.findall(pattern, query_lower, re.IGNORECASE)
                if matches:
                    weight = 1.0
                    if len(matches[0]) > 5:
                        weight = 1.2
                    pattern_scores[intent_type] += weight * len(matches)
        
        # 2. Semantic similarity using word embeddings (simulated)
        semantic_domains = {
            'education_basic': {
                'words': ['learn', 'explain', 'concept', 'definition', 'tutorial', 'guide', 'understand', 'education', 'financial literacy'],
                'related_terms': ['teaching', 'learning', 'knowledge', 'basics', 'fundamentals']
            },
            'portfolio_analysis': {
                'words': ['portfolio', 'invest', 'stock', 'bond', 'etf', 'diversify', 'risk', 'return', 'allocation', 'asset', 'performance'],
                'related_terms': ['investment', 'allocation', 'management', 'analysis', 'optimization', 'trading']
            },
            'market_research': {
                'words': ['market', 'trend', 'economy', 'inflation', 'interest rates', 'analysis', 'forecast', 'research'],
                'related_terms': ['stock market', 'economic', 'financial', 'trading', 'technical', 'fundamental']
            },
            'financial_planning': {
                'words': ['plan', 'retirement', 'save', 'budget', 'goal', 'future', 'tax', 'insurance', 'estate'],
                'related_terms': ['planning', 'savings', 'investment', 'strategy', 'financial', 'retirement']
            }
        }
        
        query_words = query_lower.split()
        scores = {}
        
        for domain, domain_info in semantic_domains.items():
            score = 0.0
            word_matches = 0
            related_term_matches = 0
            
            for word in query_words:
                if word in domain_info['words']:
                    word_matches += 1
                if word in domain_info['related_terms']:
                    related_term_matches += 1
            
            # Calculate semantic similarity score
            if len(query_words) > 0:
                word_matches = word_matches / len(query_words)
                related_term_matches = related_term_matches / len(query_words)
                score = (word_matches * 0.6 + related_term_matches * 0.4)
            else:
                score = 0.0
            
            scores[domain] = score
        
        return scores
    
    def contextual_analysis(self, query: str) -> Dict[str, float]:
        """Contextual analysis based on query structure and patterns"""
        scores = {
            'education_basic': 0.0,
            'portfolio_analysis': 0.0,
            'market_research': 0.0,
            'financial_planning': 0.0
        }
        
        # Question patterns analysis
        question_indicators = [
            (r'\b(what|how|why|when|where|which|who|can|could|should|would|is|are|do|does)\b', 'education_basic'),
            (r'\b(analyze|evaluate|assess|compare)\b', 'portfolio_analysis'),
            (r'\b(predict|forecast|trend|outlook)\b', 'market_research'),
            (r'\b(plan|budget|save|retire|goal)\b', 'financial_planning')
        ]
        
        # Contextual keywords
        contextual_keywords = {
            'education_basic': ['definition', 'meaning', 'concept', 'explain'],
            'portfolio_analysis': ['portfolio', 'investment', 'risk', 'performance', 'allocation'],
            'market_research': ['market', 'economy', 'stock', 'trend', 'analysis'],
            'financial_planning': ['plan', 'retirement', 'save', 'budget', 'goal']
        }
        
        for pattern, intent in question_indicators:
            if re.search(pattern, query_lower, re.IGNORECASE):
                scores[intent] += 2.0
        
        # Keyword proximity analysis
        for intent, keywords in contextual_keywords.items():
            keyword_count = sum(1 for keyword in keywords if keyword in query_lower)
            if keyword_count > 0:
                scores[intent] += min(keyword_count * 0.5, 2.0)
        
        # Query length and complexity bonus
        word_count = len(query_lower.split())
        if word_count > 10:
            for intent in scores:
                scores[intent] += 0.5
        
        return scores
    
    def entity_driven_classification(self, query: str) -> Dict[str, float]:
        """Entity-driven classification based on extracted entities"""
        scores = {
            'education_basic': 0.0,
            'portfolio_analysis': 0.0,
            'market_research': 0.0,
            'financial_planning': 0.0
        }
        
        # Enhanced entity patterns
        entity_patterns = {
            'amounts': r'\$\d+|\d+\s*(dollars?|usd?|thousand|million|billion)',
            'percentages': r'\d+%',
            'timeframes': r'\b(day|week|month|year|decade|short|long|medium)\b',
            'investment_types': r'\b(stock|bond|etf|mutual fund|crypto|commodity|real estate|reit)\b',
            'risk_concepts': r'\b(risk|volatility|diversification|allocation|correlation)\b',
            'planning_concepts': r'\b(retirement|401k|ira|pension|savings|budget|goal|timeline)\b',
            'market_concepts': r'\b(market|economy|inflation|interest rates|gdp|recession|bull|bear)\b'
        }
        
        # Score based on entity presence
        for entity_type, pattern in entity_patterns.items():
            if re.search(pattern, query_lower, re.IGNORECASE):
                if entity_type == 'amounts' and any(intent in ['portfolio_analysis', 'financial_planning']):
                    scores['portfolio_analysis'] += 3.0
                    scores['financial_planning'] += 2.0
                elif entity_type == 'percentages' and any(intent in ['portfolio_analysis', 'financial_planning']):
                    scores['portfolio_analysis'] += 2.0
                    scores['financial_planning'] += 1.5
                elif entity_type == 'timeframes' and any(intent in ['financial_planning', 'portfolio_analysis']):
                    scores['financial_planning'] += 2.0
                    scores['portfolio_analysis'] += 1.5
                elif entity_type == 'investment_types' and any(intent in ['portfolio_analysis', 'market_research']):
                    scores['portfolio_analysis'] += 2.5
                    scores['market_research'] += 1.0
                elif entity_type == 'risk_concepts' and any(intent in ['portfolio_analysis', 'financial_planning']):
                    scores['portfolio_analysis'] += 2.0
                    scores['financial_planning'] += 1.5
                elif entity_type == 'planning_concepts' and any(intent in ['financial_planning']):
                    scores['financial_planning'] += 3.0
                elif entity_type == 'market_concepts' and any(intent in ['market_research']):
                    scores['market_research'] += 2.0
        
        return scores
    
    def classify_query_intent(self, query: str) -> Dict[str, Any]:
        """Advanced NLP-based query classification with semantic understanding"""
        
        query_lower = query.lower()
        
        # Get complexity analysis
        complexity_analysis = self.analyze_query_complexity(query)
        
        # Extract entities
        entities = self.extract_entities(query)
        
        # Use multiple classification methods
        pattern_based_scores = self._pattern_based_classification(query_lower)
        semantic_scores = self._semantic_similarity_classification(query_lower)
        contextual_scores = self.contextual_analysis(query_lower)
        entity_scores = self._entity_driven_classification(query_lower)
        
        # Combine all scoring methods
        intent_scores = {}
        
        for intent_type in ['education_basic', 'portfolio_analysis', 'market_research', 'financial_planning']:
            combined_score = (
                pattern_based_scores.get(intent_type, 0) * 0.4 +
                semantic_scores.get(intent_type, 0) * 0.3 +
                contextual_scores.get(intent_type, 0) * 0.2 +
                entity_scores.get(intent_type, 0) * 0.1
            )
            intent_scores[intent_type] = combined_score
        
        # Determine primary intent and confidence
        if intent_scores:
            best_match = max(intent_scores.items(), key=lambda x: x[1])
            primary_intent = best_match[0]
            max_score = max(intent_scores.values())
            confidence = best_match[1] / max_score if max_score > 0 else 1.0
        
        # Multi-intent detection for complex queries
        secondary_intents = [
            intent for intent, score in intent_scores.items() 
            if score >= max_score * 0.7 and intent != primary_intent
            ]
        else:
            secondary_intents = []
        
        # Determine if query requires multi-agent coordination
        requires_multi_agent = self._requires_multi_agent_coordination(query_lower, intent_scores, entities)
        
        return {
            'primary_intent': primary_intent,
            'secondary_intents': secondary_intents,
            'intent_scores': intent_scores,
            'confidence': confidence,
            'complexity_analysis': complexity_analysis,
            'entities': entities,
            'requires_multi_agent': requires_multi_agent,
            'classification_method': 'enhanced_nlp'
        }
    
    def recommend_system(self, query: str, intent_analysis: Dict[str, Any]) -> Tuple[FinanceSystem, str]:
        """Recommend the most appropriate finance AI assistant system"""
        primary_intent = intent_analysis['primary_intent']
        complexity_level = intent_analysis['complexity_analysis']['complexity_level']
        entities = intent_analysis['entities']
        
        # Enhanced routing logic with NLP insights
        routing_rules = {
            # Simple educational queries
            'education_basic': (FinanceSystem.EDUCATION_RAG, "Use Education RAG for clear, knowledge-based explanations"),
            
            # Portfolio analysis queries
            'portfolio_analysis': (FinanceSystem.PORTFOLIO_MCP, "Use Portfolio MCP for detailed portfolio analysis and management"),
            
            # Market research queries
            'market_research': (FinanceSystem.MARKET_DATA, "Use Market Data Service for current market insights and trends"),
            
            # Financial planning queries
            'financial_planning': (FinanceSystem.FINANCIAL_PLANNING, "Use Financial Planning Tools for comprehensive planning and goal setting"),
            
            # Complex multi-domain queries
            'complex_multi_domain': (FinanceSystem.CREWAI_ORCHESTRATOR, "Use CrewAI for intelligent multi-agent coordination and synthesis"),
            
            # Natural language understanding queries
            'nlp_understanding': (FinanceSystem.ENHANCED_NLP, "Use Enhanced NLP for advanced natural language processing and context-aware responses")
        }
        
        # Special routing for entity-based queries
        if any('amounts:' in entity for entity in entities):
            return (FinanceSystem.FINANCIAL_PLANNING, "Use Financial Planning Tools for amount-based calculations and projections")
        
        if any('investment_types:' in entity for entity in entities):
            return (FinanceSystem.PORTFOLIO_MCP, "Use Portfolio MCP for investment type analysis and recommendations")
        
        if any('timeframes:' in entity for entity in entities):
            return (FinanceSystem.FINANCIAL_PLANNING, "Use Financial Planning Tools for timeline-based planning")
        
        # Default routing based on intent and complexity
        if primary_intent in routing_rules:
            return routing_rules[primary_intent]
        
        # High complexity queries get advanced systems
        if complexity_level == 'high':
            if primary_intent in ['portfolio_analysis', 'market_research', 'financial_planning']:
                return (FinanceSystem.CREWAI_ORCHESTRATOR, "Use CrewAI for coordinated multi-agent analysis")
            else:
                return (FinanceSystem.ENHANCED_NLP, "Use Enhanced NLP for intelligent processing")
        
        # Medium complexity queries get capable systems
        if complexity_level == 'medium':
            if primary_intent in ['portfolio_analysis', 'market_research', 'financial_planning']:
                return (FinanceSystem.CREWAI_ORCHESTRATOR, "Use CrewAI for coordinated multi-agent analysis")
            else:
                return (FinanceSystem.ENHANCED_NLP, "Use Enhanced NLP for intelligent processing")
        
        # Default to enhanced NLP for natural language understanding
        return (FinanceSystem.ENHANCED_NLP, "Use Enhanced NLP for natural language understanding and context-aware responses")
    
    def get_routing_recommendation(self, query: str) -> Dict[str, Any]:
        """Get comprehensive routing recommendation"""
        intent_analysis = self.classify_query_intent(query)
        
        return {
            'query': query,
            'intent_analysis': intent_analysis,
            'recommended_system': routing_rules.get(intent_analysis['primary_intent'], (FinanceSystem.EDUCATION_RAG, "Default system")),
            'reasoning': f"Advanced NLP analysis indicates {intent_analysis['primary_intent']} intent with {intent_analysis['confidence']:.2f} confidence",
            'system_description': self.system_capabilities['system_descriptions'][routing_rules.get(intent_analysis['primary_intent'], (FinanceSystem.EDUCATION_RAG, "Default system"))],
            'alternative_systems': self._get_alternative_systems(routing_rules.get(intent_analysis['primary_intent'], (FinanceSystem.EDUCATION_RAG, "Default system")), intent_analysis)
        }

# Test the enhanced intelligent router
if __name__ == "__main__":
    router = EnhancedIntelligentRouter()
    
    test_queries = [
        "What is dollar cost averaging?",
        "Analyze my portfolio performance and suggest improvements",
        "What are current market trends affecting tech stocks?",
        "Help me create a retirement plan with $1M goal",
        "Compare ETF vs individual stocks for long-term growth",
        "How should I allocate between stocks and bonds given current market conditions?",
        "Explain the concept of modern portfolio theory and its application"
    ]
    
    print("🧠 Enhanced Intelligent Router Test Results")
    print("=" * 60)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n🔍 Query {i}: {query}")
        print("-" * 50)
        
        recommendation = router.get_routing_recommendation(query)
        
        print(f"🎯 Recommended System: {recommendation['recommended_system'].value}")
        print(f"📝 Reasoning: {recommendation['reasoning']}")
        print(f"📊 Complexity: {recommendation['intent_analysis']['complexity_analysis']['complexity_level']}")
        print(f"🏷️ Detected Intent: {recommendation['intent_analysis']['primary_intent']}")
        print(f"🔍 Extracted Entities: {', '.join(recommendation['intent_analysis']['entities']) if recommendation['intent_analysis']['entities'] else 'None'}")
        
        if recommendation.get('alternative_systems'):
            print(f"🔄 Alternatives:")
            for alt in recommendation['alternative_systems']:
                print(f"   • {alt['name']}: {alt['reasoning']}")
        
        print("=" * 60)
