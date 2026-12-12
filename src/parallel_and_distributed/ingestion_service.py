import pandas as pd
import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion
from time import sleep


def on_publish(client, userdata, mid, reason_code, properties):
    print("Success")



df = pd.read_csv("./replay_data/btcusdt_spot_1m_2024-12.csv")

client = mqtt.Client(CallbackAPIVersion.VERSION2)

client.connect("localhost",1883,60)

client.on_publish = on_publish

client.loop_start()

for index,series in df.iterrows():

    client.publish(f"/market/{series["symbol"]}/tick",series["price"],qos=0)
    sleep(1)

client.loop_start()