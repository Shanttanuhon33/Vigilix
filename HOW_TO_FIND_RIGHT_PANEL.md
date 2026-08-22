# How to Find the Right Panel (Impact Radar & Weekly Report) 📍

## 🎯 Quick Fix - Added Toggle Button!

I've added a **"SHOW/HIDE PANEL"** button to make the right panel easy to access!

---

## 📍 Where to Look

### Step 1: Open VIGILIX
```
http://localhost:3000
```

### Step 2: Look at Top-Right Corner
In the top navigation bar, you'll see buttons in this order (from left to right):
```
[🌙 DARK]  [📊 SHOW PANEL]  [API Status]  [● LIVE...]  [Export Digest]  [Avatar]
              👆 CLICK THIS!
```

### Step 3: Click "SHOW PANEL" Button
- **Button label:** Shows "SHOW PANEL" or "HIDE PANEL"
- **Color:** Cyan when panel is visible, gray when hidden
- **Icon:** Panel icon (open/close)
- **Location:** Between theme toggle and API status

---

## 🎨 What You'll See

### When Panel is Visible
The **right side** of the screen shows a **300px panel** with:

```
┌─────────────────────────────────┐
│  📊 INTELLIGENCE PANEL         │  ← Header (cyan border)
├─────────────────────────────────┤
│                                  │
│  IMPACT RADAR                    │  ← Scatter plot chart
│  (NOVELTY vs URGENCY)            │
│  [Chart with dots]               │
│                                  │
├─────────────────────────────────┤
│                                  │
│  COMPETITOR PULSE LEADERBOARD    │  ← Company list
│  QS  QuantumScape    14 signals  │
│  SP  Solid Power      9 signals  │
│  ...                             │
│                                  │
├─────────────────────────────────┤
│                                  │
│  DIGEST DELIVERY CADENCE         │  ← Weekly report settings
│  📅 Daily brief         [ON ]    │
│  📊 Weekly deep-dive   [ON ]    │
│  ⚡ Instant alerts      [ON ]    │
│  ● 3 delivery channels active    │
│                                  │
└─────────────────────────────────┘
```

---

## 🔧 Visual Indicators

### Panel is Visible When:
1. ✅ Button shows "HIDE PANEL" (cyan background)
2. ✅ Cyan border visible on left edge of right panel
3. ✅ "📊 INTELLIGENCE PANEL" header at top
4. ✅ Three sections stacked vertically

### Panel is Hidden When:
1. ❌ Button shows "SHOW PANEL" (gray background)
2. ❌ No right panel visible
3. ❌ Main content uses full width

---

## 🎯 How to Use

### Impact Radar (Top Section)
1. **Search** for a domain (e.g., "quantum computing")
2. **Wait** for signals to load
3. **See** dots appear on scatter plot
4. **Hover** over dots to see details
5. **Look** at bottom for "HIGH IMPACT" signal

### Competitor Pulse (Middle Section)
- Already populated with default data
- Shows company activity levels
- Color-coded by competitor

### Digest Delivery (Bottom Section)
1. **Click** toggle switches to enable/disable
2. **See** "✓ SAVED" confirmation
3. **Check** counter at bottom showing active channels

---

## 🐛 Troubleshooting

### Issue: Can't see "SHOW PANEL" button
**Solution:**
- Refresh the page (F5)
- Clear browser cache (Ctrl+Shift+R)
- Check if browser window is wide enough (need ~1200px width)

### Issue: Button clicked but nothing happens
**Solution:**
1. Check browser console for errors (F12 → Console tab)
2. Verify frontend server is running (check terminal)
3. Try toggling button again

### Issue: Panel appears but is empty
**Solution:**
1. **Impact Radar:** Search for a domain to populate data
2. **Competitor Pulse:** Should show default data immediately
3. **Digest Delivery:** Should show 3 toggle options immediately

### Issue: Screen too narrow, panel overlaps content
**Solution:**
- Click "HIDE PANEL" button to hide the panel
- Resize browser window wider
- Panel is optimized for screens 1200px+ wide

---

## 📐 Screen Size Requirements

### Optimal Display
- **Minimum width:** 1200px
- **Recommended width:** 1400px+
- **Panel width:** 300px (fixed)
- **Main content:** Flexible (600-900px)
- **Left sidebar:** 232px (fixed)

### Responsive Behavior
- **Wide screens (>1400px):** All 3 columns visible
- **Medium screens (1200-1400px):** Tight but visible
- **Narrow screens (<1200px):** Use "HIDE PANEL" button

---

## ✨ New Features

### Toggle Button
- **Label:** Changes between "SHOW PANEL" / "HIDE PANEL"
- **Color:** Cyan when active, gray when inactive
- **Icon:** Panel open/close indicator
- **Animation:** Smooth slide in/out (0.3s)

### Panel Styling
- **Border:** Cyan left border (2px thick)
- **Shadow:** Subtle shadow for depth
- **Header:** "📊 INTELLIGENCE PANEL" badge
- **Animation:** Slides in from right

### Visual Feedback
- **Hover states:** Buttons respond to hover
- **Active states:** Clear visual indicators
- **Transitions:** Smooth 300ms animations

---

## 🎨 Panel Appearance

### Dark Mode
- Deep teal background
- Cyan accents and borders
- High contrast for readability

### Light Mode
- White panel background
- Professional teal accents
- Clean modern appearance

---

## 📊 What Each Section Does

### 1. Impact Radar
**Purpose:** Visualize signal importance
- **X-axis:** Novelty (how new/unique)
- **Y-axis:** Urgency (how time-sensitive)
- **Best for:** Finding high-impact opportunities

### 2. Competitor Pulse
**Purpose:** Track competitor activity
- **Shows:** Company names with signal counts
- **Status:** Active vs Quiet indicators
- **Best for:** Market landscape awareness

### 3. Digest Delivery
**Purpose:** Configure report delivery
- **Options:** Daily, Weekly, Instant alerts
- **Toggles:** Enable/disable each channel
- **Best for:** Setting up automated monitoring

---

## ✅ Success Checklist

After opening http://localhost:3000:

- [ ] Can see "SHOW PANEL" or "HIDE PANEL" button in top-right
- [ ] Click button toggles panel visibility
- [ ] Panel has cyan border on left edge
- [ ] "📊 INTELLIGENCE PANEL" header visible
- [ ] Impact Radar section at top
- [ ] Competitor Pulse section in middle (with company list)
- [ ] Digest Delivery section at bottom (with 3 toggles)
- [ ] Can toggle delivery options on/off
- [ ] See "✓ SAVED" when toggling

---

## 🎉 You're All Set!

The right panel is now **super visible** with:
- ✅ Toggle button in top navigation
- ✅ Clear "📊 INTELLIGENCE PANEL" header
- ✅ Cyan border highlighting
- ✅ Smooth slide animation
- ✅ Better contrast in both themes

**Can't miss it now!** 🚀

---

## 💡 Pro Tips

1. **Toggle shortcut:** Look for cyan button in top-right
2. **Search first:** Impact Radar needs signals to display
3. **Hover dots:** Get detailed tooltips on chart
4. **Try toggles:** Click switches to see visual feedback
5. **Wide screen:** Best experience on wider monitors

---

**Still having issues?** Take a screenshot and I can help debug! The panel should be clearly visible now with the new toggle button and enhanced styling.
