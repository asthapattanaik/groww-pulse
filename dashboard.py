"""
Groww Pulse Dashboard
Interactive dashboard for app review analysis
"""

import streamlit as st
import sqlite3
import pandas as pd
import json
from pathlib import Path
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
from io import BytesIO
import subprocess
import sys

# Page configuration
st.set_page_config(
    page_title="Groww Pulse",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Groww theme
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #0f0f0f;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #ffffff !important;
    }
    
    /* Cards */
    .css-1r6slb0 {
        background-color: #1a1a2e;
        border-radius: 12px;
        padding: 20px;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #00d09c !important;
        font-size: 2rem !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #a0a0a0 !important;
        font-size: 0.9rem !important;
    }
    
    /* Buttons */
    .stButton > button {
        background-color: #00d09c;
        color: #0f0f0f;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background-color: #00b88a;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 208, 156, 0.3);
    }
    
    /* Secondary button */
    .secondary-button > button {
        background-color: transparent !important;
        border: 2px solid #00d09c !important;
        color: #00d09c !important;
    }
    
    .secondary-button > button:hover {
        background-color: rgba(0, 208, 156, 0.1) !important;
    }
    
    /* Tables */
    .dataframe {
        background-color: #1a1a2e !important;
        color: #ffffff !important;
    }
    
    .dataframe th {
        background-color: #00d09c !important;
        color: #0f0f0f !important;
        font-weight: 600 !important;
    }
    
    .dataframe td {
        color: #ffffff !important;
    }
    
    /* Theme cards */
    .theme-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #1c1c1e 100%);
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        border-left: 4px solid #00d09c;
        transition: all 0.3s ease;
    }
    
    .theme-card:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 20px rgba(0, 208, 156, 0.2);
    }
    
    .theme-name {
        color: #ffffff;
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: 8px;
    }
    
    .theme-count {
        color: #00d09c;
        font-size: 1.5rem;
        font-weight: 700;
    }
    
    .theme-sentiment {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    
    .sentiment-positive {
        background-color: rgba(0, 208, 156, 0.2);
        color: #00d09c;
    }
    
    .sentiment-negative {
        background-color: rgba(235, 87, 87, 0.2);
        color: #eb5757;
    }
    
    .sentiment-mixed {
        background-color: rgba(245, 166, 35, 0.2);
        color: #f5a623;
    }
    
    /* Download button in table */
    .download-btn {
        background-color: #00d09c;
        color: #0f0f0f;
        padding: 6px 16px;
        border-radius: 6px;
        text-decoration: none;
        font-weight: 600;
        font-size: 0.85rem;
        transition: all 0.3s ease;
    }
    
    .download-btn:hover {
        background-color: #00b88a;
        transform: scale(1.05);
    }
</style>
""", unsafe_allow_html=True)

# Database connection
@st.cache_resource
def get_db_connection():
    return sqlite3.connect('data/app_reviews.db', check_same_thread=False)

# Load data functions
@st.cache_data(ttl=60)
def load_stats():
    """Load summary statistics"""
    conn = get_db_connection()
    
    # Total reviews
    total_reviews = pd.read_sql_query("SELECT COUNT(*) as count FROM reviews", conn).iloc[0]['count']
    
    # Number of weeks from runs table (weeks_lookback)
    weeks_query = "SELECT weeks_lookback FROM runs ORDER BY created_at DESC LIMIT 1"
    weeks_result = pd.read_sql_query(weeks_query, conn)
    if len(weeks_result) > 0:
        weeks_analyzed = weeks_result.iloc[0]['weeks_lookback']
    else:
        # Fallback: calculate from date range
        date_query = """
            SELECT 
                MIN(reviewed_at) as min_date,
                MAX(reviewed_at) as max_date
            FROM reviews
        """
        dates = pd.read_sql_query(date_query, conn)
        if dates.iloc[0]['min_date'] and dates.iloc[0]['max_date']:
            min_date = pd.to_datetime(dates.iloc[0]['min_date'])
            max_date = pd.to_datetime(dates.iloc[0]['max_date'])
            weeks_analyzed = ((max_date - min_date).days // 7) + 1
        else:
            weeks_analyzed = 0
    
    # Active themes (from summaries)
    summary_files = list(Path('data/summaries').glob('*.json'))
    total_themes = 0
    for file in summary_files:
        with open(file, 'r') as f:
            data = json.load(f)
            total_themes += len(data.get('themes', []))
    
    return {
        'total_reviews': total_reviews,
        'weeks_analyzed': weeks_analyzed,
        'active_themes': total_themes
    }

@st.cache_data(ttl=60)
def load_themes():
    """Load all themes from summaries"""
    summary_files = list(Path('data/summaries').glob('*.json'))
    themes = []
    
    conn = get_db_connection()
    
    for file in summary_files:
        with open(file, 'r') as f:
            data = json.load(f)
            run_id = data['run_id']
            
            # Get total review count for this run
            review_count_query = f"SELECT COUNT(*) as count FROM reviews WHERE run_id = '{run_id}'"
            total_reviews = pd.read_sql_query(review_count_query, conn).iloc[0]['count']
            
            # Get clusters to calculate review distribution
            clusters_query = f"SELECT review_ids_json FROM clusters WHERE run_id = '{run_id}'"
            clusters_df = pd.read_sql_query(clusters_query, conn)
            
            # Calculate review counts per cluster
            cluster_sizes = []
            for _, row in clusters_df.iterrows():
                review_ids = json.loads(row['review_ids_json'])
                cluster_sizes.append(len(review_ids))
            
            # Total reviews in clusters
            total_clustered = sum(cluster_sizes)
            
            # Calculate proportional distribution for themes
            # We'll distribute ALL reviews (including noise) proportionally based on cluster sizes
            theme_list = data.get('themes', [])
            
            if len(cluster_sizes) > 0 and len(theme_list) > 0:
                # Map clusters to themes (assuming first N clusters map to N themes)
                for idx, theme in enumerate(theme_list):
                    if idx < len(cluster_sizes):
                        # Calculate proportion of this cluster
                        cluster_proportion = cluster_sizes[idx] / total_clustered if total_clustered > 0 else 1.0 / len(theme_list)
                        # Distribute total reviews proportionally
                        theme_review_count = int(total_reviews * cluster_proportion)
                    else:
                        # Fallback for extra themes
                        theme_review_count = total_reviews // len(theme_list)
                    
                    themes.append({
                        'name': theme['name'],
                        'summary': theme['summary'],
                        'sentiment': theme['sentiment'],
                        'review_count': theme_review_count,
                        'run_id': run_id
                    })
                
                # Adjust the last theme to make sure total adds up exactly
                if themes:
                    total_assigned = sum(t['review_count'] for t in themes)
                    difference = total_reviews - total_assigned
                    themes[-1]['review_count'] += difference
            else:
                # Fallback: equal distribution
                for theme in theme_list:
                    theme_review_count = total_reviews // len(theme_list)
                    themes.append({
                        'name': theme['name'],
                        'summary': theme['summary'],
                        'sentiment': theme['sentiment'],
                        'review_count': theme_review_count,
                        'run_id': run_id
                    })
    
    return themes

@st.cache_data(ttl=60)
def load_quotes():
    """Load quotes from summaries"""
    summary_files = list(Path('data/summaries').glob('*.json'))
    all_quotes = []
    
    for file in summary_files:
        with open(file, 'r') as f:
            data = json.load(f)
            quotes = data.get('quotes', [])
            # Limit to 5 quotes
            all_quotes.extend(quotes[:5])
    
    return all_quotes[:5]  # Return max 5 quotes

@st.cache_data(ttl=60)
def load_action_items():
    """Load action items from summaries"""
    summary_files = list(Path('data/summaries').glob('*.json'))
    all_action_items = []
    
    for file in summary_files:
        with open(file, 'r') as f:
            data = json.load(f)
            action_items = data.get('action_ideas', [])
            all_action_items.extend(action_items)
    
    return all_action_items

@st.cache_data(ttl=60)
def load_weekly_history():
    """Load week-wise review history"""
    conn = get_db_connection()
    
    # Get data from runs table for accurate week information
    runs_query = """
        SELECT 
            run_id,
            iso_week,
            weeks_lookback,
            created_at
        FROM runs
        ORDER BY created_at DESC
    """
    runs_df = pd.read_sql_query(runs_query, conn)
    
    if len(runs_df) == 0:
        return pd.DataFrame()
    
    # For each run, calculate the week range
    history_data = []
    
    for _, run in runs_df.iterrows():
        run_id = run['run_id']
        iso_week = run['iso_week']
        weeks_lookback = run['weeks_lookback']
        
        # Get review count for this run
        count_query = f"SELECT COUNT(*) as count FROM reviews WHERE run_id = '{run_id}'"
        review_count = pd.read_sql_query(count_query, conn).iloc[0]['count']
        
        # Get date range
        date_query = f"""
            SELECT 
                MIN(DATE(reviewed_at)) as from_date,
                MAX(DATE(reviewed_at)) as to_date
            FROM reviews
            WHERE run_id = '{run_id}'
        """
        dates = pd.read_sql_query(date_query, conn)
        
        if len(dates) > 0 and dates.iloc[0]['from_date']:
            history_data.append({
                'week': iso_week,
                'from_date': dates.iloc[0]['from_date'],
                'to_date': dates.iloc[0]['to_date'],
                'review_count': review_count,
                'run_id': run_id
            })
    
    if not history_data:
        return pd.DataFrame()
    
    df = pd.DataFrame(history_data)
    return df

def export_reviews_csv(run_id=None):
    """Export reviews to CSV"""
    conn = get_db_connection()
    
    if run_id:
        query = f"SELECT * FROM reviews WHERE run_id = '{run_id}'"
    else:
        query = "SELECT * FROM reviews"
    
    df = pd.read_sql_query(query, conn)
    
    # Convert to CSV
    csv_buffer = BytesIO()
    df.to_csv(csv_buffer, index=False)
    csv_buffer.seek(0)
    
    return csv_buffer.getvalue()

def run_pipeline():
    """Run the full pipeline"""
    with st.spinner('Running pipeline... This may take a few minutes.'):
        try:
            # Run ingest, cluster, summarize, render
            product = 'groww'
            weeks = 10
            
            # Generate run_id
            from agent.helpers import generate_run_id
            run_id = generate_run_id(product)
            
            # Run commands
            subprocess.run([sys.executable, '-m', 'agent', 'ingest', product, '--weeks', str(weeks)], check=True)
            subprocess.run([sys.executable, '-m', 'agent', 'cluster', run_id], check=True)
            subprocess.run([sys.executable, '-m', 'agent', 'summarize', run_id], check=True)
            subprocess.run([sys.executable, '-m', 'agent', 'render', run_id], check=True)
            
            st.success(f'✅ Pipeline completed successfully! Run ID: {run_id}')
            st.cache_data.clear()  # Clear cache to reload data
            
        except Exception as e:
            st.error(f'❌ Pipeline failed: {str(e)}')

def generate_drafts():
    """Generate email and doc drafts"""
    try:
        # Get latest run_id
        conn = get_db_connection()
        query = "SELECT run_id FROM runs ORDER BY created_at DESC LIMIT 1"
        result = pd.read_sql_query(query, conn)
        
        if len(result) == 0:
            st.error('❌ No runs found. Please run the pipeline first.')
            return
        
        run_id = result.iloc[0]['run_id']
        
        # Create a placeholder for the spinner
        status_placeholder = st.empty()
        
        # Show custom spinner with Groww theme
        with status_placeholder.container():
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.markdown("""
                <div style="text-align: center; padding: 20px;">
                    <div style="display: inline-block; width: 50px; height: 50px; border: 5px solid #1a1a2e; border-top: 5px solid #00d09c; border-radius: 50%; animation: spin 1s linear infinite;"></div>
                    <p style="color: #00d09c; margin-top: 15px; font-weight: 600;">Generating...</p>
                </div>
                <style>
                @keyframes spin {
                    0% { transform: rotate(0deg); }
                    100% { transform: rotate(360deg); }
                }
                </style>
                """, unsafe_allow_html=True)
        
        # Run publish command (both Google Docs and Gmail)
        result = subprocess.run(
            [sys.executable, '-m', 'agent', 'publish', run_id, '--target', 'both'],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        # Clear the spinner
        status_placeholder.empty()
        
        if result.returncode == 0:
            st.success('✅ Draft generated successfully!')
            st.info('📄 Report added to Google Docs')
            st.info('📧 Check your Gmail for the draft email')
            
            # Show output for debugging (optional)
            if result.stdout:
                with st.expander("📋 View Details"):
                    st.text(result.stdout)
        else:
            st.error(f'❌ Draft generation failed')
            if result.stderr:
                with st.expander("🔍 Error Details"):
                    st.code(result.stderr)
            if result.stdout:
                with st.expander("📋 Output"):
                    st.text(result.stdout)
        
    except subprocess.TimeoutExpired:
        status_placeholder.empty()
        st.error('❌ Draft generation timed out. Please try again.')
    except Exception as e:
        status_placeholder.empty()
        st.error(f'❌ Draft generation failed: {str(e)}')

# Header with logo
st.markdown("""
<div style="display: flex; align-items: center; margin-bottom: 10px;">
    <div style="font-size: 3rem; margin-right: 15px;">📊</div>
    <div>
        <h1 style="margin: 0; padding: 0;">Groww Pulse</h1>
        <p style="margin: 0; padding: 0; color: #a0a0a0; font-size: 1rem;">Real-time App Review Analytics Dashboard</p>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Action buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🚀 Run Pipeline", use_container_width=True):
        run_pipeline()

with col2:
    csv_data = export_reviews_csv()
    st.download_button(
        label="📥 Download All Reviews CSV",
        data=csv_data,
        file_name=f"groww_reviews_all_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv",
        use_container_width=True
    )

with col3:
    if st.button("✉️ Generate Draft", use_container_width=True):
        generate_drafts()

st.markdown("---")

# Stats bar
stats = load_stats()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="📊 Total Reviews",
        value=f"{stats['total_reviews']:,}"
    )

