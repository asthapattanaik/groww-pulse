# 📊 Groww Pulse Dashboard - Feature Overview

## 🎨 Visual Design

### Color Scheme
```
┌─────────────────────────────────────────┐
│ Background: #0f0f0f (Dark Black)       │
│ Cards: #1a1a2e (Dark Blue-Gray)        │
│ Accent: #00d09c (Groww Green)          │
│ Text: #ffffff (White)                   │
│ Secondary: #a0a0a0 (Gray)               │
└─────────────────────────────────────────┘
```

## 📱 Dashboard Layout

```
┌─────────────────────────────────────────────────────────┐
│  📊 Groww Pulse                                         │
│  Real-time App Review Analytics Dashboard               │
├─────────────────────────────────────────────────────────┤
│  [🚀 Run Pipeline] [📥 Download CSV] [✉️ Generate]     │
├─────────────────────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                │
│  │ 📊 1000 │  │ 📅  10  │  │ 🎯  3   │                │
│  │ Reviews │  │ Weeks   │  │ Themes  │                │
│  └─────────┘  └─────────┘  └─────────┘                │
├─────────────────────────────────────────────────────────┤
│  🎯 Theme Breakdown                                     │
│  ┌───────────────────────────────────────────────────┐ │
│  │ App Issues                    [NEGATIVE]          │ │
│  │ Users experiencing problems...                    │ │
│  │ 333 reviews                                       │ │
│  └───────────────────────────────────────────────────┘ │
│  ┌───────────────────────────────────────────────────┐ │
│  │ Service Payment                [MIXED]            │ │
│  │ Users praise simplicity...                        │ │
│  │ 333 reviews                                       │ │
│  └───────────────────────────────────────────────────┘ │
├─────────────────────────────────────────────────────────┤
│  📈 Weekly Review Trend                                 │
│  ┌───────────────────────────────────────────────────┐ │
│  │        ╱╲                                         │ │
│  │       ╱  ╲      ╱╲                               │ │
│  │      ╱    ╲    ╱  ╲                              │ │
│  │     ╱      ╲  ╱    ╲                             │ │
│  │────────────────────────────────────────────────  │ │
│  │  W15  W16  W17  W18  W19  W20                    │ │
│  └───────────────────────────────────────────────────┘ │
├─────────────────────────────────────────────────────────┤
│  📋 Week-wise Reviews History                           │
│  ┌───────────────────────────────────────────────────┐ │
│  │ Week    From      To        Top Issue    Count   │ │
│  │ 2026-W17 15/02  26/04  App Issues      1000     │ │
│  │ [📥 Download]                                     │ │
│  └───────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

## 🎯 Component Details

### 1. Header Section
```
┌─────────────────────────────────────┐
│ 📊 Groww Pulse                      │
│ Real-time App Review Analytics      │
└─────────────────────────────────────┘
```
- Large, bold title
- Subtitle in gray
- Clean, professional look

### 2. Action Buttons
```
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ 🚀 Run       │ │ 📥 Download  │ │ ✉️ Generate  │
│   Pipeline   │ │   All CSV    │ │   Drafts     │
└──────────────┘ └──────────────┘ └──────────────┘
```
- Full-width buttons
- Groww green background
- Hover effects with shadow
- Loading spinners when active

### 3. Stats Cards
```
┌─────────────────┐
│ 📊              │
│ Total Reviews   │
│                 │
│    1,000        │ ← Groww green
└─────────────────┘
```
- Large numbers in Groww green
- Icons for visual appeal
- Comma-formatted numbers
- Gray labels

### 4. Theme Cards
```
┌────────────────────────────────────────┐
│ │ App Issues                           │
│ │ [NEGATIVE]                           │
│ │                                      │
│ │ Users are experiencing problems...   │
│ │                                      │
│ │ 333 reviews                          │
└────────────────────────────────────────┘
  ↑ Green border
```
- Left border accent (Groww green)
- Sentiment badge (color-coded)
- Summary text
- Review count in large green text
- Hover effect: slides right + shadow

### 5. Weekly Trend Chart
```
┌────────────────────────────────────────┐
│ Number of Reviews                      │
│ 200 ┤                                  │
│     │        ╱╲                        │
│ 150 ┤       ╱  ╲      ╱╲              │
│     │      ╱    ╲    ╱  ╲             │
│ 100 ┤     ╱      ╲  ╱    ╲            │
│     │    ╱        ╲╱      ╲           │
│  50 ┤───╱                  ╲──────    │
│     │                                  │
│   0 └────────────────────────────────  │
│      W15  W16  W17  W18  W19  W20     │
└────────────────────────────────────────┘
```
- Groww green line
- Filled area under curve
- Interactive hover tooltips
- Dark theme
- Responsive sizing

### 6. History Table
```
┌──────────────────────────────────────────────────────┐
│ Week     │ From Date │ To Date   │ Top Issue │ Count│
├──────────┼───────────┼───────────┼───────────┼──────┤
│ 2026-W17 │ 15/02/26  │ 26/04/26  │ App Issue │ 1000 │
│ 2026-W16 │ 08/02/26  │ 14/02/26  │ Payment   │  850 │
│ 2026-W15 │ 01/02/26  │ 07/02/26  │ UI/UX     │  920 │
└──────────────────────────────────────────────────────┘

