import time
import network
from machine import Pin

try:
    import requests
except ImportError:
    import urequests as requests

from secrets import WIFI_SSID, WIFI_PASSWORD, YOUTUBE_API_KEY

CHANNEL_ID = "UCnKJ-ERcOd3wTpG7gA5OI_g"
POLL_INTERVAL = 15

led = Pin("LED", Pin.OUT)


def led_on():
    led.on()


def led_off():
    led.off()


def blink(times=1, delay=0.15):
    for _ in range(times):
        led_on()
        time.sleep(delay)
        led_off()
        time.sleep(delay)


def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if wlan.isconnected():
        print("Wi-Fi already connected:", wlan.ifconfig())
        blink(2)
        return wlan

    print("Connecting to Wi-Fi...")
    wlan.connect(WIFI_SSID, WIFI_PASSWORD)

    start = time.time()
    while not wlan.isconnected():
        if time.time() - start > 20:
            raise RuntimeError("Wi-Fi connection timed out")
        time.sleep(0.5)

    print("Wi-Fi connected:", wlan.ifconfig())
    blink(3)
    return wlan


def check_status():
    url = (
        "https://www.googleapis.com/youtube/v3/search"
        "?part=snippet"
        "&channelId={channel_id}"
        "&eventType=live"
        "&type=video"
        "&maxResults=1"
        "&key={api_key}"
    ).format(channel_id=CHANNEL_ID, api_key=YOUTUBE_API_KEY)

    resp = None
    try:
        resp = requests.get(url)
        data = resp.json()

        if "error" in data:
            raise RuntimeError(str(data["error"]))

        items = data.get("items", [])

        if items:
            latest = items[0]
            title = latest.get("snippet", {}).get("title", "<untitled>")
            print("[LIVE]", title)
            led_on()
            return True

        print("[OFFLINE]")
        led_off()
        return False

    finally:
        if resp is not None:
            resp.close()


def main():
    print("Starting YouTube live checker...")
    connect_wifi()

    while True:
        try:
            check_status()
        except Exception as exc:
            print("Error:", exc)
            led_off()
            blink(5, 0.05)
        time.sleep(POLL_INTERVAL)


main()
