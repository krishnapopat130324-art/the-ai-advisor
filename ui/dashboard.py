import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys
import time

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from main import AIAdvisor
from config.settings import UI_TITLE, UI_LAYOUT, SCORING_DIMENSIONS

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="AI Advisor - Your Personal AI Consultant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS - Premium Light Theme
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8edf5 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        padding: 2.5rem 2.5rem 2.5rem 2.5rem;
        border-radius: 24px;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: shimmer 25s infinite linear;
    }
    
    @keyframes shimmer {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .main-header h1 {
        color: white;
        font-size: 3.2rem;
        font-weight: 800;
        letter-spacing: -1.5px;
        margin: 0;
        position: relative;
        z-index: 1;
        text-shadow: 0 2px 40px rgba(0,0,0,0.15);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        margin-top: 0.5rem;
        position: relative;
        z-index: 1;
        font-weight: 300;
        letter-spacing: 0.5px;
    }
    
    .main-header .badge {
        display: inline-block;
        background: rgba(255,255,255,0.2);
        backdrop-filter: blur(10px);
        padding: 0.4rem 1.8rem;
        border-radius: 50px;
        color: white;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-top: 0.8rem;
        position: relative;
        z-index: 1;
        border: 1px solid rgba(255,255,255,0.25);
    }
    
    .rec-card {
        background: white;
        border: 2px solid rgba(102, 126, 234, 0.12);
        border-radius: 24px;
        padding: 2rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 40px rgba(102, 126, 234, 0.08);
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
    }
    
    .rec-card:hover {
        box-shadow: 0 12px 60px rgba(102, 126, 234, 0.15);
    }
    
    .rec-card::before {
        content: '★ BEST PICK';
        position: absolute;
        top: 1.2rem;
        right: -3rem;
        background: linear-gradient(135deg, #f093fb, #f5576c);
        color: white;
        padding: 0.3rem 3.5rem;
        font-size: 0.6rem;
        font-weight: 700;
        letter-spacing: 1.5px;
        transform: rotate(45deg);
        text-transform: uppercase;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.3);
    }
    
    .tool-name {
        color: #2d3748;
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -1.5px;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
    }
    
    .tool-category {
        display: inline-block;
        background: rgba(102, 126, 234, 0.1);
        padding: 0.25rem 1.2rem;
        border-radius: 50px;
        color: #667eea;
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 0.3rem;
    }
    
    .tool-price {
        color: #718096;
        margin-top: 0.5rem;
    }
    
    .tool-score {
        font-size: 3.5rem;
        font-weight: 800;
        color: #667eea;
        text-align: right;
        margin: 0;
    }
    
    .tool-score-label {
        color: #a0aec0;
        font-size: 0.8rem;
        font-weight: 500;
        text-align: right;
    }
    
    .section-label {
        color: #a0aec0;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-top: 1.5rem;
        margin-bottom: 0.3rem;
    }
    
    .description-text {
        color: #4a5568;
        font-size: 1rem;
        margin-top: 0.3rem;
    }
    
    .score-bar-container {
        margin: 0.8rem 0;
    }
    
    .score-bar-label {
        color: #4a5568;
        font-size: 0.85rem;
        font-weight: 500;
        display: flex;
        justify-content: space-between;
    }
    
    .score-bar-label .score-value {
        font-weight: 600;
        color: #667eea;
    }
    
    .score-bar-track {
        background: #edf2f7;
        border-radius: 12px;
        height: 8px;
        overflow: hidden;
        margin-top: 5px;
    }
    
    .score-bar-fill {
        height: 100%;
        border-radius: 12px;
        transition: width 1.5s cubic-bezier(0.22, 1, 0.36, 1);
        background: linear-gradient(90deg, #667eea, #764ba2);
    }
    
    .visit-btn {
        display: inline-block;
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 0.7rem 2rem;
        border-radius: 14px;
        text-decoration: none;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.3);
        margin-top: 1.5rem;
    }
    
    .visit-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 2.5rem;
        font-weight: 600;
        font-size: 1.05rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 25px rgba(102, 126, 234, 0.3);
        width: 100%;
        letter-spacing: 0.5px;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 40px rgba(102, 126, 234, 0.4);
    }
    
    .stTextArea > div > div > textarea {
        background: white;
        border: 2px solid #e2e8f0;
        border-radius: 16px;
        color: #2d3748;
        font-size: 1rem;
        padding: 1rem 1.2rem;
        transition: all 0.3s ease;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.02);
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
    }
    
    .stTextArea > div > div > textarea::placeholder {
        color: #a0aec0;
    }
    
    .custom-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, #764ba2, transparent);
        margin: 2rem 0;
        border: none;
    }
    
    .alt-tool {
        background: white;
        border: 1px solid #edf2f7;
        border-radius: 16px;
        padding: 1.2rem;
        margin: 0.6rem 0;
        transition: all 0.3s ease;
    }
    
    .alt-tool:hover {
        background: #f7fafc;
        border-color: #667eea;
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(102, 126, 234, 0.08);
    }
    
    .alt-name {
        color: #2d3748;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .alt-score {
        color: #667eea;
        font-weight: 700;
    }
    
    .alt-meta {
        color: #a0aec0;
        font-size: 0.8rem;
    }
    
    .success-message {
        background: rgba(102, 126, 234, 0.08);
        border-left: 4px solid #667eea;
        padding: 1rem 1.5rem;
        border-radius: 14px;
        color: #4a5568;
        font-weight: 500;
    }
    
    .reason-box {
        background: #f7fafc;
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        margin-top: 1rem;
        border: 1px solid #edf2f7;
        color: #4a5568;
        line-height: 1.8;
        white-space: pre-wrap;
    }
    
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #a0aec0;
        font-size: 0.8rem;
        letter-spacing: 0.5px;
        border-top: 1px solid #edf2f7;
        margin-top: 2rem;
    }
    
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f7fafc;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 10px;
    }
    
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(0,0,0,0.04);
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    @media (max-width: 768px) {
        .main-header h1 { font-size: 2rem; }
        .tool-name { font-size: 1.8rem; }
        .rec-card { padding: 1.5rem; }
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================
st.markdown(f"""
<div class="main-header">
    <h1>🧠 {UI_TITLE}</h1>
    <p>Your Personal AI Tool Consultant — Powered by Advanced Intelligence</p>
    <span class="badge">✨ Enterprise Grade • Real-time Analysis • 100+ Tools</span>
</div>
""", unsafe_allow_html=True)

# Initialize advisor
@st.cache_resource
def get_advisor():
    return AIAdvisor()

advisor = get_advisor()

# ============================================
# MAIN INPUT SECTION
# ============================================
st.markdown('<p style="color: #4a5568; font-weight: 300; font-size: 1.1rem; margin-bottom: 1.5rem;">Tell me what you need, and I\'ll recommend the perfect AI tool for you.</p>', unsafe_allow_html=True)

user_query = st.text_area(
    "",
    placeholder="Example: I want to create AI-generated videos for my YouTube channel...",
    height=80,
    label_visibility="collapsed"
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    analyze_button = st.button("🔍 Find the Perfect Tool", type="primary", use_container_width=True)

st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

# ============================================
# MAIN LOGIC
# ============================================
if analyze_button and user_query:
    with st.spinner("🧠 Analyzing your request..."):
        try:
            recommendation = advisor.recommend(user_query)
            
            top = recommendation.get("top_recommendation")
            
            if top:
                st.markdown("""
                <div class="success-message">
                    ✅ Found the perfect tool for you!
                </div>
                """, unsafe_allow_html=True)
                
                scores = top.get('scores', {})
                avg_score = top.get('average_score', 0)
                
                # ============================================
                # TOP RECOMMENDATION - CLEAN, NO HTML DIVS
                # ============================================
                with st.container():
                    st.markdown('<div class="rec-card">', unsafe_allow_html=True)
                    
                    # Row 1: Name + Score
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f'<div class="tool-name">{top.get("name", "Unknown")}</div>', unsafe_allow_html=True)
                    with col2:
                        st.markdown(f'<div class="tool-score">{avg_score:.1f}</div>', unsafe_allow_html=True)
                        st.markdown('<div class="tool-score-label">Overall Score</div>', unsafe_allow_html=True)
                    
                    # Row 2: Category + Pricing
                    st.markdown(f'<span class="tool-category">📂 {top.get("category", "General")}</span>', unsafe_allow_html=True)
                    st.markdown(f'<div class="tool-price">💰 {top.get("pricing", "Unknown")}</div>', unsafe_allow_html=True)
                    
                    # Description
                    st.markdown('<div class="section-label">Description</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="description-text">{top.get("description", "No description available")}</div>', unsafe_allow_html=True)
                    
                    # Scores
                    st.markdown('<div class="section-label">Performance Scores</div>', unsafe_allow_html=True)
                    
                    for dim, score in scores.items():
                        dim_name = dim.replace('_', ' ').title()
                        st.markdown(f"""
                        <div class="score-bar-container">
                            <div class="score-bar-label">
                                <span>{dim_name}</span>
                                <span class="score-value">{score:.1f}/10</span>
                            </div>
                            <div class="score-bar-track">
                                <div class="score-bar-fill" style="width: {score*10}%;"></div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Visit Website
                    url = top.get('url', '')
                    if url:
                        st.markdown(f'<a href="{url}" target="_blank" class="visit-btn">🔗 Visit Website</a>', unsafe_allow_html=True)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # ============================================
                # ALTERNATIVE OPTIONS
                # ============================================
                top_3 = recommendation.get("top_3_tools", [])
                if len(top_3) > 1:
                    st.markdown("""
                    <div style="margin-top: 2rem;">
                        <h3 style="color: #2d3748; font-weight: 600; margin-bottom: 1rem; font-size: 1.3rem;">🔄 Alternative Options</h3>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    alt_cols = st.columns(min(len(top_3) - 1, 3))
                    for i, tool in enumerate(top_3[1:]):
                        with alt_cols[i % 3]:
                            st.markdown(f"""
                            <div class="alt-tool">
                                <div class="alt-name">{tool.get('name', 'Unknown')}</div>
                                <div class="alt-meta">{tool.get('category', 'General')}</div>
                                <div class="alt-score">⭐ {tool.get('average_score', 0):.1f}/10</div>
                                <div class="alt-meta">💰 {tool.get('pricing', 'Unknown')}</div>
                            </div>
                            """, unsafe_allow_html=True)
                
                # ============================================
                # REASONING
                # ============================================
                reasoning = recommendation.get("reasoning", "")
                summary = recommendation.get("summary", "")
                
                if reasoning:
                    with st.expander("💡 Why This Recommendation?", expanded=False):
                        clean_reasoning = reasoning.replace('\\n', '\n').replace('**', '')
                        st.markdown(f'<div class="reason-box">{clean_reasoning}</div>', unsafe_allow_html=True)
                
                if summary:
                    st.markdown(f"""
                    <div style="background: rgba(102, 126, 234, 0.05); border: 1px solid rgba(102, 126, 234, 0.1); border-radius: 14px; padding: 1rem 1.5rem; margin-top: 1.5rem;">
                        <p style="color: #4a5568; font-weight: 500; margin: 0;">💡 {summary}</p>
                    </div>
                    """, unsafe_allow_html=True)
                
            else:
                st.warning("No tools found. Please try a different query.")
                
        except Exception as e:
            st.error(f"❌ Something went wrong: {e}")
            st.info("Try refining your query or starting again.")

elif analyze_button and not user_query:
    st.warning("⚠️ Please describe what you need help with!")

# ============================================
# SIDEBAR
# ============================================
with st.sidebar:
    st.markdown("""
    <div style="padding: 1rem 0;">
        <h3 style="color: #2d3748; font-weight: 700; font-size: 1.2rem;">📊 How It Works</h3>
        <div style="color: #4a5568; font-size: 0.9rem; line-height: 2.2;">
            <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.5rem 0; padding: 0.5rem 0.8rem; background: rgba(102, 126, 234, 0.04); border-radius: 12px;">
                <span style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; border-radius: 50%; width: 26px; height: 26px; display: flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: 700; flex-shrink: 0;">1</span>
                <span>Tell me your task</span>
            </div>
            <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.5rem 0; padding: 0.5rem 0.8rem; background: rgba(102, 126, 234, 0.04); border-radius: 12px;">
                <span style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; border-radius: 50%; width: 26px; height: 26px; display: flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: 700; flex-shrink: 0;">2</span>
                <span>I analyze your needs</span>
            </div>
            <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.5rem 0; padding: 0.5rem 0.8rem; background: rgba(102, 126, 234, 0.04); border-radius: 12px;">
                <span style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; border-radius: 50%; width: 26px; height: 26px; display: flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: 700; flex-shrink: 0;">3</span>
                <span>Search 100+ AI tools</span>
            </div>
            <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.5rem 0; padding: 0.5rem 0.8rem; background: rgba(102, 126, 234, 0.04); border-radius: 12px;">
                <span style="background: linear-gradient(135deg, #667eea, #764ba2); color: white; border-radius: 50%; width: 26px; height: 26px; display: flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: 700; flex-shrink: 0;">4</span>
                <span>Get recommendations</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("""
    <div>
        <h4 style="color: #2d3748; font-weight: 600; font-size: 1rem;">🎯 Scoring Dimensions</h4>
    """, unsafe_allow_html=True)
    
    for dim in SCORING_DIMENSIONS:
        dim_name = dim.replace('_', ' ').title()
        st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 0.5rem; padding: 0.4rem 0; color: #4a5568; font-size: 0.85rem;">
            <span style="color: #667eea; font-size: 0.6rem;">●</span> {dim_name}
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("""
    <div>
        <h4 style="color: #2d3748; font-weight: 600; font-size: 1rem;">📚 Categories</h4>
    """, unsafe_allow_html=True)
    
    categories = [
        "🎬 Video Generation", "✍️ Text Generation", "🎨 Image Generation",
        "🎵 Audio Generation", "💻 Code Generation", "🎯 Design", "📊 Research"
    ]
    for cat in categories:
        st.markdown(f"""
        <div style="padding: 0.3rem 0; color: #4a5568; font-size: 0.85rem;">
            {cat}
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("""
    <div style="background: rgba(102,126,234,0.04); padding: 1rem; border-radius: 14px;">
        <p style="color: #4a5568; font-size: 0.8rem; margin: 0; text-align: center;">
            🧠 Powered by Advanced AI<br>
            <span style="color: #a0aec0; font-size: 0.7rem;">100% Free • Real Tools • Instant Results</span>
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================
st.markdown("""
<div class="footer">
    🧠 Powered by Advanced AI • All recommendations are from real, existing tools • 100% Free
</div>
""", unsafe_allow_html=True)