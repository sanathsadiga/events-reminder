#!/usr/bin/env python3
"""
Schedule helper for Events Reminder
Helps set up cron jobs or scheduled tasks
"""

import os
import platform
import subprocess
from pathlib import Path

def get_project_path():
    """Get the absolute project path"""
    return str(Path(__file__).parent.absolute())

def setup_cron_macos_linux():
    """Setup cron job on macOS/Linux"""
    project_path = get_project_path()
    
    print("\n📅 Setting up Cron Job (macOS/Linux)")
    print("=" * 60)
    
    hour = input("What hour to run? (0-23, default: 9): ").strip()
    hour = hour if hour.isdigit() and 0 <= int(hour) <= 23 else "9"
    
    minute = input("What minute? (0-59, default: 0): ").strip()
    minute = minute if minute.isdigit() and 0 <= int(minute) <= 59 else "0"
    
    # Create logs directory if it doesn't exist
    logs_path = Path(project_path) / "logs"
    logs_path.mkdir(exist_ok=True)
    
    # Cron expression
    cron_job = f"{minute} {hour} * * * cd {project_path} && python3 reminder.py >> {project_path}/logs/reminder.log 2>&1"
    
    print(f"\n📝 Cron job to add:")
    print(f"  {cron_job}")
    
    print("\n📋 To add this to your crontab:")
    print(f"  1. Open: crontab -e")
    print(f"  2. Add the above line")
    print(f"  3. Save (usually Ctrl+X, then Y, then Enter)")
    
    print(f"\n📂 Logs will be saved to: {project_path}/logs/reminder.log")
    print(f"View logs with: tail -f {project_path}/logs/reminder.log")

def setup_launchd_macos():
    """Setup launchd service on macOS"""
    project_path = get_project_path()
    
    print("\n🍎 Setting up macOS Launch Agent (Alternative to Cron)")
    print("=" * 60)
    
    service_name = "com.eventsreminder.daily"
    plist_path = Path.home() / "Library" / "LaunchAgents" / f"{service_name}.plist"
    
    hour = input("What hour to run? (0-23, default: 9): ").strip()
    hour = int(hour) if hour.isdigit() and 0 <= int(hour) <= 23 else 9
    
    minute = input("What minute? (0-59, default: 0): ").strip()
    minute = int(minute) if minute.isdigit() and 0 <= int(minute) <= 59 else 0
    
    plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>{service_name}</string>
    
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>{project_path}/reminder.py</string>
    </array>
    
    <key>WorkingDirectory</key>
    <string>{project_path}</string>
    
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>{hour}</integer>
        <key>Minute</key>
        <integer>{minute}</integer>
    </dict>
    
    <key>StandardOutPath</key>
    <string>{project_path}/logs/reminder.log</string>
    
    <key>StandardErrorPath</key>
    <string>{project_path}/logs/reminder.log</string>
    
    <key>RunAtLoad</key>
    <true/>
</dict>
</plist>
"""
    
    print(f"\n📝 Create LaunchAgent plist file:")
    print(f"  Path: {plist_path}")
    
    confirm = input("\nCreate and install this LaunchAgent? (y/n): ").lower().strip()
    
    if confirm == 'y':
        try:
            # Create LaunchAgents directory if it doesn't exist
            plist_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Write plist file
            with open(plist_path, 'w') as f:
                f.write(plist_content)
            
            # Load the plist
            subprocess.run(['launchctl', 'load', str(plist_path)], check=True)
            
            print(f"\n✓ LaunchAgent installed successfully!")
            print(f"  Service will run daily at {hour:02d}:{minute:02d}")
            
            print(f"\n💡 Helpful commands:")
            print(f"  View status: launchctl list | grep {service_name}")
            print(f"  View logs: tail -f {project_path}/logs/reminder.log")
            print(f"  Uninstall: launchctl unload {plist_path}")
            
        except Exception as e:
            print(f"\n✗ Error installing LaunchAgent: {e}")
    else:
        print("\nManual installation instructions:")
        print(f"  1. Create file: {plist_path}")
        print(f"  2. Copy-paste the content shown above")
        print(f"  3. Run: launchctl load {plist_path}")

def main():
    """Main menu"""
    print("\n" + "="*60)
    print("📅 Events Reminder - Scheduling Setup")
    print("="*60)
    
    system = platform.system()
    
    if system == "Darwin":  # macOS
        print("\n🍎 macOS Detected")
        print("\nOptions:")
        print("  1. Setup with Cron (standard, works with any system)")
        print("  2. Setup with LaunchAgent (macOS native, recommended)")
        print("  3. Exit")
        
        choice = input("\nChoose option (1-3): ").strip()
        
        if choice == "1":
            setup_cron_macos_linux()
        elif choice == "2":
            setup_launchd_macos()
        else:
            print("Exiting...")
    
    elif system in ["Linux", "Unix"]:
        print("\n🐧 Linux/Unix Detected")
        setup_cron_macos_linux()
    
    elif system == "Windows":
        print("\n🪟 Windows Detected")
        print("\nUse Windows Task Scheduler:")
        print("  1. Open Task Scheduler")
        print("  2. Create Basic Task")
        print("  3. Name: Events Reminder")
        print("  4. Trigger: Daily at desired time")
        print("  5. Action: Start program")
        print(f"  6. Program: python3")
        print(f"  7. Arguments: {get_project_path()}/reminder.py")
    
    print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    main()
