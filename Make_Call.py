# Download the helper library from https://www.twilio.com/docs/python/install
import os
from twilio.rest import Client

# Find your Account SID and Auth Token at twilio.com/console
# and set the environment variables. See http://twil.io/secure
account_sid = "YOUR_TWILIO_ACCOUNT_SID"
auth_token = "YOUR_TWILIO_AUTH_TOKEN"
client = Client(account_sid, auth_token)

call = client.calls.create(
    from_="+14015371351",
     to="+919047952092",
    url="http://demo.twilio.com/docs/voice.xml",
)

print(call.sid)



