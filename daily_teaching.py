#!/usr/bin/env python3
"""
Daily Teaching from Thich Nhat Hanh
Sends a daily mindfulness teaching via SMS
"""

import os
import json
import random
from datetime import datetime
from twilio.rest import Client
from pathlib import Path

class DailyTeachingSender:
    def __init__(self, config_path="config.json"):
        """Initialize the daily teaching sender with configuration."""
        self.config_path = Path(config_path)
        self.config = self.load_config()
        self.teachings = self.load_teachings()

        # Initialize Twilio client
        self.client = Client(
            self.config['twilio_account_sid'],
            self.config['twilio_auth_token']
        )

    def load_config(self):
        """Load configuration from JSON file."""
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}\n"
                "Please create config.json with your Twilio credentials."
            )

        with open(self.config_path, 'r') as f:
            return json.load(f)

    def load_teachings(self):
        """Load teachings from JSON file."""
        teachings_path = Path("teachings.json")
        if not teachings_path.exists():
            raise FileNotFoundError(
                "teachings.json not found. Please ensure the file exists."
            )

        with open(teachings_path, 'r') as f:
            data = json.load(f)
            return data['teachings']

    def get_daily_teaching(self):
        """Get a teaching for today based on day of year."""
        # Use day of year to ensure same teaching per day
        day_of_year = datetime.now().timetuple().tm_yday
        index = day_of_year % len(self.teachings)
        return self.teachings[index]

    def get_random_teaching(self):
        """Get a random teaching."""
        return random.choice(self.teachings)

    def send_sms(self, message):
        """Send SMS message via Twilio."""
        try:
            message = self.client.messages.create(
                body=message,
                from_=self.config['twilio_phone_number'],
                to=self.config['your_phone_number']
            )
            print(f"✓ Message sent successfully! SID: {message.sid}")
            return True
        except Exception as e:
            print(f"✗ Error sending message: {e}")
            return False

    def send_daily_teaching(self, use_random=False):
        """Send today's teaching via SMS."""
        if use_random:
            teaching = self.get_random_teaching()
        else:
            teaching = self.get_daily_teaching()

        # Format the message
        message = f"🙏 Daily Teaching from Thich Nhat Hanh 🙏\n\n{teaching}\n\n- Plum Village Tradition"

        print(f"Sending today's teaching ({datetime.now().strftime('%Y-%m-%d')}):")
        print(f"\n{teaching}\n")

        return self.send_sms(message)

def main():
    """Main function to send daily teaching."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Send daily teaching from Thich Nhat Hanh via SMS"
    )
    parser.add_argument(
        '--random',
        action='store_true',
        help='Send a random teaching instead of today\'s teaching'
    )
    parser.add_argument(
        '--test',
        action='store_true',
        help='Test mode: print teaching without sending SMS'
    )

    args = parser.parse_args()

    try:
        sender = DailyTeachingSender()

        if args.test:
            teaching = sender.get_random_teaching() if args.random else sender.get_daily_teaching()
            print(f"Test mode - Today's teaching:\n\n{teaching}")
        else:
            sender.send_daily_teaching(use_random=args.random)

    except FileNotFoundError as e:
        print(f"Error: {e}")
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}")
        return 1

    return 0

if __name__ == "__main__":
    exit(main())