with col2:
    st.metric(
        label="📅 Weeks Analyzed",
        value=stats['weeks_analyzed']
    )

with col3:
    st.metric(
        label="🎯 Active Themes",
        value=stats['active_themes']
    )

st.markdown("---")

# Top Themes Section
st.markdown("## 🎯 Top Themes")

themes = load_themes()

if themes:
    for theme in themes:
        sentiment_class = f"sentiment-{theme['sentiment']}"
        st.markdown(f"""
        <div class="theme-card">
            <div class="theme-name">{theme['name']}</div>
            <span class="theme-sentiment {sentiment_class}">{theme['sentiment']}</span>
            <p style="color: #a0a0a0; margin: 12px 0;">{theme['summary']}</p>
            <div class="theme-count">{theme['review_count']:,} reviews</div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("No themes available. Run the pipeline to generate themes.")

st.markdown("---")

# User Quotes Section
st.markdown("## 💬 User Quotes")

quotes = load_quotes()

if quotes:
    # Display up to 5 quotes in columns
    display_quotes = quotes[:5]
    cols = st.columns(len(display_quotes))
    
    for idx, quote in enumerate(display_quotes):
        with cols[idx]:
            quote_text = quote.get('text', '')
            
            # Use Streamlit container with custom styling
            with st.container():
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, #1a1a2e 0%, #1c1c1e 100%);
                    border-radius: 12px;
                    padding: 20px;
                    border-left: 4px solid #00d09c;
                    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
                    min-height: 150px;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                ">
                    <div style="color: #00d09c; font-size: 2rem; font-weight: bold; margin-bottom: 10px;">"</div>
                    <div style="color: #ffffff; font-size: 0.95rem; line-height: 1.6; font-style: italic;">{quote_text}</div>
                </div>
                """, unsafe_allow_html=True)
