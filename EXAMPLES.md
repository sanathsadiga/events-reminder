# 🎉 Events Reminder - Examples & Sample Output

## Sample Console Output

When you run `python3 reminder.py`, you'll see:

```
============================================================
🚀 Events Reminder Started
============================================================
✓ Configuration loaded successfully
✓ Loaded 20 events
✓ Found 6 events in the next 15 days

📌 Events found: 6
  • International Women's Day - 5 days away
  • World Water Day - 19 days away
  • World Heritage Day - 46 days away
  • Earth Day - 50 days away
  • International Labour Day - 54 days away
  • World Tourism Day - 203 days away

============================================================
📧 Connecting to smtp-mail.outlook.com...
🔐 Authenticating...
✉️  Sending email...
✓ Email sent successfully!
============================================================
```

## Sample Email HTML (What You'll Receive)

### Email Header
```
FROM: your-email@outlook.com
TO: recipient@gmail.com
SUBJECT: 🎉 Upcoming Important Days - Next 15 Days
```

### Email Body (Visual)

```
═════════════════════════════════════════════════════════════
    🎉 IMPORTANT EVENTS REMINDER
    
    Don't miss these important celebrations and observances
═════════════════════════════════════════════════════════════

📋 UPCOMING EVENTS (NEXT 15 DAYS)

┌─────────────────────────────────────────────────────────────┐
│ 🎀 INTERNATIONAL WOMEN'S DAY                                │
│                                                             │
│ 📅 March 08, 2026                          [In 5 days]     │
│                                                             │
│ Celebrating the social, economic, cultural and political  │
│ achievement of women                                      │
│                                                             │
│ Category: International                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 💧 WORLD WATER DAY                                          │
│                                                             │
│ 📅 March 22, 2026                        [In 19 days]      │
│                                                             │
│ Focusing on the importance of freshwater and advocating  │
│ for sustainable management of water resources            │
│                                                             │
│ Category: International                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 🏛️ WORLD HERITAGE DAY                                       │
│                                                             │
│ 📅 April 18, 2026                        [In 46 days]      │
│                                                             │
│ Raising awareness about the diversity of cultural        │
│ heritage and efforts needed to protect and conserve it   │
│                                                             │
│ Category: International                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 🌍 EARTH DAY                                                │
│                                                             │
│ 📅 April 22, 2026                        [In 50 days]      │
│                                                             │
│ Environmental awareness and action for a healthy planet  │
│                                                             │
│ Category: International                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 🏭 INTERNATIONAL LABOUR DAY                                 │
│                                                             │
│ 📅 May 01, 2026                          [In 54 days]      │
│                                                             │
│ Celebrating the achievements and contributions of workers│
│ and their trade unions                                    │
│                                                             │
│ Category: International                                   │
└─────────────────────────────────────────────────────────────┘

═════════════════════════════════════════════════════════════
Events Reminder System
Generated on April 06, 2026 at 02:30 PM

You are receiving this email because you are subscribed to 
events notifications.
═════════════════════════════════════════════════════════════
```

## Sample config.json

```json
{
  "email": {
    "smtp_server": "smtp-mail.outlook.com",
    "smtp_port": 587,
    "sender_email": "sanath@outlook.com",
    "sender_password": "xyzabc1234defghij",
    "recipient_email": "sanath@gmail.com",
    "subject": "🎉 Upcoming Important Days - Next 15 Days"
  },
  "settings": {
    "days_ahead": 15,
    "send_daily": true,
    "send_time": "09:00"
  }
}
```

## Sample events.json (First 5 Events)

```json
{
  "events": [
    {
      "id": 1,
      "name": "New Year's Day",
      "date": "01-01",
      "description": "Celebration of the beginning of the new year",
      "category": "International",
      "color": "#FF6B6B"
    },
    {
      "id": 2,
      "name": "International Women's Day",
      "date": "03-08",
      "description": "Celebrating the social, economic, cultural and political achievement of women",
      "category": "International",
      "color": "#FF69B4"
    },
    {
      "id": 3,
      "name": "International Men's Day",
      "date": "11-19",
      "description": "Celebrating positive male role models and highlighting men's contribution to community and society",
      "category": "International",
      "color": "#4169E1"
    },
    {
      "id": 4,
      "name": "World Wildlife Day",
      "date": "03-03",
      "description": "Celebrating the world's wild fauna and flora, raising awareness about wildlife conservation",
      "category": "International",
      "color": "#228B22"
    },
    {
      "id": 5,
      "name": "World Water Day",
      "date": "03-22",
      "description": "Focusing on the importance of freshwater and advocating for sustainable management of water resources",
      "category": "International",
      "color": "#1E90FF"
    }
  ]
}
```

