# 🎉 Events Reminder - Complete Project Overview

## 📋 What You Have

A **complete, production-ready** application that sends beautiful email reminders for important international and national celebrations. Zero database, zero dependencies, pure Python.

## 🚀 Quick Start (5 minutes)

```bash
# Step 1: Configure email
python3 setup.py

# Step 2: Test
python3 reminder.py

# Step 3: Schedule (optional)
python3 scheduler.py
```

Done! ✅

## 📦 Project Structure

| File | Purpose | Edit? |
|------|---------|-------|
| `reminder.py` | Main application | Only for advanced customization |
| `setup.py` | Setup wizard | No |
| `scheduler.py` | Schedule helper | No |
| `config.json` | Email config | **YES - First!** |
| `events.json` | Events database | Yes - Add/remove events |
| `.env.example` | Env variables | Optional - For security |
| `requirements.txt` | Dependencies | No - Uses only Python stdlib |
| `README.md` | Full documentation | No |
| `GETTING_STARTED.md` | Getting started guide | No |
| `EMAIL_TEMPLATE.md` | Email design preview | No |

## 🎯 Core Features

✅ **No Database Needed**
- Everything stored in JSON files
- No server, no database setup required
- Just local files

✅ **No External Dependencies**
- Uses Python 3.7+ standard library
- `smtplib`, `email`, `json`, `datetime` built-in modules
- Zero pip packages to install

✅ **Beautiful Email Templates**
- Professional HTML design
- Color-coded by event type
- Mobile-friendly responsive layout
- Shows days until each event

✅ **20+ Pre-configured Events**
- International celebrations (Women's Day, Men's Day, etc.)
- National celebrations (Independence Day, etc.)
- Easy to add more

✅ **Works Locally**
- No cloud, no web server needed
- Runs on your machine
- Optional automatic scheduling

✅ **Easy Configuration**
- Interactive setup wizard
- Simple JSON configuration
- Clear instructions for app passwords

## 🔧 Configuration Steps

### 1. Email Setup (5 minutes)

**For Outlook:**
```
1. Go to: https://account.microsoft.com/security/app-passwords
2. Enable 2-Factor Authentication first
3. Generate app password
4. Copy the 16-character password
5. Run: python3 setup.py
6. Enter email and password
```

**For Gmail:**
```
1. Go to: myaccount.google.com/apppasswords
2. Enable 2-Factor Authentication first
3. Generate app password
4. Copy the 16-character password
5. Run: python3 setup.py
6. Enter email and password
```

### 2. Events Customization (Optional)

Edit `events.json`:
```json
{
  "id": 21,
  "name": "Event Name",
  "date": "MM-DD",
  "description": "Description here",
  "category": "Category",
  "color": "#FF6B6B"
}
```

### 3. Test

```bash
python3 reminder.py
```

Check your email inbox!

## 🔄 Automation (Optional)

### macOS/Linux with Cron

```bash
crontab -e
# Add line (9 AM daily):
0 9 * * * cd /Users/sanathsadiga/eventsreminder && python3 reminder.py >> logs/reminder.log 2>&1
```

### macOS with Launch Agent

```bash
python3 scheduler.py
# Choose option 2
```

### Windows with Task Scheduler

1. Open Task Scheduler
2. Create Basic Task
3. Name: "Events Reminder"
4. Trigger: Daily 9 AM
5. Action: `python3 reminder.py`

## 📧 What Gets Sent

Beautiful HTML email with:
- Header with gradient background
- List of upcoming events (next 15 days)
- Each event shows:
  - Event name (color-coded)
  - Full date
  - Description
  - Category
  - Days until event (Today/Tomorrow/In X days)
- Professional footer with timestamp

**Example:**
```
🎉 Important Events Reminder

International Women's Day
📅 March 08, 2026
Celebrating achievements of women
Category: International
[In 5 days]

World Water Day
📅 March 22, 2026
Importance of freshwater
Category: International
[In 19 days]

... and more
```

## 📝 Configuration Files

### config.json (Email Settings)

```json
{
  "email": {
    "smtp_server": "smtp-mail.outlook.com",
    "smtp_port": 587,
    "sender_email": "your-email@outlook.com",
    "sender_password": "app-password-here",
    "recipient_email": "recipient@example.com",
    "subject": "🎉 Upcoming Important Days - Next 15 Days"
  },
  "settings": {
    "days_ahead": 15,
    "send_daily": true,
    "send_time": "09:00"
  }
}
```

### events.json (Events Database)

```json
{
  "events": [
    {
      "id": 1,
      "name": "New Year's Day",
      "date": "01-01",
      "description": "Start of new year",
      "category": "International",
      "color": "#FF6B6B"
    },
    {
      "id": 2,
      "name": "International Women's Day",
      "date": "03-08",
      "description": "Celebrating women's achievements",
      "category": "International",
      "color": "#FF69B4"
    }
    // ... 18+ more events
  ]
}
```

