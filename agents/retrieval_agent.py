import chromadb
from config.settings import CHROMA_COLLECTION_NAME, VECTOR_DB_DIR
from utils.embeddings import embedding_generator
import logging

logger = logging.getLogger(__name__)

# Category mapping - maps user tasks to tool categories
TASK_TO_CATEGORY = {
    "video_creation": "Video Generation",
    "writing": "Text Generation",
    "coding": "Code Generation",
    "image_generation": "Image Generation",
    "design": "Design",
    "research": "Research",
    "audio_generation": "Audio Generation",
    "presentation": "Productivity",
    "automation": "Automation",
    "marketing": "Marketing",
    "education": "Education"
}

class RetrievalAgent:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=str(VECTOR_DB_DIR))
        self.collection_name = CHROMA_COLLECTION_NAME
        
    def search_tools(self, user_needs, top_k=5):
        """
        Search for tools matching user needs
        """
        try:
            # Get expected category from user needs
            main_task = user_needs.get("main_task", "")
            expected_category = TASK_TO_CATEGORY.get(main_task, "")
            
            # Convert user needs to query text
            query_text = self._needs_to_query(user_needs)
            
            # Generate embedding for query
            query_embedding = embedding_generator.generate_single_embedding(query_text)
            
            # Get collection
            collection = self.client.get_collection(self.collection_name)
            
            # Search with more results (so we can filter)
            results = collection.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=top_k * 3
            )
            
            # Format results
            tools = []
            if results and results.get('ids'):
                for i in range(len(results['ids'][0])):
                    tool = {
                        'id': results['ids'][0][i],
                        'name': results['metadatas'][0][i].get('name', 'Unknown'),
                        'category': results['metadatas'][0][i].get('category', 'Unknown'),
                        'description': results['metadatas'][0][i].get('description', ''),
                        'pricing': results['metadatas'][0][i].get('pricing', 'Unknown'),
                        'url': results['metadatas'][0][i].get('url', ''),
                        'relevance_score': float(results['distances'][0][i]) if results.get('distances') else 0.0
                    }
                    tools.append(tool)
            
            # Filter by category if expected category is specified
            if expected_category:
                filtered_tools = [t for t in tools if t['category'] == expected_category]
                if filtered_tools:
                    tools = filtered_tools[:top_k]
                else:
                    # If no tools in expected category, use all tools
                    tools = tools[:top_k]
            else:
                tools = tools[:top_k]
            
            # If no tools found, return fallback
            if not tools:
                tools = self._fallback_search(user_needs)
            
            logger.info(f"✅ Retrieved {len(tools)} tools")
            return tools
            
        except Exception as e:
            logger.error(f"❌ Retrieval Agent error: {e}")
            return self._fallback_search(user_needs)
    
    def _needs_to_query(self, user_needs):
        """Convert user needs to search query"""
        main_task = user_needs.get("main_task", "")
        sub_task = user_needs.get("sub_task", "")
        requirements = " ".join(user_needs.get("requirements", []))
        
        return f"{main_task} {sub_task} {requirements}".strip()
    
    def _fallback_search(self, user_needs):
        """Fallback search if ChromaDB fails"""
        main_task = user_needs.get("main_task", "")
        
        # Map task to appropriate tools
        task_tools = {
            "video_creation": [
                {
                    'id': 'tool_1',
                    'name': 'Synthesia',
                    'category': 'Video Generation',
                    'description': 'AI video creation platform with realistic avatars. Create professional videos without cameras or actors.',
                    'pricing': 'Starting at $30/month',
                    'url': 'https://synthesia.io',
                    'relevance_score': 0.9
                },
                {
                    'id': 'tool_2',
                    'name': 'HeyGen',
                    'category': 'Video Generation',
                    'description': 'AI video generator with talking avatars and real-time editing.',
                    'pricing': 'Free tier available, Pro at $29/month',
                    'url': 'https://heygen.com',
                    'relevance_score': 0.85
                },
                {
                    'id': 'tool_3',
                    'name': 'Pictory',
                    'category': 'Video Generation',
                    'description': 'AI video editor that turns long content into short, branded videos automatically.',
                    'pricing': 'Starting at $19/month',
                    'url': 'https://pictory.ai',
                    'relevance_score': 0.8
                }
            ],
            "coding": [
                {
                    'id': 'tool_1',
                    'name': 'GitHub Copilot',
                    'category': 'Code Generation',
                    'description': 'AI coding assistant integrated into your IDE.',
                    'pricing': 'Starting at $10/month',
                    'url': 'https://github.com/features/copilot',
                    'relevance_score': 0.9
                },
                {
                    'id': 'tool_2',
                    'name': 'Cursor',
                    'category': 'Code Generation',
                    'description': 'AI-first code editor with deep understanding of your codebase.',
                    'pricing': 'Free tier, Pro at $20/month',
                    'url': 'https://cursor.sh',
                    'relevance_score': 0.85
                }
            ],
            "writing": [
                {
                    'id': 'tool_1',
                    'name': 'ChatGPT',
                    'category': 'Text Generation',
                    'description': 'Advanced language model for conversation, writing, research, and coding.',
                    'pricing': 'Free tier, Plus at $20/month',
                    'url': 'https://chat.openai.com',
                    'relevance_score': 0.9
                },
                {
                    'id': 'tool_2',
                    'name': 'Claude',
                    'category': 'Text Generation',
                    'description': 'AI assistant with large context window and strong reasoning capabilities.',
                    'pricing': 'Free tier, Pro at $20/month',
                    'url': 'https://claude.ai',
                    'relevance_score': 0.85
                }
            ],
            "image_generation": [
                {
                    'id': 'tool_1',
                    'name': 'Midjourney',
                    'category': 'Image Generation',
                    'description': 'AI image generation with stunning artistic capabilities.',
                    'pricing': 'Starting at $10/month',
                    'url': 'https://midjourney.com',
                    'relevance_score': 0.9
                },
                {
                    'id': 'tool_2',
                    'name': 'DALL-E 3',
                    'category': 'Image Generation',
                    'description': "OpenAI's image generation model integrated into ChatGPT.",
                    'pricing': 'Pay-per-use or ChatGPT Plus at $20/month',
                    'url': 'https://openai.com/dall-e',
                    'relevance_score': 0.85
                }
            ],
            "research": [
                {
                    'id': 'tool_1',
                    'name': 'NotebookLM',
                    'category': 'Research',
                    'description': 'AI research assistant for note-taking, summarization, and knowledge management.',
                    'pricing': 'Free',
                    'url': 'https://notebooklm.google.com',
                    'relevance_score': 0.9
                }
            ],
            "design": [
                {
                    'id': 'tool_1',
                    'name': 'Canva AI',
                    'category': 'Design',
                    'description': 'AI-powered design tool with templates and magic editing features.',
                    'pricing': 'Free tier, Pro at $12/month',
                    'url': 'https://canva.com',
                    'relevance_score': 0.9
                }
            ]
        }
        
        # Get tools for the task, or fallback to general tools
        tools = task_tools.get(main_task, [])
        if not tools:
            # Return general tools
            tools = [
                {
                    'id': 'tool_1',
                    'name': 'ChatGPT',
                    'category': 'Text Generation',
                    'description': 'Advanced language model for conversation, writing, and research.',
                    'pricing': 'Free tier, Plus at $20/month',
                    'url': 'https://chat.openai.com',
                    'relevance_score': 0.8
                },
                {
                    'id': 'tool_2',
                    'name': 'Synthesia',
                    'category': 'Video Generation',
                    'description': 'AI video creation with realistic avatars.',
                    'pricing': 'Starting at $30/month',
                    'url': 'https://synthesia.io',
                    'relevance_score': 0.8
                }
            ]
        
        return tools