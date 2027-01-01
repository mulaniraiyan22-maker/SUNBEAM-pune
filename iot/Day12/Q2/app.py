from flask import Flask, request, jsonify
import mysql.connector
import paho.mqtt.client as mqtt
from database import get_connection

app = Flask(__name__)

# MQTT publisher
pub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
pub_cli.connect("127.0.0.1")
pub_cli.loop_start()

# publish method status
def publish_status(method, status):
    msg = method + " : " + status
    pub_cli.publish("health/status", msg, qos=1)


# 1. Add user information
@app.route('/add', methods=['POST'])
def add():
    conn = None
    cursor = None
    try:
        data = request.get_json()

        conn = get_connection()
        cursor = conn.cursor()

        query = """INSERT INTO users
        (name, age, city, steps, pulse, oxygen, temperature)
        VALUES (%s, %s, %s, %s, %s, %s, %s)"""

        values = (
            data['name'],
            data['age'],
            data['city'],
            data['steps'],
            data['pulse'],
            data['oxygen'],
            data['temperature']
        )

        cursor.execute(query, values)
        conn.commit()

        publish_status("add", "success")
        return jsonify({"message": "User added successfully"})

    except Exception as e:
        publish_status("add", "failure")
        return jsonify({"error": str(e)}), 400

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 2. Display all users
@app.route('/all', methods=['GET'])
def all_users():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users")
        result = cursor.fetchall()

        publish_status("all", "success")
        return jsonify(result)

    except Exception as e:
        publish_status("all", "failure")
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 3. Display single user
@app.route('/info', methods=['GET'])
def info():
    conn = None
    cursor = None
    try:
        user_id = request.args.get('id')

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE id=%s",
            (user_id,)
        )

        result = cursor.fetchone()

        if result:
            publish_status("info", "success")
            return jsonify(result)

        publish_status("info", "failure")
        return jsonify({"message": "User not found"}), 404

    except Exception as e:
        publish_status("info", "failure")
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 4. Update city
@app.route('/update', methods=['PUT'])
def update():
    conn = None
    cursor = None
    try:
        data = request.get_json()

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE users SET city=%s WHERE id=%s",
            (data['city'], data['id'])
        )

        conn.commit()

        if cursor.rowcount == 0:
            publish_status("update", "failure")
            return jsonify({"message": "User not found or city unchanged"}), 404

        publish_status("update", "success")
        return jsonify({"message": "City updated successfully"})

    except Exception as e:
        publish_status("update", "failure")
        return jsonify({"error": str(e)}), 400

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 5. Display user with maximum steps
@app.route('/steps', methods=['GET'])
def steps():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users ORDER BY steps DESC LIMIT 1"
        )

        result = cursor.fetchone()

        if result:
            publish_status("steps", "success")
            return jsonify(result)

        publish_status("steps", "failure")
        return jsonify({"message": "No users found"}), 404

    except Exception as e:
        publish_status("steps", "failure")
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


if __name__ == '__main__':
    app.run(debug=True)