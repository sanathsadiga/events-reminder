# 📧 Email Template Preview

## What You'll Receive

The application sends a beautifully formatted HTML email that looks like this:

---

## Visual Layout

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │                                                   │  │
│  │  🎉 IMPORTANT EVENTS REMINDER                    │  │
│  │  Don't miss these important celebrations         │  │
│  │                                                   │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  📋 UPCOMING EVENTS (NEXT 15 DAYS)                     │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │ 🎀 INTERNATIONAL WOMEN'S DAY                      │  │
│  │ 📅 March 08, 2026                                │  │
│  │ Celebrating the social, economic, cultural and  │  │
│  │ political achievement of women                  │  │
│  │ Category: International          [In 5 days]    │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │ 💧 WORLD WATER DAY                               │  │
│  │ 📅 March 22, 2026                                │  │
│  │ Focusing on the importance of freshwater and    │  │
│  │ advocating for sustainable management of water  │  │
│  │ Category: International          [In 19 days]   │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ┌───────────────────────────────────────────────────┐  │
│  │ 🏛️ WORLD HERITAGE DAY                            │  │
│  │ 📅 April 18, 2026                                │  │
│  │ Raising awareness about the diversity of        │  │
│  │ cultural heritage and efforts needed to protect │  │
│  │ Category: International          [In 46 days]   │  │
│  └───────────────────────────────────────────────────┘  │
│                                                         │
│  ...and more events...                                 │
│                                                         │
│  ────────────────────────────────────────────────────  │
│  Events Reminder System                               │
│  Generated on April 06, 2026 at 09:30 AM             │
│                                                         │
│  You are receiving this email because you are       │
│  subscribed to events notifications.                 │
│  ────────────────────────────────────────────────────  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## HTML Features

### Color Coding
Each event type has its own color:
- 🎀 International Women's Day: Pink (#FF69B4)
- 🌍 World Wildlife Day: Green (#228B22)
- 💧 World Water Day: Blue (#1E90FF)
- 🏛️ World Heritage Day: Gold (#DAA520)
- 🌍 Earth Day: Green (#228B22)
- 🇮🇳 Independence Day: Orange (#FF9933)
- And more...

### Responsive Design
- Mobile-friendly layout
- Works on all email clients
- Desktop and mobile optimized
- Beautiful gradients and shadows

### Information Shown
For each event:
1. **Event Name** - Large, color-coded title
2. **Days Until** - Badge showing "Today", "Tomorrow", or "In X days"
3. **Date** - Full formatted date (e.g., March 08, 2026)
4. **Description** - What the event celebrates
5. **Category** - Type of event (International, National, etc.)

## Email Styling Details

### Header
```
Background: Gradient (Purple → Dark Purple)
Color: White
Text: "🎉 Important Events Reminder"
Subtitle: "Don't miss these important celebrations and observances"
```

### Event Cards
```
Background: Light tint of event color (e.g., pink tinted white for women's day)
Left Border: 4px solid event color
Padding: 15px
Spacing: 12px between cards
Corner Radius: 4px rounded
```

### Badge (Days Until)
```
Background: Event color (solid)
Text: White, bold, small
Padding: 4px 10px
Shape: Rounded pill shape (border-radius: 20px)
Examples:
  - "Today" - appears same day
  - "Tomorrow" - appears 1 day away
  - "In 5 days" - appears 5 days away
```

### Footer
```
Background: Light gray (#f9f9f9)
Text: Small, gray (#888)
Border-top: 1px solid light gray
Contains timestamp when email was generated
```

## Example Emails by Season

### Spring (April)
```
📋 Upcoming Events (Next 15 Days)
• International Women's Day
• World Water Day  
• World Heritage Day
• Earth Day
• International Labour Day
```

### Summer (June-July)
```
📋 Upcoming Events (Next 15 Days)
• Environment Day
• International Yoga Day
• World Tourism Day
```

### Fall (September-October)
```
📋 Upcoming Events (Next 15 Days)
• World Tourism Day
• World Food Day
• Gandhi Jayanti
• Human Rights Day (coming)
```

### Winter (December-January)
```
📋 Upcoming Events (Next 15 Days)
• Christmas Day
• Human Rights Day
• New Year's Day
• International Education Day
```

## Customization Examples

### Change Email Styling

In `reminder.py`, modify the `generate_email_template()` function:

```python
# Change header color from purple to blue
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
↓
background: linear-gradient(135deg, #0066FF 0%, #00AAFF 100%);

# Change font
font-family: 'Segoe UI', ...
↓
font-family: 'Arial', sans-serif;

# Change spacing
padding: 30px 20px;
↓
padding: 40px 30px;
```

### Add Your Company Logo

```python
# Add to header section:
<img src="your-logo-url" width="100" alt="Logo">
```

### Change Subject Line

In `config.json`:
```json
"subject": "🎉 Upcoming Important Days - Next 15 Days"
↓
"subject": "📅 Your Custom Subject Here"
```

## Testing the Template

To see how the email will look:

1. Run: `python3 reminder.py`
2. Check your inbox
3. View on desktop and mobile
4. Test with different email clients (Gmail, Outlook, Apple Mail, etc.)

## Mobile View

The email is designed to look great on phones:
- Single column layout
- Readable font sizes
- Tap-friendly buttons and links
- Proper spacing on small screens

## Accessibility

The template includes:
- Semantic HTML structure
- Color contrast for readability
- Alt text for images (if added)
- Plain text fallback (though HTML is primary)

---

**Next Step:** Configure and run `python3 setup.py` to get started! 🚀
