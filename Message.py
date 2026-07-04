# Download the helper library from https://www.twilio.com/docs/python/install
import os
from twilio.rest import Client

# Find your Account SID and Auth Token at twilio.com/console
# and set the environment variables. See http://twil.io/secure
account_sid = "YOUR_TWILIO_ACCOUNT_SID"
auth_token = "YOUR_TWILIO_AUTH_TOKEN"
client = Client(account_sid, auth_token)

def send_sms(message):
    try:
        message = client.messages.create(
            body=str(message),
            from_="+14015371351",
            to="+919047952092",
        )
        return message
    except Exception as e:
        print("Exception",e)
        return ""
# print(message)
if __name__ == "__main__":
    send_sms("Detected")



    "Modify  to, from, auth_token,account_sid"