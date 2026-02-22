"""
Finance Education Agent - MCP Server
Model Context Protocol implementation for financial education RAG system
"""

import asyncio
import json
import logging
from typing import Any, Dict, List, Optional, Sequence
from dataclasses import dataclass
import sys
import os
import traceback

# Add parent directory to path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource, Tool, TextContent, ImageContent, EmbeddedResource,
    CallToolRequest, CallToolResult, ReadResourceRequest, ReadResourceResult,
    ListResourcesRequest, ListResourcesResult, ListToolsRequest, ListToolsResult
)

from education_agent import EducationAgent, Document, QueryRequest, QueryResponse

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class MCPEducationConfig:
    """Configuration for MCP Education Agent"""
    persist_directory: str = "./chroma_db"  # Relative to parent directory
    max_results: int = 5
    default_threshold: float = 0.0

class MCPEducationAgent:
    """MCP Server for Finance Education Agent"""
    
    def __init__(self, config: MCPEducationConfig):
        self.config = config
        self.agent = EducationAgent(persist_directory=config.persist_directory)
        self.server = Server("finance-education-agent")
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup MCP server handlers"""
        
        @self.server.list_tools()
        async def list_tools() -> List[Tool]:
            """List available tools"""
            return [
                Tool(
                    name="query_financial_education",
                    description="Query financial education knowledge base using RAG",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Financial question to search for"
                            },
                            "top_k": {
                                "type": "integer",
                                "description": "Number of results to return",
                                "default": self.config.max_results,
                                "minimum": 1,
                                "maximum": 10
                            },
                            "similarity_threshold": {
                                "type": "number",
                                "description": "Minimum similarity threshold",
                                "default": self.config.default_threshold,
                                "minimum": 0.0,
                                "maximum": 1.0
                            }
                        },
                        "required": ["query"]
                    }
                ),
                Tool(
                    name="add_financial_document",
                    description="Add a new document to the financial education knowledge base",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "content": {
                                "type": "string",
                                "description": "Document content"
                            },
                            "source": {
                                "type": "string",
                                "description": "Source name (e.g., Investopedia, Bogleheads)"
                            },
                            "url": {
                                "type": "string",
                                "description": "Source URL"
                            },
                            "title": {
                                "type": "string",
                                "description": "Document title"
                            },
                            "topic": {
                                "type": "string",
                                "description": "Document topic (e.g., investing, retirement, taxes)"
                            },
                            "difficulty": {
                                "type": "string",
                                "description": "Difficulty level (beginner, intermediate, advanced)",
                                "enum": ["beginner", "intermediate", "advanced"]
                            }
                        },
                        "required": ["content", "source", "url"]
                    }
                ),
                Tool(
                    name="get_education_stats",
                    description="Get statistics about the education knowledge base",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                ),
                Tool(
                    name="search_by_topic",
                    description="Search documents by specific topic",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "topic": {
                                "type": "string",
                                "description": "Topic to search for (e.g., investing, retirement, taxes)"
                            },
                            "limit": {
                                "type": "integer",
                                "description": "Maximum number of results",
                                "default": 10,
                                "minimum": 1,
                                "maximum": 50
                            }
                        },
                        "required": ["topic"]
                    }
                ),
                Tool(
                    name="get_financial_topics",
                    description="Get list of available financial topics in the knowledge base",
                    inputSchema={
                        "type": "object",
                        "properties": {}
                    }
                )
            ]
        
        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
            """Handle tool calls"""
            try:
                if name == "query_financial_education":
                    return await self._handle_query(arguments)
                elif name == "add_financial_document":
                    return await self._handle_add_document(arguments)
                elif name == "get_education_stats":
                    return await self._handle_get_stats(arguments)
                elif name == "search_by_topic":
                    return await self._handle_search_by_topic(arguments)
                elif name == "get_financial_topics":
                    return await self._handle_get_topics(arguments)
                else:
                    return CallToolResult(
                        content=[TextContent(type="text", text=f"Unknown tool: {name}")]
                    )
            except Exception as e:
                logger.error(f"Error calling tool {name}: {e}")
                return CallToolResult(
                    content=[TextContent(type="text", text=f"Error: {str(e)}\n\n{traceback.format_exc()}")]
                )
        
        @self.server.list_resources()
        async def list_resources() -> List[Resource]:
            """List available resources"""
            return [
                Resource(
                    uri="finance://education/stats",
                    name="Education Knowledge Base Statistics",
                    description="Current statistics about the financial education knowledge base",
                    mimeType="application/json"
                ),
                Resource(
                    uri="finance://education/topics",
                    name="Available Financial Topics",
                    description="List of all financial topics available in the knowledge base",
                    mimeType="application/json"
                )
            ]
        
        @self.server.read_resource()
        async def read_resource(uri: str) -> ReadResourceResult:
            """Get resource content"""
            try:
                if uri == "finance://education/stats":
                    stats = await self._get_stats_internal()
                    return ReadResourceResult(
                        contents=[TextContent(
                            type="text",
                            text=json.dumps(stats, indent=2)
                        )]
                    )
                elif uri == "finance://education/topics":
                    topics = await self._get_topics_internal()
                    return ReadResourceResult(
                        contents=[TextContent(
                            type="text",
                            text=json.dumps(topics, indent=2)
                        )]
                    )
                else:
                    return ReadResourceResult(
                        contents=[TextContent(
                            type="text",
                            text=f"Unknown resource: {uri}"
                        )]
                    )
            except Exception as e:
                logger.error(f"Error getting resource {uri}: {e}")
                return ReadResourceResult(
                    contents=[TextContent(
                        type="text",
                        text=f"Error: {str(e)}"
                    )]
                )
    
    async def _handle_query(self, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle financial education query"""
        query = arguments.get("query", "")
        top_k = arguments.get("top_k", self.config.max_results)
        similarity_threshold = arguments.get("similarity_threshold", self.config.default_threshold)
        
        if not query:
            return CallToolResult(
                content=[TextContent(type="text", text="Error: Query is required")]
            )
        
        try:
            response = await self.agent.query(query, top_k, similarity_threshold)
            
            # Format response for MCP
            result_text = f"Query: {query}\n\n"
            result_text += f"Answer: {response.answer}\n\n"
            result_text += f"Confidence: {response.confidence:.3f}\n\n"
            result_text += "Sources:\n"
            
            for i, source in enumerate(response.sources, 1):
                result_text += f"\n{i}. {source['source']}\n"
                result_text += f"   URL: {source['url']}\n"
                result_text += f"   Similarity: {source['similarity']:.3f}\n"
                result_text += f"   Topic: {source.get('topic', 'N/A')}\n"
                result_text += f"   Difficulty: {source.get('difficulty', 'N/A')}\n"
                result_text += f"   Content: {source['content'][:200]}...\n"
            
            return CallToolResult(
                content=[TextContent(type="text", text=result_text)]
            )
        except Exception as e:
            logger.error(f"Error in query: {e}")
            return CallToolResult(
                content=[TextContent(type="text", text=f"Query error: {str(e)}")]
            )
    
    async def _handle_add_document(self, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle adding document to knowledge base"""
        content = arguments.get("content", "")
        source = arguments.get("source", "")
        url = arguments.get("url", "")
        title = arguments.get("title", "")
        topic = arguments.get("topic", "")
        difficulty = arguments.get("difficulty", "beginner")
        
        if not content or not source or not url:
            return CallToolResult(
                content=[TextContent(type="text", text="Error: content, source, and url are required")]
            )
        
        try:
            # Generate unique chunk ID
            chunk_id = f"{source.lower().replace(' ', '_')}_{hash(content) % 10000:04d}"
            
            document = Document(
                content=content,
                source=source,
                url=url,
                chunk_id=chunk_id,
                metadata={
                    "title": title,
                    "topic": topic,
                    "difficulty": difficulty,
                    "word_count": len(content.split())
                }
            )
            
            await self.agent.add_document(document)
            
            return CallToolResult(
                content=[TextContent(
                    type="text",
                    text=f"Document added successfully!\n\nSource: {source}\nTopic: {topic}\nDifficulty: {difficulty}\nWords: {len(content.split())}"
                )]
            )
        except Exception as e:
            logger.error(f"Error adding document: {e}")
            return CallToolResult(
                content=[TextContent(type="text", text=f"Error adding document: {str(e)}")]
            )
    
    async def _handle_get_stats(self, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle getting education stats"""
        try:
            stats = await self._get_stats_internal()
            return CallToolResult(
                content=[TextContent(
                    type="text",
                    text=json.dumps(stats, indent=2)
                )]
            )
        except Exception as e:
            logger.error(f"Error getting stats: {e}")
            return CallToolResult(
                content=[TextContent(type="text", text=f"Error getting stats: {str(e)}")]
            )
    
    async def _handle_search_by_topic(self, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle searching by topic"""
        topic = arguments.get("topic", "")
        limit = arguments.get("limit", 10)
        
        if not topic:
            return CallToolResult(
                content=[TextContent(type="text", text="Error: topic is required")]
            )
        
        try:
            # Search for documents with the specified topic
            results = self.agent.collection.get(
                where={"topic": topic},
                n_results=limit
            )
            
            result_text = f"Search results for topic: {topic}\n\n"
            
            if not results['documents'][0]:
                result_text += "No documents found for this topic."
            else:
                for i, (doc, metadata) in enumerate(zip(results['documents'][0], results['metadatas'][0]), 1):
                    result_text += f"{i}. {metadata.get('source', 'Unknown')}\n"
                    result_text += f"   Title: {metadata.get('title', 'N/A')}\n"
                    result_text += f"   Difficulty: {metadata.get('difficulty', 'N/A')}\n"
                    result_text += f"   URL: {metadata.get('url', 'N/A')}\n"
                    result_text += f"   Content: {doc[:150]}...\n\n"
            
            return CallToolResult(
                content=[TextContent(type="text", text=result_text)]
            )
        except Exception as e:
            logger.error(f"Error searching by topic: {e}")
            return CallToolResult(
                content=[TextContent(type="text", text=f"Error searching by topic: {str(e)}")]
            )
    
    async def _handle_get_topics(self, arguments: Dict[str, Any]) -> CallToolResult:
        """Handle getting available topics"""
        try:
            topics = await self._get_topics_internal()
            return CallToolResult(
                content=[TextContent(
                    type="text",
                    text=json.dumps(topics, indent=2)
                )]
            )
        except Exception as e:
            logger.error(f"Error getting topics: {e}")
            return CallToolResult(
                content=[TextContent(type="text", text=f"Error getting topics: {str(e)}")]
            )
    
    async def _get_stats_internal(self) -> Dict[str, Any]:
        """Get education statistics"""
        if not self.agent.initialized:
            await self.agent.initialize()
        
        total_docs = self.agent.collection.count()
        
        # Get all metadata to analyze topics and difficulties
        all_metadata = self.agent.collection.get(include=["metadatas"])['metadatas']
        
        topics = {}
        difficulties = {}
        sources = {}
        
        for metadata in all_metadata:
            topic = metadata.get('topic', 'unknown')
            difficulty = metadata.get('difficulty', 'unknown')
            source = metadata.get('source', 'unknown')
            
            topics[topic] = topics.get(topic, 0) + 1
            difficulties[difficulty] = difficulties.get(difficulty, 0) + 1
            sources[source] = sources.get(source, 0) + 1
        
        return {
            "total_documents": total_docs,
            "topics": topics,
            "difficulties": difficulties,
            "sources": sources,
            "embedding_model": "all-MiniLM-L6-v2",
            "collection_name": self.agent.collection.name
        }
    
    async def _get_topics_internal(self) -> List[str]:
        """Get list of available topics"""
        if not self.agent.initialized:
            await self.agent.initialize()
        
        all_metadata = self.agent.collection.get(include=["metadatas"])['metadatas']
        topics = set()
        
        for metadata in all_metadata:
            topic = metadata.get('topic')
            if topic and topic != 'unknown':
                topics.add(topic)
        
        return sorted(list(topics))
    
    async def run(self):
        """Run the MCP server"""
        if not self.agent.initialized:
            await self.agent.initialize()
        
        logger.info("Starting Finance Education MCP Server...")
        
        # Use the proper MCP server startup pattern
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name="finance-education-agent",
                    server_version="1.0.0",
                    capabilities=self.server.get_capabilities(
                        notification_options=NotificationOptions(),
                        experimental_capabilities=None,
                    ),
                ),
            )

async def main():
    """Main entry point"""
    try:
        config = MCPEducationConfig()
        mcp_agent = MCPEducationAgent(config)
        await mcp_agent.run()
    except KeyboardInterrupt:
        logger.info("MCP Server stopped by user")
    except Exception as e:
        logger.error(f"Error running MCP server: {e}")
        import traceback
        traceback.print_exc()
        raise

if __name__ == "__main__":
    asyncio.run(main())
