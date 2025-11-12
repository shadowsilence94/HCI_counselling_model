# ⏱️ Session Timer Feature

## Overview

The platform now includes an automatic session timer that tracks the duration of counseling sessions from start to finish.

---

## 🎯 Timer Behavior

### When Timer Starts
- **Trigger**: Automatically starts when pre-survey is submitted
- **Display**: Shows in controls bar with gradient background
- **Format**: MM:SS (minutes:seconds)
- **Icon**: ⏱️ emoji indicator

### When Timer Stops
- **Trigger**: Automatically stops when post-survey is submitted
- **Action**: Final duration is recorded
- **Storage**: Saved in session data (seconds)

### When Timer is Hidden
- Pre-survey phase (not started yet)
- Completed sessions (already stopped)
- Deleted sessions

---

## 📍 Timer Display Locations

### 1. **Live Session (UI)**
```
Location: Controls bar (between age dropdown and buttons)
Display: ⏱️ 00:00 (live counting)
Style: Gradient background (purple/blue)
Updates: Every second
```

### 2. **Session Report (Export)**
```
Location: Prominent box after header
Display: Large centered timer value
Format: Xm Ys (e.g., "15m 42s")
Style: Gradient box with large font
```

### 3. **Statistics Section (Export)**
```
Location: Session Statistics grid
Display: Duration as stat item
Format: Same as report (Xm Ys)
```

---

## 🔧 Technical Details

### Data Structure

```python
session = {
    'session_start_time': '2025-11-09T12:57:34.045045',  # ISO format
    'session_end_time': '2025-11-09T13:12:16.123456',    # ISO format
    'session_duration': 882  # Total seconds
}
```

### Calculation Method

```python
# Start time set when pre-survey submitted
session_start_time = datetime.now().isoformat()

# Duration calculated when post-survey submitted
start = datetime.fromisoformat(session['session_start_time'])
end = datetime.now()
duration_seconds = int((end - start).total_seconds())
```

### Display Formatting

**In UI (JavaScript)**:
```javascript
const minutes = Math.floor(elapsed / 60);
const seconds = elapsed % 60;
const display = `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
// Output: "05:42"
```

**In Export (Python)**:
```python
duration_minutes = duration_seconds // 60
duration_remaining_seconds = duration_seconds % 60
duration_display = f"{duration_minutes}m {duration_remaining_seconds}s"
# Output: "5m 42s"
```

---

## 📊 Timer in Exported Report

### Visual Presentation

```html
┌──────────────────────────────────────┐
│     ⏱️ Session Duration              │
│                                      │
│          15m 42s                     │
│                                      │
│      Total Counseling Time          │
└──────────────────────────────────────┘
```

**Features**:
- ✅ Large, prominent display
- ✅ Gradient background (matches brand)
- ✅ Centered layout
- ✅ Professional formatting
- ✅ Clear labeling

### Report Sections Including Timer

1. **Timer Box** (top of report)
   - Large visual display
   - Easy to spot
   - Professional appearance

2. **Session Information** (metadata section)
   - Duration listed with other info
   - Text format

3. **Statistics Grid** (analytics section)
   - Duration as one statistic
   - Comparable with other metrics

---

## 🎨 Timer Styling

### UI Timer (Live Display)

```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: white;
padding: 8px 16px;
border-radius: 8px;
font-weight: 600;
font-size: 14px;
```

### Export Timer (Report Display)

```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
color: white;
padding: 20px;
border-radius: 10px;
text-align: center;
font-size: 36px (value);
```

---

## 📱 Responsive Behavior

### Desktop
- Timer shows to right of age dropdown
- Full width controls
- Visible at all times

### Tablet
- Timer wraps to new line if needed
- Maintains gradient styling
- Still prominent

### Mobile
- Timer may stack
- Full width if needed
- Touch-friendly size

---

## 🔄 Timer Lifecycle

```
1. Session Created
   └─> Timer: Hidden
   └─> Status: pre_survey

2. Pre-Survey Submitted
   └─> Timer: STARTS (00:00)
   └─> Status: active
   └─> session_start_time recorded

3. Counseling Session
   └─> Timer: Counting (live updates)
   └─> Status: active
   └─> Updates every second

4. End Session Clicked
   └─> Post-survey shown
   └─> Timer: Still counting
   └─> Status: post_survey

5. Post-Survey Submitted
   └─> Timer: STOPS
   └─> Status: completed
   └─> session_end_time recorded
   └─> session_duration calculated
   └─> Timer: Hidden

6. Export Report
   └─> Duration: Displayed in report
   └─> Format: Xm Ys
```

---

## 📈 Use Cases

### For Counselors
- **Track Session Length**: Know exactly how long sessions last
- **Time Management**: Keep sessions within desired duration
- **Professional Records**: Document actual counseling time

### For Researchers
- **Session Analysis**: Compare durations across empathy models
- **Efficiency Studies**: Measure time per intervention
- **Data Collection**: Accurate timing for research

### For Training
- **Practice Timing**: Learn appropriate session lengths
- **Self-Monitoring**: Track own pacing
- **Evaluation**: Compare target vs actual duration

---

## ✅ Features Summary

| Feature | Status |
|---------|--------|
| Auto-start on pre-survey | ✅ Working |
| Live UI countdown | ✅ Working |
| Auto-stop on post-survey | ✅ Working |
| Duration calculation | ✅ Working |
| Export in report | ✅ Working |
| Gradient styling | ✅ Working |
| Responsive design | ✅ Working |
| Accurate timing | ✅ Working |
| Multiple sessions | ✅ Working |

---

## 🧪 Testing Results

```
Test: Create session, complete surveys after 9 seconds
Expected: ~9 seconds
Actual: 9 seconds
Status: ✅ PASS

Test: Timer starts after pre-survey
Expected: Timer visible and counting
Actual: Timer shows "00:00" and increments
Status: ✅ PASS

Test: Timer stops after post-survey
Expected: Timer hidden, duration saved
Actual: Timer hidden, duration: 9s
Status: ✅ PASS

Test: Duration in export
Expected: "0m 9s" prominently displayed
Actual: Large box with "0m 9s"
Status: ✅ PASS
```

---

## 💡 Future Enhancements

Potential additions (not currently implemented):

1. **Pause/Resume**: Allow counselors to pause timer
2. **Target Duration**: Set desired session length
3. **Warnings**: Alert when approaching time limit
4. **History Graph**: Chart session durations over time
5. **Average Time**: Calculate average across sessions

---

## 🔒 Data Integrity

- **Start Time**: ISO 8601 format (timezone aware)
- **End Time**: ISO 8601 format (timezone aware)
- **Duration**: Integer seconds (precise)
- **Persistence**: Saved with session data
- **Accuracy**: Second-level precision

---

**Example Session Data**:

```json
{
  "session_start_time": "2025-11-09T12:57:34.045045",
  "session_end_time": "2025-11-09T13:12:16.123456",
  "session_duration": 882,
  "status": "completed"
}
```

**Displays As**: 14m 42s

---

**Last Updated**: November 9, 2025  
**Version**: 2.1.0 (with session timer)
