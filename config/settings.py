import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
VECTOR_DB_DIR = BASE_DIR / "vector_db" / "chroma"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# LLM settings
OLLAMA_MODEL = "llama3.2"  # or "mistral", "phi3", "qwen2.5"
OLLAMA_BASE_URL = "http://localhost:11434"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # Free local embeddings

# ChromaDB settings
CHROMA_COLLECTION_NAME = "ai_tools"

# Scoring dimensions
SCORING_DIMENSIONS = [
    "accuracy_value",      # Does it solve the specific problem?
    "usability",           # Is it easy to use?
    "reliability",         # Consistent outputs?
    "agentic_quality",     # Intelligent workflows?
    "cost_efficiency"      # Is it affordable?
]

# UI settings
UI_TITLE = "🤖 The AI Advisor"
UI_ICON = "🧠"
UI_LAYOUT = "wide"

# Evaluation settings
EVALUATION_DATASET_SIZE = 20
HUMAN_AGREEMENT_THRESHOLD = 0.85

# Tool categories
TOOL_CATEGORIES = [
    "Video Generation",
    "Text Generation",
    "Image Generation",
    "Audio Generation",
    "Code Generation",
    "Design",
    "Data Analysis",
    "Automation",
    "Research",
    "Productivity",
    "Marketing",
    "Education"
]