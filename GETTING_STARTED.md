# 🎉 Events Reminder - Getting Started Guide

## What You Have

A complete, production-ready application that:
- ✅ Sends beautiful HTML emails with upcoming events
- ✅ Requires NO database (uses JSON)
- ✅ Requires NO external dependencies (pure Python)
- ✅ Runs locally on your machine
- ✅ Can be scheduled to run automatically daily

## File Structure

```
eventsreminder/
├── reminder.py          ← Main application (THE CORE)
├── setup.py            ← Setup wizard for easy config
├── scheduler.py        ← Schedule helper for cron/launchd
│
├── config.json         ← Your email & settings (EDIT THIS)
├── events.json         ← List of important events (CUSTOMIZE)
├── .env.example        ← Environment variables example
│
├── README.md           ← Full documentation
├── QUICKSTART.sh       ← Quick start commands
└── requirements.txt    ← Dependencies (none needed!)
```

## 3-Step Quick Start

### Step 1: Configure Email

```bash
python3 setup.py
```

This interactive wizard will ask you for:
- Email address (outlook.com, gmail.com, etc.)
- App password (NOT your real password!)
- Recipient email
- Days ahead for reminders
- Send time

### Step 2: Get Your App Password

**For Outlook/Microsoft:**
1. Go to https://account.microsoft.com/security/app-passwords
2. Enable 2-Factor Authentication first
3. Generate app password for Mail/Windows
4. Copy the 16-character password

**For Gmail:**
1. Go to myaccount.google.com/apppasswords
2. Enable 2-Factor Authentication first
3. Generate app password for Mail/Windows
4. Copy the 16-character password

### Step 3: Test It

```bash
python3 reminder.py
```

You should see:
```
==================================================
🚀 Events Reminder Started
==================================================
✓ Configuration loaded successfully
✓ Loaded 20 events
✓ Found X events in the next 15 days

📌 Events found: X
  • Event Name - X days away
  • ...

==================================================
✓ Email sent successfully!
==================================================
```

## Customization

### Add More Events

Edit `events.json`:

```json
{
  "id": 21,
  "name": "Your Event Name",
  "date": "MM-DD",
  "description": "What this day celebrates",
  "category": "Your Category",
  "color": "#FF6B6B"
}
```

**Date Format Examples:**
- January 15 → `"01-15"`
- December 25 → `"12-25"`
- June 5 → `"06-05"`

**Color Picker:** Use https://htmlcolorcodes.com/ to get hex codes

### Change Days Ahead

In `config.json`, modify:
```json
"days_ahead": 7    // Only next week
"days_ahead": 30   // Full month ahead
"days_ahead": 365  // Full year
```

## Schedule Automatic Emails

### Option A: Using Cron (macOS/Linux)

```bash
python3 scheduler.py
```

Or manually:
```bash
crontab -e
```

Add this line (9 AM daily):
```
0 9 * * * cd /Users/sanathsadiga/eventsreminder && python3 reminder.py >> logs/reminder.log 2>&1
```

### Option B: macOS Launch Agent

```bash
python3 scheduler.py
```

Choose option 2 for native macOS scheduling.

### Option C: Windows Task Scheduler

1. Open Task Scheduler
2. Create Basic Task → "Events Reminder"
3. Trigger: Daily at 9 AM
4. Action: Start program
5. Program: `C:\Python\python3.exe`
6. Arguments: `C:\path\to\eventsreminder\reminder.py`

## Email Template Preview

The email is beautifully formatted with:
- 🎨 Gradient header with purple theme
- 📅 Event dates and how many days until
- 📝 Event descriptions
- 🏷️ Category badges
- 🎨 Color-coded event cards

## Example config.json

```json
{
  "email": {
    "smtp_server": "smtp-mail.outlook.com",
    "smtp_port": 587,
    "sender_email": "your-email@outlook.com",
    "sender_password": "your-16-char-app-password",
    "recipient_email": "recipient@gmail.com",
    "subject": "🎉 Upcoming Important Days - Next 15 Days"
  },
  "settings": {
    "days_ahead": 15,
    "send_daily": true,
    "send_time": "09:00"
  }
}
```

## Troubleshooting

**Q: "Authentication failed" error?**
- ✓ Make sure you're using app password, not real password
- ✓ Enable 2-Factor Authentication on your email account
- ✓ Double-check email and password in config.json

**Q: "No upcoming events"?**
- ✓ Check if today's date is correct on your computer
- ✓ Verify date format in events.json (MM-DD)
- ✓ Increase "days_ahead" value

**Q: Want to modify email template?**
- Edit the `generate_email_template()` function in `reminder.py`
- Change colors, layout, text, etc.

**Q: Want to send to multiple people?**
- Add multiple emails to config.json as array
- Modify `reminder.py` line ~201

## Advanced Features (Optional)

### Use Environment Variables

More secure than hardcoding passwords:

```bash
cp .env.example .env
# Edit .env with your details
python3 reminder.py  # Will read from .env
```

### View Logs

```bash
tail -f logs/reminder.log
```

### Run Specific Days Only

Edit `config.json`:
```json
"days_ahead": 7     // Only next 7 days
```

## What's Pre-configured

20+ important events already in `events.json`:
- 🌍 International celebrations
  - International Women's Day
  - International Men's Day
  - World Heritage Day
  - Earth Day
  - And more...
- 🇮🇳 National celebrations (India)
  - Independence Day
  - Republic Day
  - Gandhi Jayanti
- 🗽 USA celebrations
  - Thanksgiving
  - Christmas

## Need Help?

1. **Setup Issues?** → Run `python3 setup.py`
2. **Scheduling Issues?** → Run `python3 scheduler.py`
3. **Full Documentation?** → See `README.md`
4. **Quick Start?** → Run `bash QUICKSTART.sh`

## Key Features Recap

| Feature | Status |
|---------|--------|
| Beautiful HTML emails | ✅ |
| 20+ pre-configured events | ✅ |
| Easy customization | ✅ |
| No database needed | ✅ |
| No external dependencies | ✅ |
| Runs locally | ✅ |
| Schedule automation | ✅ |
| Color-coded events | ✅ |
| Mobile-friendly emails | ✅ |
| Error logging | ✅ |

---

**You're ready to go!** 🚀

Next step: Run `python3 setup.py`
