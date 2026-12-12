import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion

def on_message(client, userdata, message):
    print(message.payload)

def on_connect(client, message, mid, reason_code, properties):
    if reason_code.is_failure:
        print("Failed to connect")
    else:
        client.subscribe("#")


client = mqtt.Client(CallbackAPIVersion.VERSION2)

client.on_message = on_message
client.on_connect = on_connect

client.connect("localhost")
client.loop_forever()
