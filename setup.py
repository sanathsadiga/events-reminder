#!/usr/bin/env python3
"""
Setup wizard for Events Reminder configuration
"""

import json
import os
from pathlib import Path

def setup_wizard():
    """Interactive setup for first-time configuration"""
    print("\n" + "="*60)
    print("🎉 Events Reminder - Setup Wizard")
    print("="*60 + "\n")
    
    # Email Configuration
    print("📧 EMAIL CONFIGURATION")
    print("-" * 60)
    
    sender_email = input("Enter your email address (outlook/gmail): ").strip()
    sender_password = input("Enter your app password (NOT your account password): ").strip()
    recipient_email = input("Enter recipient email address: ").strip()
    
    # Determine SMTP based on email provider
    if "@outlook.com" in sender_email or "@hotmail.com" in sender_email:
        smtp_server = "smtp-mail.outlook.com"
        smtp_port = 587
        provider = "Outlook"
    elif "@gmail.com" in sender_email:
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        provider = "Gmail"
    else:
        smtp_server = input("Enter SMTP server: ").strip()
        smtp_port = int(input("Enter SMTP port (usually 587): ").strip())
        provider = "Custom"
    
    print(f"\n✓ Using {provider} ({smtp_server}:{smtp_port})")
    
    # Settings Configuration
    print("\n⚙️  SETTINGS")
    print("-" * 60)
    
    days_ahead_input = input("How many days ahead to check for events? (default: 15): ").strip()
    days_ahead = int(days_ahead_input) if days_ahead_input.isdigit() else 15
    
    send_time = input("What time to send emails? (HH:MM, default: 09:00): ").strip()
    if not send_time or ":" not in send_time:
        send_time = "09:00"
    
    # Create config dictionary
    config = {
        "email": {
            "smtp_server": smtp_server,
            "smtp_port": smtp_port,
            "sender_email": sender_email,
            "sender_password": sender_password,
            "recipient_email": recipient_email,
            "subject": "🎉 Upcoming Important Days - Next 15 Days"
        },
        "settings": {
            "days_ahead": days_ahead,
            "send_daily": True,
            "send_time": send_time
        }
    }
    
    # Save configuration
    config_path = Path(__file__).parent / 'config.json'
    
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"\n✓ Configuration saved to {config_path}")
    except Exception as e:
        print(f"\n✗ Error saving configuration: {e}")
        return False
    
    print("\n" + "="*60)
    print("✓ Setup Complete!")
    print("="*60)
    print(f"\nConfiguration Summary:")
    print(f"  • Email: {sender_email}")
    print(f"  • Provider: {provider}")
    print(f"  • Days Ahead: {days_ahead}")
    print(f"  • Send Time: {send_time}")
    
    print("\n📌 Next Steps:")
    print("  1. Run: python3 reminder.py")
    print("  2. Or schedule with cron for daily execution")
    print("\nFor more info, see README.md")
    
    return True


if __name__ == '__main__':
    try:
        setup_wizard()
    except KeyboardInterrupt:
        print("\n\n✗ Setup cancelled by user")
        exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        exit(1)
