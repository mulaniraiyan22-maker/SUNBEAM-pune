import paho.mqtt.client as mqtt
import time
import random

broker = "localhost"
port = 1883

client = mqtt.Client()
client.connect(broker, port)

try:
    for i in range(10):
        ldr_value = random.randint(200, 900)
        lm35_value = round(random.uniform(22.0, 35.0), 2)

        client.publish("sensor/ldr", ldr_value)
        print(f"Published to sensor/ldr: {ldr_value}")

        client.publish("sensor/lm35", lm35_value)
        print(f"Published to sensor/lm35: {lm35_value}")

        time.sleep(5)
except KeyboardInterrupt:
    client.disconnect()
