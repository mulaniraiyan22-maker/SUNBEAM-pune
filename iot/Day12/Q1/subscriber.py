import paho.mqtt.client as mqtt
import mysql.connector

def insert_into_db(sensor_type, value):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="raiyan@123",  # Replace with your MySQL password
        database="my_iot_application"
    )
    cursor = conn.cursor()
    query = "INSERT INTO smart_home_sensors (sensor_type, sensor_value) VALUES (%s, %s)"
    cursor.execute(query, (sensor_type, float(value)))
    conn.commit()
    cursor.close()
    conn.close()

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker")
    client.subscribe("sensor/ldr")
    client.subscribe("sensor/lm35")

def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()
    print(f"Received {payload} from {topic}")
    
    sensor_type = "LDR" if topic == "sensor/ldr" else "LM35"
    insert_into_db(sensor_type, payload)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883)
client.loop_forever()
