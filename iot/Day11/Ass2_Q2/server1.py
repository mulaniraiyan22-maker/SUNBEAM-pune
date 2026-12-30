#2.Create a python flask server to perform CRUD operation on table which is created earlier.
#table has following fields:
#Sensor ID
#Moisture level
#Date and Time
#Retrieve and display all records where moisture level is below a threshold value




# using Flask class from flask module
from flask import Flask, request

from database import execute_query, execute_select_query

# create a server of Flask
srv = Flask(__name__)


@srv.get('/')
def homepage():
    return "IoT Application - Soil Moisture Readings"


# Create -- POST
@srv.post('/addreading')
def add_reading():

    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')

    query = f"""
    INSERT INTO sensor_readings(sensor_id, moisture_level)
    VALUES ('{sensor_id}', '{moisture_level}');
    """

    execute_query(query)

    return f"New reading with sensor_id {sensor_id} is added successfully !!!"


# Retrieve -- GET
@srv.get('/getreadings')
def get_readings():

    query = "SELECT * FROM sensor_readings;"

    readings = execute_select_query(query)

    return f"List of Readings : {readings}"


# Update -- PUT
@srv.put('/updatereading')
def update_reading():

    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')

    query = f"""
    UPDATE sensor_readings
    SET moisture_level = '{moisture_level}'
    WHERE sensor_id = {sensor_id};
    """

    execute_query(query)

    return f"Reading with sensor_id {sensor_id} is updated successfully !!!"


# Delete -- DELETE
@srv.delete('/deletereading')
def delete_reading():

    sensor_id = request.form.get('sensor_id')

    query = f"""
    DELETE FROM sensor_readings
    WHERE sensor_id = {sensor_id};
    """

    execute_query(query)

    return f"Reading with sensor_id {sensor_id} is deleted successfully !!!"


# Display records below threshold -- GET
@srv.get('/belowthreshold')
def below_threshold():

    threshold = request.args.get('threshold')

    if threshold is None:
        return "Please provide threshold value !!!", 400

    query = f"""
    SELECT * FROM soil_moisture
    WHERE moisture_level < {threshold};
    """

    readings = execute_select_query(query)

    print("readings = ", readings)

    return f"Readings below {threshold} : {readings}"


# run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)
