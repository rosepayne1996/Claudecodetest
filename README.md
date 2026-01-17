# Daily Teaching from Thich Nhat Hanh

Receive daily mindfulness teachings from Thich Nhat Hanh via SMS, following the Plum Village tradition.

## Overview

This Python application sends you a daily teaching from Thich Nhat Hanh via SMS using Twilio. The teachings rotate based on the day of year, ensuring you receive a different teaching each day while maintaining consistency.

## Features

- 68 authentic teachings from Thich Nhat Hanh
- Daily SMS delivery via Twilio
- Consistent daily rotation based on day of year
- Test mode for checking teachings without sending SMS
- Random teaching option
- Easy scheduling with cron

## Prerequisites

- Python 3.6 or higher
- A Twilio account (free trial available)
- A phone number capable of receiving SMS

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Twilio Account

1. Sign up for a free Twilio account at [https://www.twilio.com/try-twilio](https://www.twilio.com/try-twilio)
2. Get your Account SID and Auth Token from the Twilio Console
3. Get a Twilio phone number (free with trial account)

### 3. Configure the Application

1. Copy the example configuration file:
```bash
cp config.example.json config.json
```

2. Edit `config.json` with your credentials:
```json
{
  "twilio_account_sid": "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "twilio_auth_token": "your_auth_token_here",
  "twilio_phone_number": "+1234567890",
  "your_phone_number": "+1234567890"
}
```

**Important:** Never commit `config.json` to version control. It's already in `.gitignore`.

### 4. Test the Application

Test without sending SMS:
```bash
python daily_teaching.py --test
```

Send a test SMS:
```bash
python daily_teaching.py
```

Send a random teaching:
```bash
python daily_teaching.py --random
```

## Scheduling Daily Messages

### Using Cron (Linux/Mac)

1. Make the script executable:
```bash
chmod +x daily_teaching.py
```

2. Open crontab editor:
```bash
crontab -e
```

3. Add a line to run daily at 8:00 AM:
```
0 8 * * * cd /path/to/Claudecodetest && /usr/bin/python3 daily_teaching.py
```

Or for 7:00 AM:
```
0 7 * * * cd /path/to/Claudecodetest && /usr/bin/python3 daily_teaching.py
```

4. Save and exit. The cron daemon will now send your daily teaching automatically.

### Using Task Scheduler (Windows)

1. Open Task Scheduler
2. Create a new task
3. Set trigger to daily at your preferred time
4. Set action to run: `python C:\path\to\Claudecodetest\daily_teaching.py`

### Using launchd (macOS)

Create a plist file at `~/Library/LaunchAgents/com.dailyteaching.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.dailyteaching</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/path/to/Claudecodetest/daily_teaching.py</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>8</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
</dict>
</plist>
```

Then load it:
```bash
launchctl load ~/Library/LaunchAgents/com.dailyteaching.plist
```

## Usage Options

```
python daily_teaching.py [OPTIONS]

Options:
  --random    Send a random teaching instead of today's teaching
  --test      Test mode: print teaching without sending SMS
```

## The Teachings

The application includes 68 teachings from Thich Nhat Hanh covering themes such as:
- Mindful breathing
- Present moment awareness
- Compassion and understanding
- Walking meditation
- Interbeing
- Letting go
- Peace and happiness

## Troubleshooting

### Message not sending

1. Check your Twilio credentials in `config.json`
2. Verify your Twilio account is active
3. Check that both phone numbers are in correct format (e.g., +1234567890)
4. If using trial account, verify the recipient number is verified in Twilio

### Python not found

- Ensure Python 3 is installed: `python3 --version`
- Update the cron command to use the full path to Python

### Permission denied

```bash
chmod +x daily_teaching.py
```

## Cost Considerations

- Twilio trial accounts include free credits
- After trial, SMS costs approximately $0.0075 per message in the US
- Monthly cost for daily messages: approximately $0.23

## Customization

### Add Your Own Teachings

Edit `teachings.json` and add teachings to the `"teachings"` array:

```json
{
  "teachings": [
    "Your custom teaching here",
    "Another teaching"
  ]
}
```

### Change Message Format

Edit the `send_daily_teaching()` method in `daily_teaching.py` to customize the message format.

## About Thich Nhat Hanh and Plum Village

Thich Nhat Hanh (1926-2022) was a Vietnamese Buddhist monk, peace activist, and founder of the Plum Village tradition. His teachings emphasize mindfulness, peace, and compassion in daily life.

Learn more at [plumvillage.org](https://plumvillage.org)

## License

This project is created for personal spiritual practice. The teachings are attributed to Thich Nhat Hanh and the Plum Village tradition.

## Acknowledgments

Deep gratitude to Thich Nhat Hanh and the Plum Village community for their teachings and practice of mindfulness.
