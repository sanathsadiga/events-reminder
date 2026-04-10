#!/usr/bin/env python3
"""
Events Reminder - Send email notifications for upcoming important events
"""

import json
import smtplib
import logging
from datetime import datetime, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class EventsReminder:
    def __init__(self, config_path='config.json', events_path='events.json'):
        """Initialize the Events Reminder"""
        self.config_path = config_path
        self.events_path = events_path
        self.config = self.load_config()
        self.events = self.load_events()
    
    def load_config(self):
        """Load configuration from JSON file"""
        try:
            with open(self.config_path, 'r') as f:
                config = json.load(f)
            logger.info("✓ Configuration loaded successfully")
            return config
        except FileNotFoundError:
            logger.error(f"✗ Config file not found: {self.config_path}")
            raise
        except json.JSONDecodeError:
            logger.error(f"✗ Invalid JSON in config file")
            raise
    
    def load_events(self):
        """Load events from JSON file"""
        try:
            with open(self.events_path, 'r') as f:
                data = json.load(f)
            logger.info(f"✓ Loaded {len(data['events'])} events")
            return data['events']
        except FileNotFoundError:
            logger.error(f"✗ Events file not found: {self.events_path}")
            raise
        except json.JSONDecodeError:
            logger.error(f"✗ Invalid JSON in events file")
            raise
    
    def get_upcoming_events(self, days_ahead=15):
        """Get events for the next N days"""
        today = datetime.now().date()  # Use only the date part, not the time
        upcoming = []
        
        for event in self.events:
            # Parse event date (format: MM-DD)
            try:
                month, day = map(int, event['date'].split('-'))
                event_date = datetime(today.year, month, day).date()
                
                # If event date is in the past this year, check next year
                if event_date < today:
                    event_date = datetime(today.year + 1, month, day).date()
                
                # Check if event is within the next N days
                days_until = (event_date - today).days
                if 0 <= days_until <= days_ahead:
                    event_copy = event.copy()
                    event_copy['days_until'] = days_until
                    event_copy['event_date'] = datetime.strptime(f"{event_date.month:02d}-{event_date.day:02d}", "%m-%d").strftime('%B %d, %Y').replace(f"1900", str(event_date.year))
                    # Simpler approach:
                    event_copy['event_date'] = event_date.strftime('%B %d, %Y')
                    upcoming.append(event_copy)
            except (ValueError, IndexError):
                logger.warning(f"✗ Invalid date format for event: {event['name']}")
                continue
        
        # Sort by days until event
        upcoming.sort(key=lambda x: x['days_until'])
        logger.info(f"✓ Found {len(upcoming)} events in the next {days_ahead} days")
        return upcoming
    
    def generate_email_template(self, events):
        """Generate beautiful HTML email template"""
        if not events:
            events_html = "<p style='color: #666; text-align: center; font-size: 14px;'>No upcoming events in the next 15 days.</p>"
        else:
            events_html = ""
            for event in events:
                days_label = "Today" if event['days_until'] == 0 else (
                    "Tomorrow" if event['days_until'] == 1 else f"In {event['days_until']} days"
                )
                
                events_html += f"""
                <div style="background-color: {event['color']}15; border-left: 4px solid {event['color']}; padding: 15px; margin: 12px 0; border-radius: 4px;">
                    <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 8px;">
                        <h3 style="margin: 0; color: {event['color']}; font-size: 18px;">
                            {event['name']}
                        </h3>
                        <span style="background-color: {event['color']}; color: white; padding: 4px 10px; border-radius: 20px; font-size: 12px; font-weight: bold;">
                            {days_label}
                        </span>
                    </div>
                    <p style="color: #666; margin: 8px 0; font-size: 13px;">
                        📅 {event['event_date']}
                    </p>
                    <p style="color: #666; margin: 8px 0; font-size: 13px;">
                        {event['description']}
                    </p>
                    <p style="color: {event['color']}; margin: 8px 0; font-size: 12px; font-weight: bold;">
                        Category: {event['category']}
                    </p>
                </div>
                """
        
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    margin: 0;
                    padding: 0;
                }}
                table {{
                    border-collapse: collapse;
                    width: 100%;
                }}
            </style>
        </head>
        <body>
            <table width="100%" style="background-color: #f5f5f5; padding: 20px 0;">
                <tr>
                    <td align="center" style="padding: 20px;">
                        <table width="600" style="background-color: white; border: 1px solid #ddd;">
                            <tr>
                                <td style="background-color: #667eea; padding: 30px 20px; text-align: center;">
                                    <h1 style="color: #333333 !important; margin: 0; font-size: 28px; font-weight: 600;">🎉 Important Events Reminder</h1>
                                    <p style="color: #555555 !important; margin: 8px 0 0 0; font-size: 14px;">Don't miss these important celebrations and observances</p>
                                </td>
                            </tr>
                            <tr>
                                <td style="padding: 30px 20px;">
                                    <div style="font-size: 16px; color: #667eea; font-weight: 600; margin-bottom: 20px; padding-bottom: 10px; border-bottom: 2px solid #f0f0f0;">📋 Upcoming Events (Next 15 Days)</div>
                                    <div>
                                        {events_html}
                                    </div>
                                </td>
                            </tr>
                            <tr>
                                <td style="background-color: #f9f9f9; padding: 20px; text-align: center; border-top: 1px solid #eee; font-size: 12px; color: #555;">
                                    <p style="margin: 8px 0; color: #555 !important;"><strong>Events Reminder System</strong></p>
                                    <p style="margin: 8px 0; color: #555 !important;">Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
                                    <p style="margin-top: 12px; color: #888 !important;">You are receiving this email because you are subscribed to events notifications.</p>
                                </td>
                            </tr>
                        </table>
                    </td>
                </tr>
            </table>
        </body>
        </html>
        """
        
        return html_template
    
    def send_email(self, events):
        """Send email with upcoming events"""
        try:
            email_config = self.config['email']
            
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = email_config['subject']
            msg['From'] = email_config['sender_email']
            msg['To'] = email_config['recipient_email']
            
            # Generate HTML content
            html_content = self.generate_email_template(events)
            
            # Attach HTML
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            # Send email via Outlook SMTP
            logger.info(f"📧 Connecting to {email_config['smtp_server']}...")
            server = smtplib.SMTP(email_config['smtp_server'], email_config['smtp_port'])
            server.starttls()
            
            logger.info("🔐 Authenticating...")
            server.login(email_config['sender_email'], email_config['sender_password'])
            
            logger.info("✉️  Sending email...")
            server.send_message(msg)
            server.quit()
            
            logger.info("✓ Email sent successfully!")
            return True
        
        except smtplib.SMTPAuthenticationError:
            logger.error("✗ SMTP Authentication failed. Check your email and password.")
            return False
        except smtplib.SMTPException as e:
            logger.error(f"✗ SMTP error occurred: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"✗ Error sending email: {str(e)}")
            return False
    
    def run(self):
        """Main execution method"""
        logger.info("=" * 50)
        logger.info("🚀 Events Reminder Started")
        logger.info("=" * 50)
        
        days_ahead = self.config['settings']['days_ahead']
        upcoming_events = self.get_upcoming_events(days_ahead)
        
        if upcoming_events:
            logger.info(f"\n📌 Events found: {len(upcoming_events)}")
            for event in upcoming_events:
                logger.info(f"  • {event['name']} - {event['days_until']} days away")
            
            logger.info("\n" + "=" * 50)
            success = self.send_email(upcoming_events)
            logger.info("=" * 50)
            
            return success
        else:
            logger.warning("⚠️  No upcoming events in the next 15 days")
            return True


def main():
    """Main entry point"""
    try:
        reminder = EventsReminder()
        reminder.run()
    except Exception as e:
        logger.error(f"✗ Fatal error: {str(e)}")
        exit(1)


if __name__ == '__main__':
    main()
