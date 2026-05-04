# Deploy Groww Pulse Dashboard to Streamlit Cloud

## Quick Deployment Steps

### 1. Prepare Your Repository

Ensure these files are in your repository:
- ✅ `dashboard.py` - Main dashboard file
- ✅ `requirements-dashboard.txt` - Dependencies
- ✅ `.streamlit/config.toml` - Streamlit configuration
- ✅ `data/app_reviews.db` - Database file
- ✅ `data/summaries/` - Summary JSON files

### 2. Push to GitHub

```bash
# Add files
git add dashboard.py requirements-dashboard.txt .streamlit/config.toml
git add data/app_reviews.db data/summaries/

# Commit
git commit -m "Add Groww Pulse dashboard"

# Push
git push origin main
```

### 3. Deploy to Streamlit Cloud

#### Option A: Via Web Interface

1. Go to https://share.streamlit.io/
2. Click **"New app"**
3. Select your repository
4. Set:
   - **Branch**: `main`
   - **Main file path**: `dashboard.py`
   - **App URL**: Choose a custom URL (e.g., `groww-pulse`)
5. Click **"Deploy!"**

#### Option B: Via CLI

```bash
# Install Streamlit
pip install streamlit

# Deploy
streamlit deploy dashboard.py
```

### 4. Configure Secrets (Optional)

If you need environment variables:

1. In Streamlit Cloud, go to your app settings
2. Click **"Secrets"**
3. Add your secrets in TOML format:

```toml
[database]
path = "data/app_reviews.db"

[email]
from = "your-email@gmail.com"
to = "recipient@gmail.com"
```

### 5. Access Your Dashboard

Your dashboard will be available at:
```
https://share.streamlit.io/[username]/[repo-name]/main/dashboard.py
```

Or your custom URL:
```
https://[your-custom-name].streamlit.app
```

## Important Notes

### Database File Size
- Streamlit Cloud has a 1GB limit per app
- If your database is large, consider:
  - Using a remote database (PostgreSQL, MySQL)
  - Storing only recent data
  - Using cloud storage (S3, GCS) for historical data

### Data Updates
- The dashboard reads from the database file in your repo
- To update data:
  1. Run pipeline locally
  2. Commit updated database
  3. Push to GitHub
  4. Streamlit will auto-redeploy

### Performance
- First load may be slow (cold start)
- Subsequent loads are faster (cached)
- Consider adding a loading spinner for better UX

## Alternative: Deploy to Other Platforms

### Heroku

1. Create `Procfile`:
```
web: streamlit run dashboard.py --server.port=$PORT --server.address=0.0.0.0
```

2. Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/
echo "[server]
headless = true
port = $PORT
enableCORS = false
" > ~/.streamlit/config.toml
```

3. Deploy:
```bash
heroku create groww-pulse
git push heroku main
```

### AWS EC2

1. Launch EC2 instance (Ubuntu)
2. Install dependencies:
```bash
sudo apt update
sudo apt install python3-pip
pip3 install -r requirements-dashboard.txt
```

3. Run dashboard:
```bash
streamlit run dashboard.py --server.port=8501 --server.address=0.0.0.0
```

4. Configure security group to allow port 8501

### Docker

1. Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements-dashboard.txt .
RUN pip install -r requirements-dashboard.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "dashboard.py"]
```

2. Build and run:
```bash
docker build -t groww-pulse .
docker run -p 8501:8501 groww-pulse
```

## Monitoring

### Streamlit Cloud Analytics
- View app usage in Streamlit Cloud dashboard
- Monitor errors and performance
- Check deployment logs

### Custom Analytics
Add to `dashboard.py`:
```python
import streamlit as st

# Track page views
if 'page_views' not in st.session_state:
    st.session_state.page_views = 0
st.session_state.page_views += 1
```

## Troubleshooting

### App Won't Start
- Check deployment logs in Streamlit Cloud
- Verify all dependencies are in `requirements-dashboard.txt`
- Ensure Python version compatibility

### Database Not Found
- Verify `data/app_reviews.db` is committed to repo
- Check file path in `dashboard.py`
- Ensure file is not in `.gitignore`

### Slow Performance
- Enable caching: `@st.cache_data`
- Reduce data queries
- Use database indexes
- Consider pagination for large datasets

## Security

### Protect Sensitive Data
- Don't commit API keys or credentials
- Use Streamlit secrets for sensitive config
- Add authentication if needed:

```python
import streamlit as st

def check_password():
    def password_entered():
        if st.session_state["password"] == st.secrets["password"]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.text_input("Password", type="password", on_change=password_entered, key="password")
        return False
    elif not st.session_state["password_correct"]:
        st.text_input("Password", type="password", on_change=password_entered, key="password")
        st.error("😕 Password incorrect")
        return False
    else:
        return True

if check_password():
    # Show dashboard
    st.write("Dashboard content here")
```

## Support

For deployment issues:
- Streamlit Community: https://discuss.streamlit.io/
- Streamlit Docs: https://docs.streamlit.io/
- GitHub Issues: Create an issue in your repository
