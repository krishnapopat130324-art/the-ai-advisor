import pandas as pd
import json
from pathlib import Path
from config.settings import DATA_DIR, TOOL_CATEGORIES
from utils.embeddings import embedding_generator
import chromadb
from chromadb.utils import embedding_functions
import logging

logger = logging.getLogger(__name__)

class DatabaseBuilder:
    def __init__(self):
        self.data_dir = DATA_DIR
        self.tools_df = None
        
    def build_sample_database(self):
        """Build a sample database of AI tools"""
        tools_data = [
            {
                "name": "Synthesia",
                "category": "Video Generation",
                "description": "AI video creation platform with realistic avatars. Create professional videos without cameras or actors.",
                "pricing": "Starting at $30/month",
                "use_cases": "Corporate training, marketing videos, product demos",
                "features": "AI avatars, text-to-video, 120+ languages, templates",
                "tags": ["video", "avatars", "marketing", "text-to-video"],
                "ease_of_use": 4.5,
                "url": "https://synthesia.io",
                "image": "synthesia.png"
            },
            {
                "name": "HeyGen",
                "category": "Video Generation",
                "description": "AI video generator with talking avatars and real-time editing.",
                "pricing": "Free tier available, Pro at $29/month",
                "use_cases": "Social media, business presentations, content creation",
                "features": "AI avatars, voice cloning, text-to-speech, templates",
                "tags": ["video", "avatars", "social-media", "voice"],
                "ease_of_use": 4.8,
                "url": "https://heygen.com",
                "image": "heygen.png"
            },
            {
                "name": "Pictory",
                "category": "Video Generation",
                "description": "AI video editor that turns long content into short, branded videos automatically.",
                "pricing": "Starting at $19/month",
                "use_cases": "Content repurposing, social media clips, marketing",
                "features": "AI editing, auto-captioning, branding, templates",
                "tags": ["video", "editing", "social-media", "repurposing"],
                "ease_of_use": 4.3,
                "url": "https://pictory.ai",
                "image": "pictory.png"
            },
            {
                "name": "RunwayML",
                "category": "Video Generation",
                "description": "Advanced AI video generation and editing suite for creative professionals.",
                "pricing": "Free tier, Pro at $15/month",
                "use_cases": "Creative content, visual effects, filmmaking",
                "features": "AI video generation, inpainting, motion tracking, green screen",
                "tags": ["video", "creative", "editing", "professional"],
                "ease_of_use": 3.8,
                "url": "https://runwayml.com",
                "image": "runwayml.png"
            },
            {
                "name": "ChatGPT",
                "category": "Text Generation",
                "description": "Advanced language model for conversation, writing, research, and coding.",
                "pricing": "Free tier, Plus at $20/month",
                "use_cases": "Writing, coding, research, brainstorming",
                "features": "GPT-4, web browsing, code interpreter, file upload",
                "tags": ["text", "chat", "writing", "research", "coding"],
                "ease_of_use": 5.0,
                "url": "https://chat.openai.com",
                "image": "chatgpt.png"
            },
            {
                "name": "Claude",
                "category": "Text Generation",
                "description": "AI assistant with large context window and strong reasoning capabilities.",
                "pricing": "Free tier, Pro at $20/month",
                "use_cases": "Writing, analysis, research, coding",
                "features": "Large context, file uploads, reasoning, analysis",
                "tags": ["text", "chat", "writing", "research", "analysis"],
                "ease_of_use": 4.9,
                "url": "https://claude.ai",
                "image": "claude.png"
            },
            {
                "name": "Midjourney",
                "category": "Image Generation",
                "description": "AI image generation with stunning artistic capabilities.",
                "pricing": "Starting at $10/month",
                "use_cases": "Art, design, marketing, creative concepts",
                "features": "Text-to-image, artistic styles, upscaling, variations",
                "tags": ["image", "art", "creative", "design"],
                "ease_of_use": 4.0,
                "url": "https://midjourney.com",
                "image": "midjourney.png"
            },
            {
                "name": "DALL-E 3",
                "category": "Image Generation",
                "description": "OpenAI's image generation model integrated into ChatGPT.",
                "pricing": "Pay-per-use or ChatGPT Plus at $20/month",
                "use_cases": "Design, concept art, marketing, education",
                "features": "Text-to-image, editing, variations, high quality",
                "tags": ["image", "art", "creative", "design", "openai"],
                "ease_of_use": 4.7,
                "url": "https://openai.com/dall-e",
                "image": "dalle.png"
            },
            {
                "name": "NotebookLM",
                "category": "Research",
                "description": "AI research assistant for note-taking, summarization, and knowledge management.",
                "pricing": "Free",
                "use_cases": "Research, note-taking, study, knowledge management",
                "features": "Document analysis, summarization, Q&A, note organization",
                "tags": ["research", "notes", "study", "organization"],
                "ease_of_use": 4.6,
                "url": "https://notebooklm.google.com",
                "image": "notebooklm.png"
            },
            {
                "name": "Gamma AI",
                "category": "Productivity",
                "description": "AI tool for creating presentations and documents quickly.",
                "pricing": "Free tier, Pro at $10/month",
                "use_cases": "Presentations, documents, pitch decks",
                "features": "AI generation, templates, branding, collaboration",
                "tags": ["presentations", "documents", "productivity", "design"],
                "ease_of_use": 4.8,
                "url": "https://gamma.app",
                "image": "gamma.png"
            },
            {
                "name": "GitHub Copilot",
                "category": "Code Generation",
                "description": "AI coding assistant integrated into your IDE.",
                "pricing": "Starting at $10/month",
                "use_cases": "Software development, coding, debugging",
                "features": "Code completion, chat, debugging, documentation",
                "tags": ["code", "programming", "development", "ide"],
                "ease_of_use": 4.5,
                "url": "https://github.com/features/copilot",
                "image": "copilot.png"
            },
            {
                "name": "Cursor",
                "category": "Code Generation",
                "description": "AI-first code editor with deep understanding of your codebase.",
                "pricing": "Free tier, Pro at $20/month",
                "use_cases": "Software development, coding, debugging",
                "features": "Code generation, refactoring, debugging, integrated AI",
                "tags": ["code", "programming", "development", "editor"],
                "ease_of_use": 4.2,
                "url": "https://cursor.sh",
                "image": "cursor.png"
            },
            {
                "name": "Canva AI",
                "category": "Design",
                "description": "AI-powered design tool with templates and magic editing features.",
                "pricing": "Free tier, Pro at $12/month",
                "use_cases": "Design, social media, marketing, presentations",
                "features": "AI design, magic edit, templates, branding",
                "tags": ["design", "social-media", "marketing", "templates"],
                "ease_of_use": 4.9,
                "url": "https://canva.com",
                "image": "canva.png"
            },
            {
                "name": "Descript",
                "category": "Audio Generation",
                "description": "AI tool for editing audio and video with text-based editing.",
                "pricing": "Free tier, Pro at $24/month",
                "use_cases": "Podcasting, audio editing, transcription",
                "features": "Text-based editing, voice cloning, transcription, AI editing",
                "tags": ["audio", "podcast", "editing", "transcription"],
                "ease_of_use": 4.4,
                "url": "https://descript.com",
                "image": "descript.png"
            },
            {
                "name": "Make.com",
                "category": "Automation",
                "description": "AI-powered automation platform for connecting apps and workflows.",
                "pricing": "Free tier, Pro at $9/month",
                "use_cases": "Workflow automation, integration, productivity",
                "features": "Visual builder, AI integration, triggers, actions",
                "tags": ["automation", "workflow", "integration", "productivity"],
                "ease_of_use": 4.0,
                "url": "https://make.com",
                "image": "make.png"
            }
        ]
        
        self.tools_df = pd.DataFrame(tools_data)
        self.save_tools_csv()
        print(f"✅ Added {len(tools_data)} tools to database")
        
        # Generate embeddings for tools
        self.generate_tool_embeddings()
        
    def save_tools_csv(self):
        """Save tools to CSV"""
        csv_path = self.data_dir / "tools_database.csv"
        self.tools_df.to_csv(csv_path, index=False)
        print(f"✅ Tools saved to {csv_path}")
        
    def generate_tool_embeddings(self):
        """Generate embeddings for all tools"""
        from utils.embeddings import embedding_generator
        
        # Create text representation for each tool
        self.tools_df['text_for_embedding'] = self.tools_df.apply(
            lambda row: f"{row['name']} - {row['category']}: {row['description']} Tags: {', '.join(row['tags'])}",
            axis=1
        )
        
        # Generate embeddings
        texts = self.tools_df['text_for_embedding'].tolist()
        embeddings = embedding_generator.generate_embeddings(texts)
        
        # Store embeddings in ChromaDB
        self._store_in_chromadb(embeddings)
        
    def _store_in_chromadb(self, embeddings):
        """Store embeddings in ChromaDB"""
        import chromadb
        from config.settings import CHROMA_COLLECTION_NAME, VECTOR_DB_DIR
        
        # Initialize ChromaDB client
        client = chromadb.PersistentClient(path=str(VECTOR_DB_DIR))
        
        # Delete existing collection if exists
        try:
            client.delete_collection(CHROMA_COLLECTION_NAME)
        except:
            pass
        
        # Create new collection
        collection = client.create_collection(CHROMA_COLLECTION_NAME)
        
        # Add documents
        ids = [f"tool_{i}" for i in range(len(self.tools_df))]
        documents = self.tools_df['text_for_embedding'].tolist()
        metadatas = self.tools_df[['name', 'category', 'description', 'pricing', 'url']].to_dict('records')
        
        # Convert embeddings properly - FIXED SECTION
        embeddings_list = []
        for emb in embeddings:
            if hasattr(emb, 'tolist'):
                embeddings_list.append(emb.tolist())
            elif isinstance(emb, list):
                embeddings_list.append(emb)
            else:
                embeddings_list.append(list(emb))
        
        collection.add(
            embeddings=embeddings_list,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        
        print(f"✅ Added {len(ids)} tool embeddings to ChromaDB")
        
    def load_tools(self):
        """Load tools from CSV"""
        csv_path = self.data_dir / "tools_database.csv"
        if csv_path.exists():
            self.tools_df = pd.read_csv(csv_path)
            return self.tools_df
        else:
            print("❌ Database file not found. Building sample...")
            self.build_sample_database()
            return self.tools_df

# Singleton instance
database_builder = DatabaseBuilder()