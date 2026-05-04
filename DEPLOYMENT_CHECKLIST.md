# Streamlit Deployment Checklist ✅

## Pre-Deployment

- [ ] Code is working locally (`python -m streamlit run dashboard.py`)
- [ ] All dependencies are in `requirements.txt`
- [ ] `.env` file is in `.gitignore` (DO NOT COMMIT SECRETS!)
- [ ] Database file exists: `data/app_reviews.db`
- [ ] `.streamlit/config.toml` is configured

## GitHub Setup

- [ ] Create GitHub repository
- [ ] Initialize git: `git init`
- [ ] Add files: `git add .`
- [ ] Commit: `git commit -m "Initial commit"`
- [ ] Add remote: `git remote add origin <YOUR_REPO_URL>`
- [ ] Push: `git push -u origin main`

## Streamlit Cloud Setup

- [ ] Sign up at https://streamlit.io/cloud
- [ ] Connect GitHub account
- [ ] Click "New app"
- [ ] Select repository
- [ ] Set main file: `dashboard.py`
- [ ] Configure secrets (see below)
- [ ] Click "Deploy!"

## Secrets Configuration

Add these in Streamlit Cloud → App Settings → Secrets:

```toml
MCP_SERVER_URL = "https://google-docs-gmail-mcp-server-woi9.onrender.com"
PULSE_EMAIL_TO = "test.task07@gmail.com"
PULSE_EMAIL_FROM = "asthapattnaik01@gmail.com"
PULSE_GDOC_ID = "1PbXO8cnCsY-q347z1C__8WxiT6zI-BLxOiWvAeJMt4s"
PULSE_DB_PATH = "data/app_reviews.db"
CONFIRM_SEND = "false"
STREAMLIT_CLOUD = "true"
```

## Post-Deployment

- [ ] App is live and accessible
- [ ] Dashboard loads without errors
- [ ] Stats display correctly
- [ ] Themes section shows data
- [ ] Quotes section displays
- [ ] Action items appear
- [ ] Download CSV button works
- [ ] Test all functionality

## Optional Enhancements

- [ ] Add custom domain
- [ ] Set up monitoring
- [ ] Configure auto-updates from GitHub
- [ ] Add authentication (if needed)
- [ ] Set up error tracking

## Troubleshooting

If deployment fails:

1. **Check logs**: Streamlit Cloud → Manage app → Logs
2. **Verify secrets**: Ensure all required secrets are set
3. **Check requirements**: Make sure all dependencies are listed
4. **Database issues**: Commit `data/app_reviews.db` to GitHub
5. **Restart app**: Click "Reboot app" in settings

## Quick Commands

```bash
# Test locally
python -m streamlit run dashboard.py

# Check for errors
python -m py_compile dashboard.py

# Update requirements
pip freeze > requirements.txt

# Push updates
git add .
git commit -m "Update dashboard"
git push
```

## Your App URL

After deployment, your app will be available at:
```
https://YOUR_APP_NAME.streamlit.app
```

## Support

- 📚 Docs: https://docs.streamlit.io
- 💬 Forum: https://discuss.streamlit.io
- 🐛 Issues: https://github.com/streamlit/streamlit/issues

---

**Status**: Ready to deploy! 🚀
