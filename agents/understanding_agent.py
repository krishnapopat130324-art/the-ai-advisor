import json
import ollama
from config.settings import OLLAMA_MODEL
from config.prompts import load_prompts
from utils.helpers import safe_get
import logging

logger = logging.getLogger(__name__)

class UnderstandingAgent:
    def __init__(self):
        self.model = OLLAMA_MODEL
        self.prompts = load_prompts()
        self.system_prompt = self.prompts.get("understanding_agent", {}).get("system_prompt", "")
        
    def understand_user_query(self, user_query):
        """
        Analyze user query and extract structured needs
        """
        try:
            # Get the user prompt template
            user_prompt_template = self.prompts.get("understanding_agent", {}).get(
                "user_prompt_template", 
                "Analyze this request: {user_query}\nExtract: main_task, sub_task, requirements, priorities, budget"
            )
            
            # Format the prompt
            user_prompt = user_prompt_template.format(user_query=user_query)
            
            # Call Ollama
            response = ollama.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            
            # Parse response
            response_text = response['message']['content']
            
            # Try to extract JSON
            try:
                # Find JSON in response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    result = json.loads(json_match.group())
                else:
                    result = self._fallback_parse(user_query)
            except:
                result = self._fallback_parse(user_query)
            
            logger.info(f"✅ User understanding complete for: {user_query[:50]}...")
            return result
            
        except Exception as e:
            logger.error(f"❌ Understanding Agent error: {e}")
            return self._fallback_parse(user_query)
    
    def _fallback_parse(self, user_query):
        """Fallback parsing if LLM fails"""
        query_lower = user_query.lower()
        
        # Default structure
        result = {
            "main_task": "general",
            "sub_task": "",
            "requirements": [],
            "priorities": ["ease_of_use", "quality"],
            "budget": "medium"
        }
        
        # Simple keyword matching
        if any(word in query_lower for word in ["video", "edit", "create video", "make video"]):
            result["main_task"] = "video_creation"
            result["sub_task"] = "content_creation"
            result["requirements"].append("ai_generated")
        elif any(word in query_lower for word in ["write", "blog", "content", "article"]):
            result["main_task"] = "writing"
            result["sub_task"] = "content_creation"
            result["requirements"].append("text_generation")
        elif any(word in query_lower for word in ["code", "programming", "develop", "app"]):
            result["main_task"] = "coding"
            result["sub_task"] = "development"
            result["requirements"].append("code_generation")
        elif any(word in query_lower for word in ["image", "picture", "art", "design"]):
            result["main_task"] = "image_generation"
            result["sub_task"] = "design"
            result["requirements"].append("ai_generated")
        elif any(word in query_lower for word in ["presentation", "slide", "pitch"]):
            result["main_task"] = "presentation"
            result["sub_task"] = "business"
            result["requirements"].append("design")
        elif any(word in query_lower for word in ["research", "study", "learn", "note"]):
            result["main_task"] = "research"
            result["sub_task"] = "learning"
            result["requirements"].append("organization")
        
        # Check for budget hints
        if "free" in query_lower:
            result["budget"] = "free"
        elif "cheap" in query_lower or "low" in query_lower:
            result["budget"] = "low"
        elif "expensive" in query_lower or "high" in query_lower:
            result["budget"] = "high"
        
        return result