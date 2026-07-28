import ollama
import json
from config.settings import OLLAMA_MODEL, SCORING_DIMENSIONS
from config.prompts import load_prompts
import logging

logger = logging.getLogger(__name__)

# Category mapping for bonus scoring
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

class ScoringAgent:
    def __init__(self):
        self.model = OLLAMA_MODEL
        self.dimensions = SCORING_DIMENSIONS
        self.prompts = load_prompts()
        self.system_prompt = self.prompts.get("scoring_agent", {}).get("system_prompt", "")
    
    def score_tools(self, tools, user_needs):
        """
        Score each tool on multiple dimensions
        """
        scored_tools = []
        
        for tool in tools:
            try:
                score = self._score_single_tool(tool, user_needs)
                scored_tools.append(score)
            except Exception as e:
                logger.error(f"❌ Error scoring {tool.get('name', 'unknown')}: {e}")
                # Fallback scores
                scored_tools.append(self._fallback_score(tool, user_needs))
        
        # Sort by average score
        scored_tools.sort(key=lambda x: x.get('average_score', 0), reverse=True)
        
        logger.info(f"✅ Scored {len(scored_tools)} tools")
        return scored_tools
    
    def _score_single_tool(self, tool, user_needs):
        """
        Score a single tool using LLM
        """
        try:
            # Get expected category
            main_task = user_needs.get("main_task", "")
            expected_category = TASK_TO_CATEGORY.get(main_task, "")
            tool_category = tool.get('category', '')
            
            # Check if Ollama is available
            try:
                # Get prompt template
                prompt_template = self.prompts.get("scoring_agent", {}).get(
                    "user_prompt_template",
                    "Evaluate this tool:\nTool: {tool_name}\nDescription: {tool_description}\nUser Needs: {user_needs}\nProvide scores for each dimension."
                )
                
                # Format prompt
                user_prompt = prompt_template.format(
                    tool_name=tool.get('name', 'Unknown'),
                    tool_description=tool.get('description', ''),
                    tool_category=tool.get('category', 'General'),
                    tool_pricing=tool.get('pricing', 'Unknown'),
                    tool_features=tool.get('features', ''),
                    user_main_task=user_needs.get('main_task', 'general'),
                    user_requirements=', '.join(user_needs.get('requirements', [])),
                    user_priorities=', '.join(user_needs.get('priorities', [])),
                    user_budget=user_needs.get('budget', 'medium')
                )
                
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
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    scores_data = json.loads(json_match.group())
                else:
                    scores_data = {}
                
                # Extract scores
                scores = {}
                for dim in self.dimensions:
                    if dim in scores_data:
                        scores[dim] = float(scores_data[dim])
                    else:
                        scores[dim] = 6.0  # Default score
                
            except Exception as e:
                logger.warning(f"⚠️ Ollama error, using fallback scoring: {e}")
                scores = {}
                for dim in self.dimensions:
                    scores[dim] = 6.0
            
            # Give bonus for category match
            if tool_category == expected_category and expected_category:
                for dim in self.dimensions:
                    scores[dim] = min(scores[dim] + 2.0, 10.0)
            
            # Give bonus for pricing matching budget
            budget = user_needs.get('budget', 'medium')
            pricing = tool.get('pricing', '').lower()
            if budget == 'free' and 'free' in pricing:
                scores['cost_efficiency'] = min(scores.get('cost_efficiency', 6.0) + 2.0, 10.0)
            
            # Cap scores at 10
            for dim in self.dimensions:
                scores[dim] = min(max(scores[dim], 1.0), 10.0)
            
            # Add to tool
            tool_with_scores = tool.copy()
            tool_with_scores['scores'] = scores
            
            # Calculate average score
            tool_with_scores['average_score'] = sum(scores.values()) / len(scores)
            
            return tool_with_scores
            
        except Exception as e:
            logger.error(f"❌ Error in LLM scoring: {e}")
            return self._fallback_score(tool, user_needs)
    
    def _fallback_score(self, tool, user_needs):
        """Fallback scoring if LLM fails"""
        tool_with_scores = tool.copy()
        scores = {}
        
        # Get expected category
        main_task = user_needs.get("main_task", "")
        expected_category = TASK_TO_CATEGORY.get(main_task, "")
        tool_category = tool.get('category', '')
        
        # Base scores
        for dim in self.dimensions:
            scores[dim] = 6.0
        
        # Category bonus
        if tool_category == expected_category and expected_category:
            for dim in self.dimensions:
                scores[dim] = min(scores[dim] + 2.0, 10.0)
        
        # Pricing bonus
        budget = user_needs.get('budget', 'medium')
        pricing = tool.get('pricing', '').lower()
        if budget == 'free' and 'free' in pricing:
            scores['cost_efficiency'] = min(scores.get('cost_efficiency', 6.0) + 2.0, 10.0)
        
        tool_with_scores['scores'] = scores
        tool_with_scores['average_score'] = sum(scores.values()) / len(scores)
        return tool_with_scores