# 🚀 Groww Pulse Dashboard - Quick Start

## 1️⃣ Install Dependencies (One-time)

```bash
pip install streamlit pandas plotly
```

## 2️⃣ Run Dashboard

### Windows:
```bash
run_dashboard.bat
```

### Mac/Linux:
```bash
chmod +x run_dashboard.sh
./run_dashboard.sh
```

### Or directly:
```bash
streamlit run dashboard.py
```

## 3️⃣ Open Browser

The dashboard will automatically open at:
```
http://localhost:8501
```

## 4️⃣ Use the Dashboard

### Run Pipeline
1. Click **"🚀 Run Pipeline"** button
2. Wait for completion (3-5 minutes)
3. Dashboard refreshes automatically

### Download Reviews
- Click **"📥 Download All Reviews CSV"** for all reviews
- Or scroll down and click individual week buttons

### Generate Drafts
1. Click **"✉️ Generate Drafts"** button
2. Check your Gmail and Google Docs

## 5️⃣ Deploy to Streamlit Cloud (Optional)

```bash
# 1. Push to GitHub
git add dashboard.py requirements-dashboard.txt .streamlit/
git commit -m "Add dashboard"
git push

# 2. Go to https://share.streamlit.io/
# 3. Click "New app" and select your repo
# 4. Set main file: dashboard.py
# 5. Click "Deploy!"
```

## 🎨 What You'll See

- **📊 Stats Bar**: Total reviews, weeks analyzed, active themes
- **🎯 Theme Cards**: Beautiful cards showing each theme with sentiment
- **📈 Trend Graph**: Interactive chart of weekly review volume
- **📋 History Table**: Week-by-week breakdown with download buttons

## 🆘 Troubleshooting

### Dashboard won't start?
```bash
pip install --upgrade streamlit pandas plotly
```

### No data showing?
Run the pipeline first:
```bash
python -m agent ingest groww --weeks 10
```

### Port already in use?
```bash
streamlit run dashboard.py --server.port 8502
```

## 📚 More Help

- Full docs: `DASHBOARD_README.md`
- Deployment guide: `deploy_dashboard.md`
- Complete summary: `DASHBOARD_SUMMARY.md`

---

**That's it! Enjoy your Groww Pulse Dashboard! 🎉**
