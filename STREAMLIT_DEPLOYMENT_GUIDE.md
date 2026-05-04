# Streamlit Cloud Deployment Guide - Groww Pulse Dashboard

## Prerequisites

1. **GitHub Account**: You need a GitHub account to deploy on Streamlit Cloud
2. **Git Repository**: Your code should be in a GitHub repository
3. **Streamlit Cloud Account**: Sign up at https://streamlit.io/cloud

## Step 1: Prepare Your Repository

### 1.1 Create requirements.txt

Create a file named `requirements.txt` in your project root with all dependencies:

```txt
streamlit==1.56.0
pandas==3.0.2
plotly==6.7.0
python-dotenv==1.0.0
```

### 1.2 Create .streamlit/config.toml (Already exists)

Your `.streamlit/config.toml` is already configured correctly.

### 1.3 Update .gitignore

Make sure your `.gitignore` includes:

```
.env
*.db
__pycache__/
*.pyc
.pytest_cache/
data/embedding_cache/
*.log
```

**IMPORTANT**: Do NOT commit `.env` file with sensitive credentials!

### 1.4 Create secrets for Streamlit Cloud

Streamlit Cloud uses secrets instead of `.env` files. You'll configure these in the Streamlit Cloud dashboard.

## Step 2: Push Code to GitHub

If you haven't already:

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Groww Pulse Dashboard"

# Add remote (replace with your GitHub repo URL)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git push -u origin main
```

## Step 3: Deploy on Streamlit Cloud

### 3.1 Sign Up / Log In

1. Go to https://streamlit.io/cloud
2. Click "Sign up" or "Log in"
3. Sign in with your GitHub account

### 3.2 Create New App

1. Click "New app" button
2. Select your repository from the dropdown
3. Choose the branch (usually `main`)
4. Set the main file path: `dashboard.py`
5. Click "Advanced settings" (optional but recommended)

### 3.3 Configure Advanced Settings

**Python version**: 3.11 (or your current version)

**Secrets**: Add your environment variables here (these replace the `.env` file):

```toml
# MCP Server Configuration
MCP_SERVER_URL = "https://google-docs-gmail-mcp-server-woi9.onrender.com"

# Email Configuration
PULSE_EMAIL_TO = "test.task07@gmail.com"
PULSE_EMAIL_FROM = "asthapattnaik01@gmail.com"
PULSE_EMAIL_CC = ""

# Google Docs Configuration
PULSE_GDOC_ID = "1PbXO8cnCsY-q347z1C__8WxiT6zI-BLxOiWvAeJMt4s"

# Database Path (Streamlit Cloud specific)
PULSE_DB_PATH = "data/app_reviews.db"

# Other settings
CONFIRM_SEND = "false"
```

### 3.4 Deploy

1. Click "Deploy!"
2. Wait for deployment (usually 2-5 minutes)
3. Your app will be live at: `https://YOUR_APP_NAME.streamlit.app`

## Step 4: Post-Deployment Configuration

### 4.1 Database Considerations

**IMPORTANT**: Streamlit Cloud has ephemeral storage. Your SQLite database will be reset on every deployment or restart.

**Solutions**:

**Option 1: Use Persistent Storage (Recommended)**
- Use a cloud database (PostgreSQL, MySQL)
- Update `agent/storage.py` to use cloud database
- Store connection string in Streamlit secrets

**Option 2: Read-Only Mode**
- Pre-populate database and commit to GitHub
- Dashboard works in read-only mode
- No "Run Pipeline" functionality

**Option 3: External Database Service**
- Use Supabase, PlanetScale, or similar
- Free tier available
- Update connection in secrets

### 4.2 File Upload (Alternative)

If you want to keep SQLite, you can:
1. Commit a pre-populated `data/app_reviews.db` to GitHub
2. Disable the "Run Pipeline" button in production
3. Update data by pushing new commits

## Step 5: Update Dashboard for Production

Create a production-ready version that handles missing data gracefully:

```python
# Add at the top of dashboard.py
import os

# Check if running on Streamlit Cloud
IS_PRODUCTION = os.getenv("STREAMLIT_CLOUD", "false").lower() == "true"

# Disable pipeline button in production
if IS_PRODUCTION:
    st.info("⚠️ Pipeline execution is disabled in production mode")
else:
    if st.button("🚀 Run Pipeline", use_container_width=True):
        run_pipeline()
```

Add to Streamlit secrets:
```toml
STREAMLIT_CLOUD = "true"
```

## Step 6: Custom Domain (Optional)

1. Go to your app settings on Streamlit Cloud
2. Click "Settings" → "General"
3. Add your custom domain
4. Follow DNS configuration instructions

## Step 7: Monitoring and Logs

- View logs: Click "Manage app" → "Logs"
- Monitor usage: Check analytics in Streamlit Cloud dashboard
- Restart app: Click "Reboot app" if needed

## Troubleshooting

### Issue: Database not found

**Solution**: 
- Commit `data/app_reviews.db` to GitHub
- Or use cloud database

### Issue: Import errors

**Solution**:
- Check `requirements.txt` has all dependencies
- Verify Python version compatibility

### Issue: Secrets not working

**Solution**:
- Double-check secrets format in Streamlit Cloud
- Use TOML format (not .env format)
- Restart app after updating secrets

### Issue: App crashes on startup

**Solution**:
- Check logs in Streamlit Cloud dashboard
- Verify all file paths are relative
- Ensure database file exists

## Alternative: Local Deployment

If you prefer to run locally and share via ngrok:

```bash
# Install ngrok
# Download from https://ngrok.com/download

# Run Streamlit
python -m streamlit run dashboard.py

# In another terminal, expose with ngrok
ngrok http 8501

# Share the ngrok URL (e.g., https://abc123.ngrok.io)
```

## Best Practices

1. **Version Control**: Always commit working code
2. **Secrets Management**: Never commit `.env` or credentials
3. **Error Handling**: Add try-catch blocks for production
4. **Loading States**: Show spinners for long operations
5. **Caching**: Use `@st.cache_data` for expensive operations
6. **Documentation**: Keep README updated with deployment steps

## Cost

- **Streamlit Cloud**: Free tier available
  - 1 private app
  - Unlimited public apps
  - 1 GB RAM
  - Community support

- **Paid Plans**: Starting at $20/month
  - More resources
  - Private apps
  - Custom domains
  - Priority support

## Next Steps

1. Push your code to GitHub
2. Sign up for Streamlit Cloud
3. Deploy your app
4. Configure secrets
5. Test all functionality
6. Share your dashboard URL!

## Support

- Streamlit Docs: https://docs.streamlit.io
- Community Forum: https://discuss.streamlit.io
- GitHub Issues: https://github.com/streamlit/streamlit/issues

---

**Your Dashboard URL will be**: `https://groww-pulse-YOUR_USERNAME.streamlit.app`

Good luck with your deployment! 🚀
