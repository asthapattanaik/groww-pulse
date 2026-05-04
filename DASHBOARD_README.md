# Groww Pulse Dashboard

An interactive Streamlit dashboard for real-time app review analytics.

## Features

### 🎨 Design
- **Dark Mode Theme**: Inspired by Groww app with #0f0f0f background
- **Brand Colors**: Groww green (#00d09c) accents throughout
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Smooth Animations**: Hover effects and transitions

### 📊 Dashboard Components

#### 1. Action Buttons (Top)
- **🚀 Run Pipeline**: Executes the full analysis pipeline (ingest → cluster → summarize → render)
- **📥 Download All Reviews CSV**: Downloads all reviews in CSV format
- **✉️ Generate Drafts**: Creates Google Doc and Gmail drafts

#### 2. Stats Bar
- **Total Reviews**: Count of all reviews in database
- **Weeks Analyzed**: Number of weeks covered
- **Active Themes**: Total themes identified

#### 3. Theme Breakdown
- Cards showing each theme with:
  - Theme name
  - Sentiment badge (positive/negative/mixed)
  - Summary description
  - Review count

#### 4. Weekly Trend Graph
- Interactive line chart showing review volume over time
- Groww green color scheme
- Hover tooltips for detailed data

#### 5. Week-wise History Table
- Table with columns:
  - Week (ISO format)
  - From Date (dd/mm/yyyy)
  - To Date (dd/mm/yyyy)
  - Top Issue
  - Review Count
- Individual CSV download buttons for each week

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements-dashboard.txt
```

Or install individually:
```bash
pip install streamlit pandas plotly
```

### 2. Run Locally

```bash
streamlit run dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`

## Deployment to Streamlit Cloud

### Option 1: Deploy from GitHub

1. **Push your code to GitHub**:
   ```bash
   git add dashboard.py requirements-dashboard.txt
   git commit -m "Add Groww Pulse dashboard"
   git push origin main
   ```

2. **Go to Streamlit Cloud**:
   - Visit https://share.streamlit.io/
   - Sign in with GitHub
   - Click "New app"

3. **Configure deployment**:
   - Repository: Select your repository
   - Branch: `main`
   - Main file path: `dashboard.py`
   - Python version: 3.11

4. **Advanced settings**:
   - Add `requirements-dashboard.txt` as requirements file
   - Set any environment variables if needed

5. **Deploy**: Click "Deploy!"

### Option 2: Deploy via Streamlit CLI

```bash
# Install Streamlit CLI
pip install streamlit

# Login to Streamlit Cloud
streamlit login

# Deploy
streamlit deploy dashboard.py
```

## Configuration

### Database Path
The dashboard expects the database at `data/app_reviews.db`. If your database is elsewhere, update line 195 in `dashboard.py`:

```python
return sqlite3.connect('path/to/your/database.db', check_same_thread=False)
```

### Summary Files
The dashboard reads theme data from `data/summaries/*.json`. Ensure your summary files are in this location.

## Usage

### Running the Pipeline
1. Click **"🚀 Run Pipeline"** button
2. Wait for the pipeline to complete (may take several minutes)
3. Dashboard will automatically refresh with new data

### Downloading Reviews
- **All Reviews**: Click "📥 Download All Reviews CSV" to get all reviews
- **Week-wise**: Scroll to the history table and click individual week download buttons

### Generating Drafts
1. Ensure pipeline has been run at least once
2. Click **"✉️ Generate Drafts"** button
3. Check your Google Doc and Gmail for the generated content

## Customization

### Colors
To change the color scheme, edit the CSS in `dashboard.py` (lines 30-200):

```python
# Primary background
background-color: #0f0f0f;

# Accent color (Groww green)
color: #00d09c;

# Card background
background-color: #1a1a2e;
```

### Logo
To add a custom logo, replace line 467:
```python
st.markdown("# 📊")  # Replace with st.image("path/to/logo.png")
```

### Metrics
To add more metrics, edit the `load_stats()` function (lines 198-230).

## Troubleshooting

### Database Connection Error
**Error**: `sqlite3.OperationalError: unable to open database file`

**Solution**: Ensure `data/app_reviews.db` exists and has proper permissions.

### No Data Showing
**Error**: Dashboard shows "No data available"

**Solution**: 
1. Run the pipeline first: `python -m agent ingest groww --weeks 10`
2. Then run clustering: `python -m agent cluster <run_id>`
3. Then summarize: `python -m agent summarize <run_id>`

### Import Errors
**Error**: `ModuleNotFoundError: No module named 'streamlit'`

**Solution**: Install dependencies:
```bash
pip install -r requirements-dashboard.txt
```

### Streamlit Cloud Deployment Issues
**Error**: App fails to deploy

**Solution**:
1. Ensure `requirements-dashboard.txt` is in the repository root
2. Check Python version compatibility (use 3.11)
3. Verify all file paths are relative, not absolute

## Performance

### Caching
The dashboard uses Streamlit's caching to improve performance:
- `@st.cache_resource`: Database connection (persistent)
- `@st.cache_data(ttl=60)`: Data queries (60-second cache)

To clear cache manually, click the menu (☰) → "Clear cache"

### Large Datasets
For datasets with >10,000 reviews:
1. Consider adding pagination to the history table
2. Limit the trend graph to recent weeks
3. Use database indexes for faster queries

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the main project documentation
3. Check Streamlit documentation: https://docs.streamlit.io/

## License

Same as the main project license.
