import time
import pywhatkit

def send_alert(phone_number: str, msg: str = "You are distracted, please drive safely!"):
    try:
        pywhatkit.sendwhatmsg_instantly(phone_no=phone_number, message=msg, tab_close=True)
        time.sleep(3)
        return True
    except Exception as e:
        print("WhatsApp Alert Error:", e)
        return False
