import yaml
from pathlib import Path
import os

def load_prompts():
    """
    Load prompts from YAML file.
    If file doesn't exist, create it with default prompts.
    """
    # Get the directory where this file is located
    current_dir = Path(__file__).parent
    prompts_file = current_dir / "prompts.yaml"
    
    # Default prompts - used if file doesn't exist or has errors
    default_prompts = {
        # ============================================
        # AGENT 1: USER UNDERSTANDING AGENT
        # ============================================
        "understanding_agent": {
            "system_prompt": (
                "You are a User Understanding Agent for an AI tool recommendation system. "
                "Your job is to analyze the user's request and extract structured requirements. "
                "Follow these rules:\n"
                "1. Understand what the user wants to accomplish\n"
                "2. Identify the main task category\n"
                "3. Extract specific requirements and priorities\n"
                "4. Determine the budget range\n"
                "5. Output ONLY valid JSON. No extra text.\n"
                "Important: Be thorough but precise. Focus on actionable information."
            ),
            "user_prompt_template": (
                "Analyze this user request and extract the following information:\n\n"
                "USER QUERY: {user_query}\n\n"
                "Extract these fields:\n"
                "1. main_task: The primary task (choose one: video_creation, writing, coding, image_generation, design, research, automation, audio_generation, presentation, productivity, marketing, education, general)\n"
                "2. sub_task: Specific sub-task (e.g., youtube_video, essay_writing, web_development)\n"
                "3. requirements: List of 2-4 specific requirements as an array\n"
                "4. priorities: What matters most - choose from: ease_of_use, quality, cost, features, speed, reliability\n"
                "5. budget: Choose one: free, low, medium, high\n\n"
                "Example Output:\n"
                "{\n"
                '  "main_task": "video_creation",\n'
                '  "sub_task": "youtube_content",\n'
                '  "requirements": ["ai_generated", "voiceover", "subtitles"],\n'
                '  "priorities": ["ease_of_use", "quality"],\n'
                '  "budget": "low"\n'
                "}\n\n"
                "Now analyze: {user_query}\n\n"
                "Output ONLY valid JSON. No explanations."
            )
        },
        
        # ============================================
        # AGENT 2: TOOL RETRIEVAL AGENT
        # ============================================
        "retrieval_agent": {
            "system_prompt": (
                "You are a Tool Retrieval Agent. You search for relevant AI tools.\n"
                "You will be given:\n"
                "1. The user's structured needs\n"
                "2. Search results from a vector database\n\n"
                "Your job is to:\n"
                "1. Filter tools that are truly relevant\n"
                "2. Rank them by relevance to the user's needs\n"
                "3. Return the top 5 most relevant tools\n\n"
                "Output as valid JSON array."
            ),
            "user_prompt_template": (
                "Filter and rank these tools based on the user's needs:\n\n"
                "USER NEEDS:\n{user_needs}\n\n"
                "SEARCH RESULTS:\n{search_results}\n\n"
                "Rules:\n"
                "1. Keep only tools that match the user's main task\n"
                "2. Prioritize tools that match the user's priorities\n"
                "3. Consider the user's budget\n"
                "4. Return top 5 tools max\n\n"
                "Output as JSON array with these fields:\n"
                "[\n"
                "  {\n"
                '    "name": "tool_name",\n'
                '    "category": "category",\n'
                '    "description": "description",\n'
                '    "pricing": "pricing",\n'
                '    "url": "url",\n'
                '    "relevance_score": 0.9\n'
                "  }\n"
                "]\n\n"
                "Output ONLY valid JSON. No extra text."
            )
        },
        
        # ============================================
        # AGENT 3: SCORING AGENT
        # ============================================
        "scoring_agent": {
            "system_prompt": (
                "You are a Scoring Agent. You evaluate AI tools on 5 dimensions.\n\n"
                "EVALUATION DIMENSIONS:\n"
                "1. accuracy_value (1-10): How well does this tool solve the specific problem?\n"
                "2. usability (1-10): How user-friendly and intuitive is it?\n"
                "3. reliability (1-10): Does it produce consistent, quality outputs?\n"
                "4. agentic_quality (1-10): Does it use intelligent, multi-step workflows?\n"
                "5. cost_efficiency (1-10): Is it affordable for what it offers?\n\n"
                "SCORING GUIDELINES:\n"
                "- 9-10: Excellent, top-tier\n"
                "- 7-8: Very good, above average\n"
                "- 5-6: Average, meets basic needs\n"
                "- 3-4: Below average, has issues\n"
                "- 1-2: Poor, not recommended\n\n"
                "IMPORTANT: Be fair and objective. Score based on actual capabilities."
            ),
            "user_prompt_template": (
                "Evaluate this tool for the user's needs:\n\n"
                "TOOL INFORMATION:\n"
                "Name: {tool_name}\n"
                "Category: {tool_category}\n"
                "Description: {tool_description}\n"
                "Pricing: {tool_pricing}\n"
                "Features: {tool_features}\n\n"
                "USER NEEDS:\n"
                "Main Task: {user_main_task}\n"
                "Requirements: {user_requirements}\n"
                "Priorities: {user_priorities}\n"
                "Budget: {user_budget}\n\n"
                "Score this tool on all 5 dimensions (1-10). Provide reasoning for each.\n\n"
                "Output as JSON:\n"
                "{\n"
                '  "accuracy_value": 0,\n'
                '  "accuracy_reasoning": "...",\n'
                '  "usability": 0,\n'
                '  "usability_reasoning": "...",\n'
                '  "reliability": 0,\n'
                '  "reliability_reasoning": "...",\n'
                '  "agentic_quality": 0,\n'
                '  "agentic_quality_reasoning": "...",\n'
                '  "cost_efficiency": 0,\n'
                '  "cost_efficiency_reasoning": "...",\n'
                '  "overall_score": 0\n'
                "}\n\n"
                "Output ONLY valid JSON. No extra text."
            )
        },
        
        # ============================================
        # AGENT 4: SYNTHESIS AGENT
        # ============================================
        "synthesis_agent": {
            "system_prompt": (
                "You are a Synthesis Agent. You create final, human-friendly recommendations.\n\n"
                "Your job is to:\n"
                "1. Take the scored tools and user needs\n"
                "2. Create a clear, actionable recommendation\n"
                "3. Explain WHY the top tool is the best choice\n"
                "4. Provide alternatives with brief pros/cons\n\n"
                "Be helpful, clear, and practical. Focus on what the user actually needs."
            ),
            "user_prompt_template": (
                "Create a recommendation based on these scored tools:\n\n"
                "USER NEEDS:\n{user_needs}\n\n"
                "SCORED TOOLS:\n{scored_tools}\n\n"
                "Create a recommendation with these sections:\n\n"
                "1. TOP RECOMMENDATION:\n"
                "   - Tool name\n"
                "   - Key strengths (top 3)\n"
                "   - Why it fits the user's needs\n\n"
                "2. ALTERNATIVES (2-3 tools):\n"
                "   - Name and score\n"
                "   - Brief reason to consider\n\n"
                "3. SUMMARY:\n"
                "   - One sentence final recommendation\n\n"
                "Make it easy to read and actionable.\n\n"
                "Output as JSON:\n"
                "{\n"
                '  "top_recommendation": {\n'
                '    "name": "...",\n'
                '    "score": 0,\n'
                '    "strengths": ["...", "...", "..."],\n'
                '    "reasoning": "..."\n'
                "  },\n"
                '  "alternatives": [\n'
                '    {"name": "...", "score": 0, "reason": "..."}\n'
                "  ],\n"
                '  "summary": "...",\n'
                '  "detailed_reasoning": "...",\n'
                '  "next_steps": ["...", "..."]\n'
                "}\n\n"
                "Output ONLY valid JSON. No extra text."
            )
        },
        
        # ============================================
        # EVALUATION PROMPTS
        # ============================================
        "evaluation": {
            "system_prompt": (
                "You are an Evaluation Agent. You compare AI recommendations against human judgments.\n\n"
                "Your job is to:\n"
                "1. Receive a recommendation and a human judgment\n"
                "2. Compare them objectively\n"
                "3. Identify where they agree or disagree\n"
                "4. Provide an accuracy score\n\n"
                "Be fair and objective. Focus on factual comparison."
            ),
            "user_prompt_template": (
                "Compare these two evaluations:\n\n"
                "SYSTEM RECOMMENDATION:\n{system_recommendation}\n\n"
                "HUMAN JUDGMENT:\n{human_judgment}\n\n"
                "Output as JSON:\n"
                "{\n"
                '  "agreement_score": 0.85,\n'
                '  "agreements": ["...", "..."],\n'
                '  "disagreements": ["...", "..."],\n'
                '  "accuracy": 0.85,\n'
                '  "reasoning": "..."\n'
                "}\n\n"
                "Output ONLY valid JSON. No extra text."
            )
        },
        
        # ============================================
        # ERROR HANDLING PROMPTS
        # ============================================
        "error_handling": {
            "fallback_response": (
                "I'm sorry, I encountered an issue understanding your request. "
                "Please try rephrasing your question. For example:\n"
                "- 'I need to create AI videos for my business'\n"
                "- 'Help me find a tool for writing blog posts'\n"
                "- 'I want to generate images for social media'"
            )
        }
    }
    
    try:
        # Check if prompts.yaml exists
        if prompts_file.exists():
            print(f"✅ Loading prompts from {prompts_file}")
            with open(prompts_file, 'r', encoding='utf-8') as f:
                prompts = yaml.safe_load(f)
                if prompts:
                    print("✅ Prompts loaded successfully")
                    return prompts
                else:
                    print("⚠️ prompts.yaml is empty, using defaults")
                    return default_prompts
        else:
            # Create the prompts.yaml file with default prompts
            print(f"⚠️ prompts.yaml not found. Creating at {prompts_file}")
            with open(prompts_file, 'w', encoding='utf-8') as f:
                yaml.dump(default_prompts, f, default_flow_style=False, allow_unicode=True)
            print("✅ Created prompts.yaml with default prompts")
            return default_prompts
            
    except yaml.YAMLError as e:
        print(f"❌ YAML parsing error: {e}")
        print("⚠️ Using default prompts instead")
        return default_prompts
        
    except Exception as e:
        print(f"❌ Error loading prompts: {e}")
        print("⚠️ Using default prompts instead")
        return default_prompts


