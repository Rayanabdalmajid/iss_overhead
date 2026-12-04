import requests
from datetime import datetime
import smtplib
import os

MY_LAT = 30.044420
MY_LONG = 31.235712

MY_EMAIL os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")

def is_iss_close():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()
    iss_lat = float(data["iss_position"]["latitude"])
    iss_long = float(data["iss_position"]["longitude"])

    if MY_LAT-5 <= iss_lat <= MY_LAT+5 and MY_LONG-5 <= iss_long <= MY_LONG+5:
        return True
    else:
        return False


def is_night():
    parameters= {
        "lat": MY_LAT,
        "lng": MY_LONG,
    }

    response = requests.get(url="https://api.sunrise-sunset.org/v2", params=parameters)
    response.raise_for_status()
    sunrise = int(response.json()["sunrise"].split("T")[1].split(":")[0])
    sunset = int(response.json()["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now().hour

    if sunrise >= time_now or sunset <= time_now:
        return True
    else:
        return False



if is_iss_close() and is_night():
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL,
                            to_addrs=MY_EMAIL,
                            msg="Subject:Look up\n\n The iss is above you!")
