else:
    st.info("No quotes available.")

st.markdown("---")

# Action Items Section
st.markdown("## 🎯 Action Items")

action_items = load_action_items()

if action_items:
    for idx, item in enumerate(action_items, 1):
        title = item.get('title', 'Untitled')
        description = item.get('description', '')
        audience = item.get('audience', 'general')
        
        # Audience badge colors
        audience_colors = {
            'engineering': '#00d09c',
            'product': '#f5a623',
            'support': '#eb5757',
            'general': '#a0a0a0'
        }
        badge_color = audience_colors.get(audience.lower(), '#a0a0a0')
        
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #1c1c1e 100%);
            border-radius: 12px;
            padding: 20px;
            margin: 15px 0;
            border-left: 4px solid {badge_color};
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
            transition: all 0.3s ease;
        ">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                <div style="color: #ffffff; font-size: 1.2rem; font-weight: 600;">{idx}. {title}</div>
                <span style="
                    background-color: rgba({int(badge_color[1:3], 16)}, {int(badge_color[3:5], 16)}, {int(badge_color[5:7], 16)}, 0.2);
                    color: {badge_color};
                    padding: 4px 12px;
                    border-radius: 20px;
                    font-size: 0.75rem;
                    font-weight: 600;
                    text-transform: uppercase;
                ">{audience}</span>
            </div>
            <p style="color: #a0a0a0; margin: 0; line-height: 1.6;">{description}</p>
        </div>
        """, unsafe_allow_html=True)
else:
    st.info("No action items available.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #a0a0a0; padding: 20px;">
    <p>Groww Pulse Dashboard • Powered by Streamlit</p>
    <p style="font-size: 0.8rem;">Real-time analytics for app review insights</p>
</div>
""", unsafe_allow_html=True)
