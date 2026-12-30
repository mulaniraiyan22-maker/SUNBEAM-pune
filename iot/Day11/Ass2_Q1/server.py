#1.Create a python flask server to perform CRUD operation on table sensor_readings
#table sensor_readings has fields:
#id
#temperature
#humidity
#timestamp
#also add web service to display all records where value is below a threshold value

# using Flask class from flask module
from flask import Flask, request

from database import execute_query, execute_select_query

# create a server of Flask
srv = Flask(__name__)

@srv.get('/')
def homepage():
    return "IoT Application - Sensor Readings"

@srv.post('/addreading')
def add_reading():
    id = request.form.get('id')
    temperature = request.form.get('temperature')
    humidity = request.form.get('humidity')

    query = f"insert into                                 \
        sensor_readings(id, temperature, humidity)       \
        values(                                          \
        '{id}',                                          \
        '{temperature}',                                 \
        '{humidity}'                                     \
    );"
    execute_query(query)

    return f"New reading with id {id} is added successfully !!!"


# Retrieve  -- GET
@srv.get('/getreadings')
def get_readings():
    query = "select * from sensor_readings;"
    readings = execute_select_query(query)
    return f"List of Readings : {readings}"

# Update    -- PUT
@srv.put('/updatereading')
def update_reading():
    id = request.form.get('id')
    temperature = request.form.get('temperature')
    humidity = request.form.get('humidity')

    query = f"update sensor_readings SET temperature = '{temperature}', humidity = '{humidity}' where id = {id};"
    execute_query(query)

    return f"Reading with id {id} is updated successfully !!!"


# Delete    -- DELETE
@srv.delete('/deletereading')
def delete_reading():
    id = request.form.get('id')

    query = f"delete from sensor_readings where id = {id};"
    execute_query(query)

    return f"Reading with id {id} is deleted successfully !!!"


# Display records below threshold -- GET
@srv.get('/belowthreshold')
def below_threshold():
    threshold = request.args.get('threshold') or request.form.get('threshold')

    query = f"select * from sensor_readings where temperature < {threshold};"
    readings = execute_select_query(query)
    print("readings = ", readings)
    return f"Readings below {threshold} : {readings}"



# run server continuously
if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)
