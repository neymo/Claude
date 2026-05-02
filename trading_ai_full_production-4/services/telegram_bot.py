import os,requests,time
TOKEN=os.getenv("TG_BOT_TOKEN")
CHAT=os.getenv("TG_CHAT_ID")
URL=f"https://api.telegram.org/bot{TOKEN}"
def send(m): requests.post(f"{URL}/sendMessage",json={"chat_id":CHAT,"text":m})
send("System started")
while True: time.sleep(60)
