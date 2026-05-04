# Dashboard Fixes Applied

## Issues Fixed

### 1. ✅ Streamlit Command Not Found

**Problem**: `streamlit` command not recognized in PowerShell

**Solution**: Use Python module syntax instead
```bash
# Instead of:
streamlit run dashboard.py

# Use:
python -m streamlit run dashboard.py
```

**Files Updated**:
- `run_dashboard.bat` - Now uses `python -m streamlit run dashboard.py`

### 2. ✅ Weeks Analyzed Showing Wrong Number

**Problem**: Dashboard showed 2 weeks instead of 10 weeks

**Root Cause**: Calculation was based on date range (min to max date) instead of the `weeks_lookback` parameter from the runs table

**Solution**: Updated `load_stats()` function to:
1. First try to get `weeks_lookback` from the `runs` table
2. Fallback to date range calculation if no runs exist

**Files Updated**:
- `dashboard.py` - Updated `load_stats()` function (lines 198-235)

**Code Change**:
```python
# Now reads from runs table
weeks_query = "SELECT weeks_lookback FROM runs ORDER BY created_at DESC LIMIT 1"
weeks_result = pd.read_sql_query(weeks_query, conn)
if len(weeks_result) > 0:
    weeks_analyzed = weeks_result.iloc[0]['weeks_lookback']
```

### 3. ✅ "Scervis Payment" Typo

**Problem**: Theme name had typo "Scervis" instead of "Service"

**Solution**: Fixed typo in summary JSON file

**Files Updated**:
- `data/summaries/groww_20260425211228_cc60a5cb.json` - Changed "Scervis Payment" to "Service Payment"

### 4. ✅ Generate Drafts Button Not Working

**Problem**: Button clicked but no feedback or error shown

**Root Cause**: 
- No error handling for subprocess failures
- No timeout handling
- No output capture

**Solution**: Enhanced `generate_drafts()` function with:
- Proper error handling
- Timeout (120 seconds)
- Output capture (stdout/stderr)
- Better user feedback
- Success message with links

**Files Updated**:
- `dashboard.py` - Updated `generate_drafts()` function (lines 176-195)

**Code Changes**:
```python
# Added timeout and output capture
result = subprocess.run(
    [sys.executable, '-m', 'agent', 'publish', run_id, '--target', 'both'],
    capture_output=True,
    text=True,
    timeout=120
)

# Added proper error handling
if result.returncode == 0:
    st.success('✅ Drafts generated successfully!')
else:
    st.error(f'❌ Draft generation failed:\n\n{result.stderr}')
```

### 5. ✅ CORS Warning

**Problem**: Warning about CORS and XSRF protection conflict

**Solution**: Updated config to enable CORS (required for XSRF protection)

**Files Updated**:
- `.streamlit/config.toml` - Changed `enableCORS = false` to `enableCORS = true`

## How to Run Dashboard Now

### Windows:
```bash
# Option 1: Use the batch file
run_dashboard.bat

# Option 2: Direct command
python -m streamlit run dashboard.py
```

### Mac/Linux:
```bash
# Option 1: Use the shell script
chmod +x run_dashboard.sh
./run_dashboard.sh

# Option 2: Direct command
python -m streamlit run dashboard.py
```

## Verification

After these fixes, you should see:

1. ✅ Dashboard starts without errors
2. ✅ Stats bar shows correct weeks (10 instead of 2)
3. ✅ Theme shows "Service Payment" instead of "Scervis Payment"
4. ✅ Generate Drafts button shows progress and success/error messages
5. ✅ No CORS warnings in console

## Testing the Fixes

### Test 1: Dashboard Loads
```bash
python -m streamlit run dashboard.py
```
Expected: Dashboard opens at http://localhost:8501

### Test 2: Stats Display
Check the stats bar:
- Total Reviews: 1,000
- Weeks Analyzed: **10** (not 2)
- Active Themes: 3

### Test 3: Theme Names
Check theme cards:
- "App Issues" ✅
- "Service Payment" ✅ (not "Scervis Payment")
- "Useful and Easy App" ✅

### Test 4: Generate Drafts
1. Click "✉️ Generate Drafts" button
2. Should see spinner: "Generating drafts for run groww_20260425211228_cc60a5cb..."
3. Wait 30-60 seconds
4. Should see success message with links to Gmail and Google Doc

## Troubleshooting

### Dashboard Won't Start
```bash
# Check if port is in use
python -m streamlit run dashboard.py --server.port=8502

# Or kill existing process
taskkill /F /IM streamlit.exe
```

### Weeks Still Showing Wrong Number
```bash
# Clear Streamlit cache
# In dashboard, click menu (☰) → "Clear cache"
# Or restart dashboard
```

### Generate Drafts Times Out
```bash
# Check if MCP server is running
# Check .env file has correct URLs:
# GDOCS_MCP_URL=https://google-docs-gmail-mcp-server-woi9.onrender.com
# GMAIL_MCP_URL=https://google-docs-gmail-mcp-server-woi9.onrender.com
```

### Theme Name Not Updated
```bash
# Clear browser cache
# Or hard refresh: Ctrl+Shift+R (Windows) / Cmd+Shift+R (Mac)
```

## Summary

All issues have been fixed:
- ✅ Command syntax corrected
- ✅ Weeks calculation fixed
- ✅ Typo corrected
- ✅ Button functionality enhanced
- ✅ Config warnings resolved

The dashboard is now fully functional and ready to use!