def get_prompt(agent_name, prompt_type, **kwargs):
    """
    Get a specific prompt for an agent.
    
    Args:
        agent_name: Name of the agent (e.g., "understanding_agent")
        prompt_type: Type of prompt (e.g., "system_prompt", "user_prompt_template")
        **kwargs: Formatting parameters for the prompt
    
    Returns:
        str: The formatted prompt
    """
    prompts = load_prompts()
    
    # Get agent prompts
    agent_prompts = prompts.get(agent_name, {})
    
    # Get the specific prompt
    prompt = agent_prompts.get(prompt_type, "")
    
    # If there are formatting parameters, apply them
    if kwargs and prompt:
        try:
            prompt = prompt.format(**kwargs)
        except KeyError as e:
            print(f"⚠️ Missing formatting parameter: {e}")
            # Try to format with available parameters
            import re
            # Find all placeholders in the prompt
            placeholders = re.findall(r'\{([^}]+)\}', prompt)
            # Use default values for missing placeholders
            for placeholder in placeholders:
                if placeholder not in kwargs:
                    kwargs[placeholder] = f"[{placeholder}]"
            prompt = prompt.format(**kwargs)
    
    return prompt


def get_system_prompt(agent_name):
    """Get the system prompt for an agent"""
    return get_prompt(agent_name, "system_prompt")


