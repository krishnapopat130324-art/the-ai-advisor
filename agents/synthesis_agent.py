import ollama
import json
from config.settings import OLLAMA_MODEL
from config.prompts import load_prompts
import logging

logger = logging.getLogger(__name__)

class SynthesisAgent:
    def __init__(self):
        self.model = OLLAMA_MODEL
        self.prompts = load_prompts()
        self.system_prompt = self.prompts.get("synthesis_agent", {}).get("system_prompt", "")
    
    def generate_recommendation(self, user_needs, scored_tools):
        """
        Generate final recommendation report
        """
        try:
            # Sort tools by average score
            sorted_tools = sorted(scored_tools, key=lambda x: x.get('average_score', 0), reverse=True)
            
            # Create recommendation structure
            recommendation = {
                "top_recommendation": sorted_tools[0] if sorted_tools else None,
                "top_3_tools": sorted_tools[:3] if sorted_tools else [],
                "comparison": self._create_comparison(sorted_tools),
                "reasoning": self._generate_reasoning(user_needs, sorted_tools),
                "summary": self._generate_summary(user_needs, sorted_tools)
            }
            
            logger.info("✅ Recommendation generated")
            return recommendation
            
        except Exception as e:
            logger.error(f"❌ Synthesis Agent error: {e}")
            return self._fallback_recommendation(user_needs, scored_tools)
    
    def _create_comparison(self, tools):
        """Create side-by-side comparison"""
        comparison = []
        for tool in tools[:3]:
            comp = {
                "name": tool.get('name', 'Unknown'),
                "category": tool.get('category', 'General'),
                "pricing": tool.get('pricing', 'Unknown'),
                "scores": tool.get('scores', {}),
                "average_score": tool.get('average_score', 0)
            }
            comparison.append(comp)
        return comparison
    
    def _generate_reasoning(self, user_needs, tools):
        """Generate reasoning for recommendation"""
        if not tools:
            return "No tools found matching your needs."
        
        top_tool = tools[0]
        main_task = user_needs.get('main_task', 'general')
        
        # Map task to readable name
        task_names = {
            "video_creation": "creating AI videos",
            "writing": "writing content",
            "coding": "coding and programming",
            "image_generation": "generating images",
            "design": "designing",
            "research": "research",
            "audio_generation": "creating audio",
            "presentation": "making presentations",
            "automation": "automating workflows"
        }
        task_name = task_names.get(main_task, main_task)
        
        reasoning = f"""
        🎯 Why I recommend {top_tool.get('name', 'Unknown')}:
        
        1. **Your primary need**: You want to {task_name}
        2. **Perfect match**: {top_tool.get('name')} is a {top_tool.get('category', 'General')} tool that excels in this area
        3. **Key strengths**: {self._get_strengths(top_tool)}
        4. **Pricing**: {top_tool.get('pricing', 'Unknown')} - fits your requirements
        5. **Overall score**: {top_tool.get('average_score', 0):.1f}/10
        
        This tool was selected because it matches your priorities: {', '.join(user_needs.get('priorities', ['quality']))}
        """
        
        return reasoning
    
    def _get_strengths(self, tool):
        """Get tool strengths from scores"""
        scores = tool.get('scores', {})
        strengths = []
        for dim, score in scores.items():
            if score >= 7:
                strengths.append(dim.replace('_', ' ').title())
        return ", ".join(strengths[:3]) if strengths else "Good all-around performer"
    
    def _generate_summary(self, user_needs, tools):
        """Generate summary"""
        if not tools:
            return "No tools found."
        
        top = tools[0]
        main_task = user_needs.get('main_task', 'general')
        
        task_names = {
            "video_creation": "creating AI videos",
            "writing": "writing content",
            "coding": "coding",
            "image_generation": "generating images",
            "design": "designing",
            "research": "research",
            "audio_generation": "creating audio",
            "presentation": "making presentations",
            "automation": "automating workflows"
        }
        task_name = task_names.get(main_task, main_task)
        
        return f"Based on your need for {task_name}, I recommend **{top.get('name', 'Unknown')}** as your best option. It scored **{top.get('average_score', 0):.1f}/10** and matches your priorities perfectly!"
    
    def _fallback_recommendation(self, user_needs, tools):
        """Fallback recommendation"""
        return {
            "top_recommendation": tools[0] if tools else None,
            "top_3_tools": tools[:3] if tools else [],
            "comparison": self._create_comparison(tools),
            "reasoning": "Based on your needs, these tools are recommended.",
            "summary": "Check out these recommended tools!"
        }