[📥 2026-W17] [📥 2026-W16] [📥 2026-W15]
```
- Alternating row colors
- Hover effects
- Individual download buttons
- Formatted dates (dd/mm/yyyy)

## 🎨 Sentiment Badges

### Positive
```
┌──────────┐
│ POSITIVE │ ← Green background
└──────────┘
```

### Negative
```
┌──────────┐
│ NEGATIVE │ ← Red background
└──────────┘
```

### Mixed
```
┌──────────┐
│  MIXED   │ ← Orange background
└──────────┘
```

## 🖱️ Interactive Elements

### Button States

**Normal:**
```
┌──────────────┐
│ Run Pipeline │ ← Green background
└──────────────┘
```

**Hover:**
```
┌──────────────┐
│ Run Pipeline │ ← Lighter green + shadow
└──────────────┘
  ↑ Moves up 2px
```

**Loading:**
```
┌──────────────┐
│ ⟳ Running... │ ← Spinner animation
└──────────────┘
```

### Card Hover Effects

**Normal:**
```
┌────────────────┐
│ Theme Card     │
└────────────────┘
```

**Hover:**
```
  ┌────────────────┐
  │ Theme Card     │ ← Slides right 5px
  └────────────────┘
    ↑ Green shadow
```

## 📊 Data Flow Visualization

```
┌─────────────┐
│   SQLite    │
│  Database   │
└──────┬──────┘
       │
       ↓
┌─────────────┐
│   Pandas    │
│ DataFrames  │
└──────┬──────┘
       │
       ↓
┌─────────────┐
│  Streamlit  │
│ Components  │
└──────┬──────┘
       │
       ↓
┌─────────────┐
│  Dashboard  │
│   Display   │
└─────────────┘
```

## 🎯 User Journey

### First Visit
1. User opens dashboard
2. Sees stats and themes
3. Explores trend chart
4. Downloads CSV if needed

### Running Pipeline
1. Click "Run Pipeline"
2. See loading spinner
3. Wait 3-5 minutes
4. See success message
5. Dashboard auto-refreshes

### Downloading Data
1. Click "Download All Reviews CSV"
2. File downloads instantly
3. Or scroll to history table
4. Click individual week buttons

### Generating Drafts
1. Click "Generate Drafts"
2. See loading spinner
3. Wait 30-60 seconds
4. See success message
5. Check Gmail and Google Docs

## 🎨 Responsive Breakpoints

### Desktop (1920px+)
- 3-column layout for stats
- Full-width chart
- Wide table

### Laptop (1366px - 1920px)
- 3-column layout for stats
- Full-width chart
- Scrollable table

### Tablet (768px - 1366px)
- 2-column layout for stats
- Full-width chart
- Scrollable table

### Mobile (320px - 768px)
- 1-column layout for stats
- Full-width chart
- Scrollable table
- Stacked buttons

## 🔧 Customization Points

### Easy to Change:
1. **Colors**: Edit CSS in dashboard.py (lines 30-200)
2. **Logo**: Replace emoji with image (line 467)
3. **Metrics**: Add more in load_stats() function
4. **Chart Type**: Change from line to bar chart
5. **Table Columns**: Add/remove columns in history table

### Advanced Customization:
1. Add authentication
2. Add filters (date range, sentiment)
3. Add search functionality
4. Add export to PDF
5. Add email alerts

## 📈 Performance Metrics

- **Load Time**: < 2 seconds (with cache)
- **Data Refresh**: 60-second cache
- **Chart Render**: < 1 second
- **CSV Export**: Instant
- **Pipeline Run**: 3-5 minutes

## ✨ Special Features

### Auto-Refresh
- Cache expires after 60 seconds
- Manual refresh via menu
- Auto-refresh after pipeline

### Error Handling
- Graceful error messages
- Fallback to empty state
- Retry suggestions

### Loading States
- Spinners for async operations
- Progress indicators
- Success/error toasts

---

**This dashboard brings your Groww Pulse data to life! 🚀**
