import sys
import logging
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import UI_TITLE
from utils.helpers import setup_logger
from utils.database_builder import database_builder
from agents import UnderstandingAgent, RetrievalAgent, ScoringAgent, SynthesisAgent

# Setup logger
logger = setup_logger("ai_advisor", "logs/ai_advisor.log")

class AIAdvisor:
    def __init__(self):
        logger.info("🚀 Starting AI Advisor...")
        self.understanding_agent = UnderstandingAgent()
        self.retrieval_agent = RetrievalAgent()
        self.scoring_agent = ScoringAgent()
        self.synthesis_agent = SynthesisAgent()
        
    def recommend(self, user_query):
        """
        Main recommendation flow
        """
        logger.info(f"📝 Processing query: {user_query[:50]}...")
        
        # Step 1: Understand user needs
        user_needs = self.understanding_agent.understand_user_query(user_query)
        logger.info(f"✅ Understanding complete: {user_needs}")
        
        # Step 2: Retrieve relevant tools
        tools = self.retrieval_agent.search_tools(user_needs, top_k=5)
        logger.info(f"✅ Retrieved {len(tools)} tools")
        
        # Step 3: Score tools
        scored_tools = self.scoring_agent.score_tools(tools, user_needs)
        logger.info(f"✅ Scored {len(scored_tools)} tools")
        
        # Step 4: Generate recommendation
        recommendation = self.synthesis_agent.generate_recommendation(user_needs, scored_tools)
        logger.info("✅ Recommendation complete")
        
        return recommendation
    
    def run_cli(self):
        """Run in CLI mode"""
        print(f"\n{'='*60}")
        print(f"    {UI_TITLE}")
        print(f"{'='*60}")
        print("\nWelcome! Tell me what you want to do.")
        print("Type 'exit' to quit.\n")
        
        while True:
            try:
                query = input("💬 What do you need help with? ")
                
                if query.lower() in ['exit', 'quit', 'bye']:
                    print("\n👋 Goodbye! Have a great day!")
                    break
                
                if not query.strip():
                    continue
                
                print("\n⏳ Analyzing your request...\n")
                
                # Get recommendation
                recommendation = self.recommend(query)
                
                # Display results
                self._display_recommendation(recommendation)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                logger.error(f"❌ Error: {e}")
                print(f"\n❌ Sorry, something went wrong: {e}\n")
    
    def _display_recommendation(self, recommendation):
        """Display recommendation in CLI"""
        top = recommendation.get("top_recommendation")
        if not top:
            print("❌ No tools found. Please try a different query.\n")
            return
        
        print(f"\n{'='*60}")
        print(f"🎯 TOP RECOMMENDATION")
        print(f"{'='*60}")
        print(f"\n📌 {top.get('name', 'Unknown')}")
        print(f"   Category: {top.get('category', 'General')}")
        print(f"   💰 Pricing: {top.get('pricing', 'Unknown')}")
        print(f"   ⭐ Score: {top.get('average_score', 0):.1f}/10")
        print(f"\n📝 Description: {top.get('description', '')}")
        print(f"\n🔗 URL: {top.get('url', '')}")
        
        # Show scores
        scores = top.get('scores', {})
        if scores:
            print(f"\n📊 Detailed Scores:")
            for dim, score in scores.items():
                dim_name = dim.replace('_', ' ').title()
                bar = "█" * int(score) + "░" * (10 - int(score))
                print(f"   {dim_name}: {bar} {score:.1f}/10")
        
        # Show alternative tools
        top_3 = recommendation.get("top_3_tools", [])
        if len(top_3) > 1:
            print(f"\n{'='*60}")
            print(f"🔄 ALTERNATIVE OPTIONS")
            print(f"{'='*60}")
            for i, tool in enumerate(top_3[1:], start=1):
                print(f"\n{i}. {tool.get('name', 'Unknown')} ({tool.get('average_score', 0):.1f}/10)")
                print(f"   💰 {tool.get('pricing', 'Unknown')}")
        
        print(f"\n{'='*60}")
        print(f"💡 {recommendation.get('summary', '')}")
        print(f"{'='*60}\n")

def main():
    advisor = AIAdvisor()
    advisor.run_cli()

if __name__ == "__main__":
    main()