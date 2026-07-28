import streamlit as st
import plotly.graph_objects as go

def create_score_chart(scores, tool_name):
    """Create radar chart for scores"""
    dims = list(scores.keys())
    values = list(scores.values())
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=[d.replace('_', ' ').title() for d in dims],
        fill='toself',
        name=tool_name
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            )
        ),
        showlegend=True,
        height=300,
        margin=dict(l=80, r=80, t=20, b=20)
    )
    
    return fig

def display_tool_card(tool, show_url=True):
    """Display a tool card"""
    st.markdown(f"""
    **{tool.get('name', 'Unknown')}**
    - Category: {tool.get('category', 'General')}
    - Score: {tool.get('average_score', 0):.1f}/10
    - Pricing: {tool.get('pricing', 'Unknown')}
    """)
    
    if show_url and tool.get('url'):
        st.link_button("Visit Website", tool.get('url'), use_container_width=True)

def show_scores_table(tools):
    """Show scores in a table"""
    data = []
    for tool in tools[:5]:
        row = {
            "Tool": tool.get('name', 'Unknown'),
            "Category": tool.get('category', 'General'),
            "Score": f"{tool.get('average_score', 0):.1f}/10",
            "Pricing": tool.get('pricing', 'Unknown')
        }
        data.append(row)
    
    st.dataframe(data, use_container_width=True)