## Example: Adding a Custom Event

To add "Company Foundation Day", add to events.json:

```json
{
  "id": 21,
  "name": "Company Foundation Day",
  "date": "05-15",
  "description": "Celebrating the founding of our amazing company and team",
  "category": "Corporate",
  "color": "#0066FF"
}
```

Result: Email will now include this on May 15 (if within 15 days).

## Example: Changing Days Ahead

### Default: 15 days
```json
"days_ahead": 15
```
Shows events in next 15 days

### Alternative: 7 days (weekly)
```json
"days_ahead": 7
```
Shows events in next 7 days

### Alternative: 30 days (monthly)
```json
"days_ahead": 30
```
Shows events in next 30 days

### Alternative: 365 days (yearly)
```json
"days_ahead": 365
```
Shows events in next 365 days

## Example: Schedule with Cron (Daily 9 AM)

```bash
crontab -e
```

Add:
```cron
0 9 * * * cd /Users/sanathsadiga/eventsreminder && python3 reminder.py >> logs/reminder.log 2>&1
```

Result: Email sent every day at 9:00 AM

## Example: View Logs

```bash
tail -f logs/reminder.log
```

Output:
```
2026-04-06 09:00:00 - INFO - 🚀 Events Reminder Started
2026-04-06 09:00:00 - INFO - ============================================================
2026-04-06 09:00:00 - INFO - ✓ Configuration loaded successfully
2026-04-06 09:00:00 - INFO - ✓ Loaded 20 events
2026-04-06 09:00:00 - INFO - ✓ Found 5 events in the next 15 days
2026-04-06 09:00:00 - INFO - 
2026-04-06 09:00:00 - INFO - 📌 Events found: 5
2026-04-06 09:00:00 - INFO -   • International Women's Day - 5 days away
2026-04-06 09:00:00 - INFO -   • World Water Day - 19 days away
2026-04-06 09:00:00 - INFO - 
2026-04-06 09:00:00 - INFO - ============================================================
2026-04-06 09:00:00 - INFO - 📧 Connecting to smtp-mail.outlook.com...
2026-04-06 09:00:00 - INFO - 🔐 Authenticating...
2026-04-06 09:00:00 - INFO - ✉️  Sending email...
2026-04-06 09:00:00 - INFO - ✓ Email sent successfully!
2026-04-06 09:00:00 - INFO - ============================================================
```

## Example: Setup Wizard Output

```bash
python3 setup.py
```

Interaction:
```
============================================================
🎉 Events Reminder - Setup Wizard
============================================================

📧 EMAIL CONFIGURATION
────────────────────────────────────────────────────────────
Enter your email address (outlook/gmail): sanath@outlook.com
Enter your app password (NOT your account password): xyzabc1234defghij
Enter recipient email address: sanath@gmail.com

✓ Using Outlook (smtp-mail.outlook.com:587)

⚙️  SETTINGS
────────────────────────────────────────────────────────────
How many days ahead to check for events? (default: 15): 15
What time to send emails? (HH:MM, default: 09:00): 09:00

============================================================
✓ Setup Complete!
============================================================

Configuration Summary:
  • Email: sanath@outlook.com
  • Provider: Outlook
  • Days Ahead: 15
  • Send Time: 09:00

📌 Next Steps:
  1. Run: python3 reminder.py
  2. Or schedule with cron for daily execution

For more info, see README.md
```

## Example: Running on Multiple Days

Same script can send different emails on different days based on upcoming events:

**April 3**: Includes World Wildlife Day
**April 8**: Includes International Women's Day, World Water Day, World Wildlife Day
**April 18**: Includes World Heritage Day, Earth Day, etc.
**April 22**: Includes Earth Day, International Labour Day

The app automatically finds what's coming in the next 15 days and sends relevant info.

## Example: Mobile Email View

Same email viewed on phone will:
- Stack vertically
- Show full width (responsive)
- Keep colors and formatting
- Display properly on Gmail, Apple Mail, Outlook mobile

## Example: Error Handling

If something goes wrong:

```
✗ SMTP Authentication failed. Check your email and password.
```

Or:

```
✗ Error sending email: [SSL: CERTIFICATE_VERIFY_FAILED]
```

Or:

```
⚠️  No upcoming events in the next 15 days
```

All errors logged with helpful messages!

---

**Ready to use!** Start with `python3 setup.py` 🚀
