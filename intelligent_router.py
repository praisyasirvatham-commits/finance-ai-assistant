#!/usr/bin/env python3
"""
Intelligent Router for Finance AI Assistant
Routes user queries to the most appropriate finance AI assistant system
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

class IntelligentRouter:
    """Intelligent routing system for Finance AI Assistant"""
    
    def __init__(self):
        self.routing_rules = self._initialize_routing_rules()
        self.system_capabilities = self._initialize_system_capabilities()
    
    def _initialize_routing_rules(self) -> Dict[str, Any]:
        """Initialize intelligent routing rules"""
        return {
            # Query type patterns
            'query_patterns': {
                'education_basic': [
                    r'\b(what is|define|explain|meaning of|tell me about)\b.*(concept|principle|term|definition)',
                    r'\b(how does|how do|how to)\b.*(work|function|operate|calculate)',
                    r'\b(learn|understand|study|tutorial|guide)\b.*(investing|finance|trading|basics)'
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
                    r'\b(retire|retirement|401k|ira|pension)\b.*(planning|savings|goals)',
                    r'\b(save|invest|contribute)\b.*(for retirement|college|future|goals)',
                    r'\b(tax|insurance|estate|debt)\b.*(planning|strategy|management)'
                ],
                'complex_multi_domain': [
                    r'\b(compare|versus|vs)\b.*(portfolio|investment|strategy|approach)',
                    r'\b(both|and|plus|also)\b.*(portfolio|market|planning|education)',
                    r'\b(integrate|combine|coordinate)\b.*(multiple|various|different)'
                ]
            },
            
            # System capability mapping
            'system_capabilities': {
                FinanceSystem.EDUCATION_RAG: {
                    'keywords': ['learn', 'education', 'what is', 'explain', 'concept', 'tutorial', 'guide'],
                    'entities': ['financial_terms', 'concepts', 'definitions'],
                    'complexity': 'basic_to_medium',
                    'response_type': 'educational'
                },
                FinanceSystem.PORTFOLIO_MCP: {
                    'keywords': ['portfolio', 'invest', 'stock', 'bond', 'etf', 'diversify', 'risk', 'allocation', 'analyze'],
                    'entities': ['portfolio', 'assets', 'investments', 'risk_metrics', 'performance_data'],
                    'complexity': 'medium_to_high',
                    'response_type': 'analytical'
                },
                FinanceSystem.MARKET_DATA: {
                    'keywords': ['market', 'trend', 'economy', 'inflation', 'interest rates', 'analysis', 'forecast'],
                    'entities': ['market_data', 'economic_indicators', 'trends', 'predictions'],
                    'complexity': 'medium_to_high',
                    'response_type': 'analytical'
                },
                FinanceSystem.FINANCIAL_PLANNING: {
                    'keywords': ['plan', 'retirement', 'save', 'budget', 'goal', 'future', 'tax', 'insurance'],
                    'entities': ['financial_goals', 'timeline', 'savings_targets', 'budget_items'],
                    'complexity': 'medium_to_high',
                    'response_type': 'planning'
                },
                FinanceSystem.CREWAI_ORCHESTRATOR: {
                    'keywords': ['complex', 'multiple', 'coordinate', 'orchestrate', 'synthesize', 'comprehensive'],
                    'entities': ['multiple_domains', 'agent_coordination', 'response_synthesis'],
                    'complexity': 'high',
                    'response_type': 'orchestrated'
                },
                FinanceSystem.ENHANCED_NLP: {
                    'keywords': ['understand', 'intent', 'context', 'natural language', 'sentiment', 'entities'],
                    'entities': ['user_intent', 'query_context', 'emotional_state', 'complexity_analysis'],
                    'complexity': 'adaptive',
                    'response_type': 'intelligent'
                },
                FinanceSystem.STREAMLIT_INTERFACE: {
                    'keywords': ['interface', 'ui', 'dashboard', 'controls', 'settings'],
                    'entities': ['user_interface', 'system_status', 'configuration'],
                    'complexity': 'low_to_medium',
                    'response_type': 'interface'
                }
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
                    'best_for': ['Natural language queries', 'Context understanding', 'Intent analysis', 'Entity extraction'],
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
            'question_count': sum(1 for q in ['what', 'how', 'why', 'when', 'where', 'which'] if q in query_lower),
            'financial_terms': len([term for term in ['portfolio', 'invest', 'market', 'retirement', 'budget', 'risk', 'return'] if term in query_lower]),
            'numbers': len(re.findall(r'\b\d+(?:\.\d+)?%?', query_lower)),
            'conditional_words': len([word for word in ['if', 'when', 'unless', 'provided', 'assuming'] if word in query_lower])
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
        
        # Financial entity patterns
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
            matches = re.findall(pattern, query_lower)
            if matches:
                entities.extend([f"{entity_type}: {match}" for match in matches])
        
        return entities
    
    def classify_query_intent(self, query: str) -> Dict[str, Any]:
        """Advanced NLP-based query classification with semantic understanding"""
        
        query_lower = query.lower()
        
        # Advanced intent analysis with multiple classification methods
        intent_scores = {}
        
        # 1. Pattern-based classification (existing)
        pattern_based_scores = self._pattern_based_classification(query_lower)
        
        # 2. Semantic similarity using word embeddings (simulated)
        semantic_scores = self._semantic_similarity_classification(query_lower)
        
        # 3. Contextual analysis based on query structure
        contextual_scores = self._contextual_analysis(query_lower)
        
        # 4. Entities = intent_analysis['entities']
        entity_scores = self._entity_driven_classification(query_lower)
        
        # Combine all scoring methods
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
            confidence = best_match[1] / max_score if max_score > 0 else 0.0
            
            # Multi-intent detection for complex queries
            secondary_intents = [
                intent for intent, score in intent_scores.items() 
                if score >= max_score * 0.7 and intent != primary_intent
            ]
        else:
            secondary_intents = []
        
        # Extract entities with enhanced NLP
        entities = self._extract_entities_advanced(query_lower)
        
        # Analyze query complexity
        complexity_analysis = self.analyze_query_complexity(query)
        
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
            'classification_method': 'advanced_nlp'
        }
    
    def _pattern_based_classification(self, query_lower: str) -> Dict[str, float]:
        """Pattern-based classification using regex"""
        scores = {
            'education_basic': 0.0,
            'portfolio_analysis': 0.0,
            'market_research': 0.0,
            'financial_planning': 0.0
        }
        
        # Enhanced patterns with better matching
        patterns = {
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
            ]
        }
        
        # Calculate scores with weighted matching
        for intent_type, pattern_list in patterns.items():
            for pattern in pattern_list:
                matches = re.findall(pattern, query_lower, re.IGNORECASE)
                if matches:
                    # Weight by match type and specificity
                    weight = 1.0
                    if any(word in query_lower for word in ['what', 'how', 'why', 'explain']):
                        weight = 1.5
                    if len(matches[0]) > 5:
                        weight = 1.2
                    scores[intent_type] += weight * len(matches)
        
        return scores
    
    def _semantic_similarity_classification(self, query_lower: str) -> Dict[str, float]:
        """Semantic similarity classification (simulated word embeddings)"""
        
        # Financial domain vocabulary with semantic groups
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
    
    def _contextual_analysis(self, query_lower: str) -> Dict[str, float]:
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
    
    def _entity_driven_classification(self, query_lower: str) -> Dict[str, float]:
        """Entity-driven classification based on extracted entities"""
        scores = {
            'education_basic': 0.0,
            'portfolio_analysis': 0.0,
            'market_research': 0.0,
            'financial_planning': 0.0
        }
        
        # Enhanced entity patterns
        entity_patterns = {
            'amounts': r'\$\d+(?:\.\d+)?%?(?:dollars?|usd?|thousand|million|billion)',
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
    
    def _extract_entities_advanced(self, query_lower: str) -> List[str]:
        """Advanced entity extraction with context"""
        entities = []
        
        # Financial entity patterns with context
        entity_patterns = {
            'amounts': {
                'pattern': r'\$\d+(?:\.\d+)?%?(?:dollars?|usd?|thousand|million|billion)',
                'context': 'financial_amounts'
            },
            'percentages': {
                'pattern': r'\d+%',
                'context': 'financial_percentages'
            },
            'timeframes': {
                'pattern': r'\b(day|week|month|year|decade|short|long|medium)\b',
                'context': 'investment_timeframes'
            },
            'investment_types': {
                'pattern': r'\b(stock|bond|etf|mutual fund|crypto|commodity|real estate|reit)\b',
                'context': 'investment_assets'
            },
            'risk_concepts': {
                'pattern': r'\b(risk|volatility|diversification|allocation|correlation)\b',
                'context': 'investment_risk'
            },
            'planning_concepts': {
                'pattern': r'\b(retirement|401k|ira|pension|savings|budget|goal|timeline)\b',
                'context': 'financial_planning'
            },
            'market_concepts': {
                'pattern': r'\b(market|economy|inflation|interest rates|gdp|recession|bull|bear)\b',
                'context': 'market_analysis'
            },
            'companies': {
                'pattern': r'\b(Apple|Microsoft|Google|Amazon|Tesla|Netflix|Facebook|Meta)\b',
                'context': 'company_analysis'
            }
        }
        
        for entity_type, config in entity_patterns.items():
            matches = re.findall(config['pattern'], query_lower, re.IGNORECASE)
            for match in matches:
                entities.append(f"{config['context']}: {match}")
        
        return entities
    
    def _requires_multi_agent_coordination(self, query_lower: str, intent_scores: Dict[str, Any], entities: List[str]) -> bool:
        """Determine if query requires multi-agent coordination"""
        
        # Multiple high-scoring intents
        high_scoring_intents = [
            intent for intent, score in intent_scores.items() 
            if score >= 2.0
        ]
        
        # Contradictory or comparative intents
        comparative_indicators = [
            'compare', 'versus', 'vs', 'difference', 'better', 'worse', 'instead', 'alternative'
        ]
        
        has_comparative = any(indicator in query_lower for indicator in comparative_indicators)
        
        # Complex queries with multiple entities
        complex_entity_count = len([e for e in entities if any(keyword in e.lower() for keyword in ['amounts', 'percentages', 'timeframes', 'investment_types'])])
        
        # Long queries with multiple questions
        question_count = query_lower.count('?')
        
        # Decision-making queries
        decision_keywords = ['should', 'could', 'would', 'recommend', 'suggest', 'advise', 'decide', 'choose']
        has_decision_keywords = any(keyword in query_lower for keyword in decision_keywords)
        
        # Requires coordination if:
        return (
            len(high_scoring_intents) >= 2 or  # Multiple high-scoring intents
            has_comparative or  # Comparative analysis
            (complex_entity_count >= 2 and has_decision_keywords) or  # Complex decision with multiple entities
            (question_count >= 2 and has_decision_keywords)  # Multiple questions with decisions
        )
    
    def recommend_system(self, query: str, intent_analysis: Dict[str, Any]) -> Tuple[FinanceSystem, str]:
        """Recommend the most appropriate finance AI assistant system"""
        primary_intent = intent_analysis['primary_intent']
        complexity_level = intent_analysis['complexity_analysis']['complexity_level']
        entities = intent_analysis['entities']
        
        # Routing logic with intelligence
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
        
        # Default routing based on intent and complexity
        if primary_intent in routing_rules:
            return routing_rules[primary_intent]
        
        # High complexity queries get advanced systems
        if complexity_level == 'high':
            return (FinanceSystem.ENHANCED_NLP, "Use Enhanced NLP for complex query understanding and intelligent response generation")
        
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
        recommended_system, reasoning = self.recommend_system(query, intent_analysis)
        
        return {
            'query': query,
            'intent_analysis': intent_analysis,
            'recommended_system': recommended_system,
            'reasoning': reasoning,
            'system_description': self.system_capabilities['system_descriptions'].get(recommended_system.value, {}),
            'alternative_systems': self._get_alternative_systems(recommended_system, intent_analysis)
        }
    
    def _get_alternative_systems(self, recommended_system: FinanceSystem, intent_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get alternative systems that could also handle the query"""
        alternatives = []
        complexity_level = intent_analysis['complexity_analysis']['complexity_level']
        
        # All systems as alternatives with reasoning
        all_systems = list(FinanceSystem)
        
        for system in all_systems:
            if system != recommended_system:
                system_desc = self.system_capabilities['system_descriptions'][system]
                
                # Determine if this alternative is suitable
                suitable = self._is_suitable_alternative(system, intent_analysis, complexity_level)
                
                if suitable:
                    alternatives.append({
                        'system': system,
                        'name': system_desc['name'],
                        'description': system_desc['description'],
                        'best_for': system_desc['best_for'],
                        'reasoning': self._get_alternative_reasoning(system, intent_analysis)
                    })
        
        return alternatives[:3]  # Top 3 alternatives
    
    def _is_suitable_alternative(self, system: FinanceSystem, intent_analysis: Dict[str, Any], complexity_level: str) -> bool:
        """Determine if a system is a suitable alternative"""
        # High complexity queries can use any advanced system
        if complexity_level == 'high':
            return system in [FinanceSystem.CREWAI_ORCHESTRATOR, FinanceSystem.ENHANCED_NLP]
        
        # Medium complexity queries can use capable systems
        if complexity_level == 'medium':
            return system in [FinanceSystem.PORTFOLIO_MCP, FinanceSystem.MARKET_DATA, FinanceSystem.FINANCIAL_PLANNING, FinanceSystem.CREWAI_ORCHESTRATOR, FinanceSystem.ENHANCED_NLP]
        
        # Low complexity queries can use any system
        return True
    
    def _get_alternative_reasoning(self, system: FinanceSystem, intent_analysis: Dict[str, Any]) -> str:
        """Get reasoning for why this system is an alternative"""
        reasoning_map = {
            FinanceSystem.EDUCATION_RAG: "Good for basic educational queries with knowledge base support",
            FinanceSystem.PORTFOLIO_MCP: "Excellent for portfolio analysis and investment management",
            FinanceSystem.MARKET_DATA: "Ideal for market research and trend analysis",
            FinanceSystem.FINANCIAL_PLANNING: "Perfect for financial planning and goal setting",
            FinanceSystem.CREWAI_ORCHESTRATOR: "Great for complex multi-domain queries requiring coordination",
            FinanceSystem.ENHANCED_NLP: "Best for natural language understanding and context-aware responses"
        }
        
        return reasoning_map.get(system, "Suitable alternative system")