## 🎨 Pre-configured Events

### International (20 events)
- New Year's Day
- International Women's Day
- International Men's Day
- World Wildlife Day
- World Water Day
- World Heritage Day
- Earth Day
- International Labour Day
- World Biodiversity Day
- Environment Day
- International Yoga Day
- World Tourism Day
- International Education Day
- World Food Day
- Human Rights Day
- Christmas Day

### National - India
- Independence Day (Aug 15)
- Republic Day (Jan 26)
- Gandhi Jayanti (Oct 2)

### National - USA
- Thanksgiving (Nov 23)

## 💾 No Database Needed

Everything is stored in JSON:
- `config.json` - Email & settings
- `events.json` - Events list

That's it! No setup, no migrations, no database server.

## 🚀 Usage Examples

### Run Once Immediately
```bash
python3 reminder.py
```

### Schedule for Daily 9 AM (macOS/Linux)
```bash
crontab -e
0 9 * * * cd /Users/sanathsadiga/eventsreminder && python3 reminder.py >> logs/reminder.log 2>&1
```

### Schedule for Daily 9 AM (Windows)
Task Scheduler → New Task → Python → `/path/to/reminder.py`

### Add More Events
Edit `events.json` → Add new event → Done

### Change Reminder Days
Edit `config.json` → Change `"days_ahead": 15` → Save

### Send to Multiple People
Edit `config.json` → Change `recipient_email` to array → Modify `reminder.py` (line ~201)

## 🔒 Security

### Passwords
- **Never** use your real email password
- Always use **App Password** (16-character)
- Both Outlook and Gmail support this

### Optional: Use Environment Variables
```bash
cp .env.example .env
# Edit .env with your sensitive info
# Passwords won't be in config.json
```

## 📊 Logs

View what happened:
```bash
tail -f logs/reminder.log
```

Example log output:
```
2026-04-06 09:00:00 - INFO - 🚀 Events Reminder Started
2026-04-06 09:00:00 - INFO - ✓ Configuration loaded successfully
2026-04-06 09:00:00 - INFO - ✓ Loaded 20 events
2026-04-06 09:00:00 - INFO - ✓ Found 5 events in the next 15 days
2026-04-06 09:00:00 - INFO - ✓ Email sent successfully!
```

## ⚙️ Advanced Customization

### Change Email Template

In `reminder.py`, modify `generate_email_template()` function:
- Change colors
- Change text
- Add company logo
- Modify layout
- Add/remove sections

### Change SMTP Server

For different email providers:
```
Gmail: smtp.gmail.com:587
Outlook: smtp-mail.outlook.com:587
Yahoo: smtp.mail.yahoo.com:587
Custom: Your server and port
```

### Add More Events Programmatically

Extend `events.json` with your custom events:
```json
{
  "id": 100,
  "name": "Company Foundation Day",
  "date": "05-15",
  "description": "Celebrating our company's anniversary",
  "category": "Corporate",
  "color": "#0066FF"
}
```

### Filter Events by Category

Modify `reminder.py` to only send certain categories:
```python
# In get_upcoming_events()
if event['category'] == 'International':
    # Include this event
```

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Authentication Error | Use app password, enable 2FA |
| No events found | Check date format (MM-DD), verify current date |
| Email not sending | Check internet, verify SMTP settings |
| Command not found | Install Python 3, or use `python3 reminder.py` |
| Permission denied | Run `chmod +x reminder.py` on macOS/Linux |

## 📚 Documentation Files

- `README.md` - Complete documentation
- `GETTING_STARTED.md` - Step-by-step setup
- `EMAIL_TEMPLATE.md` - Email design preview
- `PROJECT_OVERVIEW.md` - This file

## ✨ What Makes This Special

1. **No Database** - Just JSON files
2. **No Dependencies** - Pure Python standard library
3. **Beautiful Emails** - Professional HTML templates
4. **Easy Setup** - Interactive wizard
5. **Local Only** - Privacy, no cloud needed
6. **Customizable** - Add/edit events easily
7. **Production Ready** - Error handling, logging
8. **Well Documented** - Clear guides and examples

## 🎯 Next Steps

1. **Run Setup**: `python3 setup.py`
2. **Get App Password**: From your email provider
3. **Test**: `python3 reminder.py`
4. **Schedule** (optional): `python3 scheduler.py`
5. **Customize** (optional): Edit `events.json`

## 📞 Support

Having issues? Check these in order:
1. See `GETTING_STARTED.md`
2. See `README.md` Troubleshooting section
3. Review log output: `tail -f logs/reminder.log`
4. Verify config: `cat config.json`

---

**You're all set! 🚀**

Start with: `python3 setup.py`
