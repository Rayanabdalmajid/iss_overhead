# ISS Overhead Notifier

A Python script that emails you when the International Space Station is passing over your city at night, so you can go outside and look up.

## How it works
1. Gets the ISS's current position from an ISS location API.
2. Checks whether it is close to your latitude and longitude.
3. Gets today's sunrise and sunset times for your location and checks whether it is currently dark.
4. If both are true, it sends you an email with the subject "Look up!"

## Requirements
- Python 3
- The requests library
- smtplib
- An email account that allows sending through SMTP (such as Gmail with an app password)

## Setup
1. Clone this repository.
2. Add your latitude and longitude.
3. Add your email address and app password.
4. Run the script. It can also be scheduled to run every day at 9 AM UTC time.
