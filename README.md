# Edit-time-in-tg
Add your time to your name with chat automation

How to install:
Create a bot in @botfather
Then in the bot settings:
Bot settings -> secretary mode -> turn on
In file edit time.py:
In the BOT_TOKEN line, write the bot token.
In line 20: def get_current_name() -> str:
    now = datetime.now(EKB_TZ).strftime("%H:%M")
    return f"Your Nick [{now}]" - enter your nickname
EKB_TZ = timezone(timedelta(hours=5)) - enter you gmt+
There is a profile in Telegram There's chat automation. Enter the bot's username and allow editing of the profile.
Download requirements.txt (pip install -r requirements.txt) and you're done!