# Test the intelligent router
if __name__ == "__main__":
    router = IntelligentRouter()
    
    # Test queries
    test_queries = [
        "What is dollar cost averaging?",
        "Analyze my portfolio performance and suggest improvements",
        "What are current market trends affecting tech stocks?",
        "Help me create a retirement plan with $1M goal",
        "Compare ETF vs individual stocks for long-term growth",
        "How should I allocate between stocks and bonds given current market conditions?",
        "Explain the concept of modern portfolio theory and its application"
    ]
    
    print("🧠 Intelligent Router Test Results")
    print("=" * 60)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n🔍 Query {i}: {query}")
        print("-" * 50)
        
        recommendation = router.get_routing_recommendation(query)
        
        print(f"🎯 Recommended System: {recommendation['recommended_system'].name}")
        print(f"📝 Reasoning: {recommendation['reasoning']}")
        print(f"📊 Complexity: {recommendation['intent_analysis']['complexity_analysis']['complexity_level']}")
        print(f"🏷️ Intent: {recommendation['intent_analysis']['primary_intent']}")
        print(f"🔍 Entities: {recommendation['intent_analysis']['entities']}")
        
        if recommendation['alternative_systems']:
            print(f"🔄 Alternatives:")
            for alt in recommendation['alternative_systems']:
                print(f"   • {alt['name']}: {alt['reasoning']}")
        
        print("=" * 60)
