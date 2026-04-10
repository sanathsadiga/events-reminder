# 🎉 Events Reminder

A lightweight, local application that sends beautiful email reminders for important international and national celebrations. No database, no dashboard—just clean, simple Python with JSON configuration.

## Features

✨ **Beautiful Email Templates** - Professionally designed HTML emails with color-coded events
📅 **20+ Pre-configured Events** - International & national celebrations
⚡ **Simple Setup** - JSON configuration files only
🚀 **Local Execution** - Runs entirely on your machine
📧 **Outlook Integration** - Send via Outlook SMTP
🎨 **Colorful Design** - Each event has its own color theme

## Project Structure

```
eventsreminder/
├── reminder.py           # Main Python script
├── config.json          # Email and settings configuration
├── events.json          # List of important events
├── README.md            # This file
└── requirements.txt     # Python dependencies
```

## Setup Instructions

### 1. Prerequisites

- Python 3.7 or higher
- Outlook email account (or any email provider with SMTP)
- Basic terminal knowledge

### 2. Clone/Download the Project

```bash
cd /Users/sanathsadiga/eventsreminder
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or if the file doesn't exist yet:
```bash
# No external dependencies needed! Uses only Python standard library
```

### 4. Configure Email Settings

Edit `config.json` and update:

```json
{
  "email": {
    "smtp_server": "smtp-mail.outlook.com",
    "smtp_port": 587,
    "sender_email": "your-email@outlook.com",
    "sender_password": "your-app-password",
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

#### For Outlook/Hotmail Users:

1. **Enable 2-Factor Authentication** (if not already enabled)
   - Go to https://account.microsoft.com/security
   - Enable "Two-step verification"

2. **Create App Password**
   - Go to https://account.microsoft.com/security/app-passwords
   - Select "Mail" and "Windows"
   - Microsoft will generate a 16-character password
   - Use this password in `config.json` (not your actual account password)

#### For Gmail Users (Alternative):

1. **Enable 2-Factor Authentication**
   - Go to myaccount.google.com
   - Security → 2-Step Verification

2. **Generate App Password**
   - Go to myaccount.google.com/apppasswords
   - Select Mail and Windows
   - Copy the 16-character password

3. **Update config.json**
   ```json
   {
     "email": {
       "smtp_server": "smtp.gmail.com",
       "smtp_port": 587,
       "sender_email": "your-email@gmail.com",
       "sender_password": "your-app-password",
       ...
     }
   }
   ```

### 5. Customize Events

Edit `events.json` to add, remove, or modify events:

```json
{
  "id": 1,
  "name": "Event Name",
  "date": "MM-DD",
  "description": "Event description",
  "category": "International",
  "color": "#FF6B6B"
}
```

**Date Format**: `MM-DD` (Month-Day, e.g., "12-25" for Christmas)

**Color Format**: Hex color code (e.g., "#FF6B6B")

## Usage

### Run Manually

```bash
python3 reminder.py
```

### Schedule with Cron (macOS/Linux)

To run automatically every day at 9 AM:

```bash
crontab -e
```

Add this line:
```cron
0 9 * * * cd /Users/sanathsadiga/eventsreminder && python3 reminder.py >> logs/reminder.log 2>&1
```

Create logs directory first:
```bash
mkdir -p logs
```

### Schedule with Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Name it "Events Reminder"
4. Set trigger to daily at 9 AM
5. Set action: `python reminder.py` in the project directory

## Example Email Output

The email will show:

```
🎉 Important Events Reminder
Don't miss these important celebrations and observances

📋 Upcoming Events (Next 15 Days)

[Event 1]
Name: International Women's Day
📅 March 08, 2026
Celebrating the social, economic, cultural and political achievement of women
Category: International
🏷️ In 5 days

[Event 2]
Name: World Water Day
📅 March 22, 2026
Focusing on the importance of freshwater and sustainable management
Category: International
🏷️ In 19 days

...and more
```

## Troubleshooting

### "Authentication failed" error

- ✓ Ensure you're using an **App Password**, not your regular password
- ✓ Check that 2-Factor Authentication is enabled on your email account
- ✓ Verify email address and password in `config.json`

### "No upcoming events" message

- ✓ Check that events in `events.json` have correct `date` format (MM-DD)
- ✓ Verify the current date on your system
- ✓ Increase `days_ahead` value in `config.json`

### Email not sent

- ✓ Check internet connection
- ✓ Verify SMTP server and port are correct
- ✓ Check firewall/antivirus not blocking SMTP
- ✓ Review log output for specific error messages

### "Module not found" error

```bash
# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## Configuration Tips

### Recipient Emails

To send to multiple recipients, modify `reminder.py` line ~201:

```python
# Change from:
msg['To'] = email_config['recipient_email']

# To multiple emails:
recipients = email_config['recipient_emails']  # Make this a list in config.json
msg['To'] = ', '.join(recipients)
server.send_message(msg, to_addrs=recipients)
```

### Days Ahead

In `config.json`, adjust when reminders are sent:

```json
"days_ahead": 7   // Only events in next 7 days
"days_ahead": 30  // Events in next 30 days
```

### Custom Event Categories

Add your own categories in `events.json`:
- National (Country-specific)
- International (Global)
- Cultural
- Religious
- Professional
- Corporate

## Files Explained

| File | Purpose |
|------|---------|
| `reminder.py` | Main application script with email logic |
| `config.json` | Email credentials and settings |
| `events.json` | Database of events (JSON, no database needed) |
| `requirements.txt` | Python package dependencies |
| `README.md` | This documentation |

## Tech Stack

- **Language**: Python 3
- **Storage**: JSON (no database)
- **Email**: SMTP (standard email protocol)
- **No dependencies**: Uses only Python standard library

## License

Free to use and modify for personal or commercial use.

## Support

For issues:
1. Check the Troubleshooting section
2. Review the log output for error messages
3. Verify `config.json` has correct SMTP details
4. Check `events.json` has valid date formats

---

**Made with ❤️ for event reminders**
