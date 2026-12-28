from soilMoisture import soilMoisture

v1 = soilMoisture()

# 1. Create (Insert)
v1.add_sensorLog()

# 2. Read all records
logs = v1.get_all_logs()
print("All Soil Moisture Logs =", logs)

# 3. Read records below threshold
threshold = float(input("Enter moisture threshold : "))
low_logs = v1.get_below_threshold(threshold)
print(f"Logs below {threshold} =", low_logs)

# 4. Update
sid = input("Enter sensor id to update : ")
new_val = float(input("Enter new moisture level : "))
v1.update_moisture(sid, new_val)

# 5. Delete
del_id = input("Enter sensor id to delete : ")
v1.delete_sensorLog(del_id)

# Verify final table data
print("Updated Logs =", v1.get_all_logs())