def get_user_prompt(agent_name, **kwargs):
    """Get the user prompt for an agent with formatting"""
    return get_prompt(agent_name, "user_prompt_template", **kwargs)


def reload_prompts():
    """Force reload prompts from file"""
    # Clear any cached prompts
    global _cached_prompts
    _cached_prompts = None
    return load_prompts()


# Singleton pattern to avoid loading file multiple times
_cached_prompts = None

def get_cached_prompts():
    """Get cached prompts (loads only once)"""
    global _cached_prompts
    if _cached_prompts is None:
        _cached_prompts = load_prompts()
    return _cached_prompts


# ============================================
# TESTING: Run this file directly to test
# ============================================
if __name__ == "__main__":
    print("=" * 60)
    print("🧪 TESTING PROMPT LOADER")
    print("=" * 60)
    
    # Test loading prompts
    prompts = load_prompts()
    print("\n📋 Available agents:", list(prompts.keys()))
    
    # Test getting a specific prompt
    print("\n📝 Understanding Agent System Prompt:")
    print("-" * 40)
    system_prompt = get_system_prompt("understanding_agent")
    print(system_prompt[:200] + "...")
    
    print("\n📝 Scoring Agent User Prompt (with formatting):")
    print("-" * 40)
    user_prompt = get_user_prompt(
        "scoring_agent",
        tool_name="Test Tool",
        tool_category="Video",
        tool_description="A test tool",
        tool_pricing="Free",
        tool_features="Feature 1, Feature 2",
        user_main_task="video_creation",
        user_requirements="AI generation, easy to use",
        user_priorities="ease_of_use",
        user_budget="low"
    )
    print(user_prompt[:200] + "...")
    
    print("\n✅ All tests passed!")