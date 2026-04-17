# is-live

small way to check if im live on youtube on a rpi pico 

sadly this does need a google cloud project to make the api key, thankfully this was a lot less painful than it was in the past 

@the_runofff channel_id = https://www.youtube.com/channel/UCnKJ-ERcOd3wTpG7gA5OI_g/

secrets.py needs:
```
YOUTUBE_API_KEY = ...
WIFI_SSID = ...
WIFI_PASSWORD = ...
```
copy secrets.py and main.py to rpi pico w 

```
mpremote connect auto fs cp main.py :
mpremote connect auto soft-reset
mpremote connect auto repl
```

on boot, main.py should run 