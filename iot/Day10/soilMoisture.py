from database import execute_query, execute_select_query

class soilMoisture:
    def __init__(self, sensor_id="", moisture_level=0.0, recorded_at=""):
        self.__sensor_id = sensor_id
        self.__moisture_level = moisture_level
        self.__recorded_at = recorded_at

    def accept_sensorLog(self):
        self.__sensor_id = input("Enter sensor id : ")
        self.__moisture_level = float(input("Enter Moisture Level : "))

    def display_sensorLog(self):
        print(f"Sensor ID : {self.__sensor_id}")
        print(f"Moisture Level : {self.__moisture_level}")
        print(f"Recorded At : {self.__recorded_at}")

    # CREATE
    def add_sensorLog(self):
        self.accept_sensorLog()
        query = f"""
            INSERT INTO soil_moisture (sensor_id, moisture_level)
            VALUES ('{self.__sensor_id}', {self.__moisture_level});
        """
        execute_query(query)
        print("Record inserted successfully.")

    # READ (all records)
    def get_all_logs(self):
        query = "SELECT * FROM soil_moisture;"
        return execute_select_query(query)

    # READ (below threshold)
    def get_below_threshold(self, threshold):
        query = f"SELECT * FROM soil_moisture WHERE moisture_level < {threshold};"
        return execute_select_query(query)

    # UPDATE (by sensor_id)
    def update_moisture(self, sensor_id, new_moisture):
        query = f"""
            UPDATE soil_moisture
            SET moisture_level = {new_moisture}
            WHERE sensor_id = '{sensor_id}';
        """
        execute_query(query)
        print("Record updated successfully.")

    # DELETE (by sensor_id)
    def delete_sensorLog(self, sensor_id):
        query = f"DELETE FROM soil_moisture WHERE sensor_id = '{sensor_id}';"
        execute_query(query)
        print("Record deleted successfully.")
