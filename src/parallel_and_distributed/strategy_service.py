import paho.mqtt.client as mqtt
from paho.mqtt.enums import CallbackAPIVersion

import pika

# def on_message(client, userdata, message):
#     print(message.payload)

# def on_connect(client, message, mid, reason_code, properties):
#     if reason_code.is_failure:
#         print("Failed to connect")
#     else:
#         client.subscribe("#")


# client = mqtt.Client(CallbackAPIVersion.VERSION2)

# client.on_message = on_message
# client.on_connect = on_connect

# client.connect("localhost")
# client.loop_forever()

# connect to the broker
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# create the queue and send orders
channel.queue_declare(queue='service_orders', durable=True, arguments={'x-queue-type': 'quorum'})
channel.basic_publish(exchange='',
                      routing_key='service_orders',
                      body='LIQUIFY AND BUY')

print("[x] Sent order 'BUY'") # profit

connection.close()
