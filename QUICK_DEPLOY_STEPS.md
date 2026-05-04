# Quick Deploy to Streamlit Cloud - Step by Step

## ⚡ Fast Track (10 minutes)

### Step 1: Push to GitHub (5 minutes)

```bash
# 1. Initialize git (if not done)
git init

# 2. Add all files
git add .

# 3. Commit
git commit -m "Groww Pulse Dashboard - Ready for deployment"

# 4. Create a new repository on GitHub
# Go to: https://github.com/new
# Name it: groww-pulse-dashboard
# Don't initialize with README (we already have code)
# Click "Create repository"

# 5. Add remote and push
git remote add origin https://github.com/YOUR_USERNAME/groww-pulse-dashboard.git
git branch -M main
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

### Step 2: Deploy on Streamlit Cloud (5 minutes)

1. **Go to Streamlit Cloud**
   - Visit: https://share.streamlit.io/
   - Click "Sign in" (top right)
   - Sign in with your GitHub account

2. **Create New App**
   - Click "New app" button
   - Repository: Select `groww-pulse-dashboard`
   - Branch: `main`
   - Main file path: `dashboard.py`
   - Click "Advanced settings..."

3. **Add Secrets** (IMPORTANT!)
   Copy and paste this into the Secrets box:

```toml
MCP_SERVER_URL = "https://google-docs-gmail-mcp-server-woi9.onrender.com"
PULSE_EMAIL_TO = "test.task07@gmail.com"
PULSE_EMAIL_FROM = "asthapattnaik01@gmail.com"
PULSE_GDOC_ID = "1PbXO8cnCsY-q347z1C__8WxiT6zI-BLxOiWvAeJMt4s"
PULSE_DB_PATH = "data/app_reviews.db"
CONFIRM_SEND = "false"
```

4. **Deploy!**
   - Click "Deploy!"
   - Wait 2-3 minutes
   - Your app will be live! 🎉

### Step 3: Get Your URL

Your dashboard will be available at:
```
https://groww-pulse-dashboard-YOUR_USERNAME.streamlit.app
```

## 🚨 Important Notes

### Database Consideration

Streamlit Cloud has **ephemeral storage** - the database resets on every deployment.

**Quick Fix**: Commit your database to GitHub so it's included:

```bash
# Make sure database is tracked
git add data/app_reviews.db
git commit -m "Add database for deployment"
git push
```

This makes your dashboard **read-only** in production (which is fine for a demo).

### If You Want Full Functionality

To enable "Run Pipeline" in production, you'd need:
1. A persistent database (PostgreSQL, MySQL)
2. Or use Streamlit's file storage
3. Or rebuild database on each run (slow)

For a demo/portfolio project, read-only is perfect!

## 📱 Share Your Dashboard

Once deployed, share the URL:
- On LinkedIn
- In your portfolio
- With potential employers
- In your resume

## 🔄 Update Your Dashboard

To update after deployment:

```bash
# Make changes to your code
git add .
git commit -m "Update dashboard"
git push
```

Streamlit Cloud will automatically redeploy! (takes 2-3 minutes)

## ✅ Checklist

- [ ] Code pushed to GitHub
- [ ] Streamlit Cloud account created
- [ ] App deployed
- [ ] Secrets configured
- [ ] Database committed to GitHub
- [ ] Dashboard is live and working
- [ ] URL shared on LinkedIn

## 🆘 Need Help?

If you get stuck:
1. Check the logs in Streamlit Cloud (Manage app → Logs)
2. Verify secrets are correct
3. Make sure `requirements.txt` is in your repo
4. Ensure `data/app_reviews.db` is committed

## 🎯 Your Next Steps

1. Push to GitHub (use commands above)
2. Go to https://share.streamlit.io/
3. Click "New app"
4. Select your repo
5. Add secrets
6. Deploy!

**That's it! Your dashboard will be live in 10 minutes!** 🚀
