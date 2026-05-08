# Factory Monitoring SCADA Dashboard - Data Simulator

import random
import time
import psycopg2
from getpass import getpass



conn = psycopg2.connect(
    host="localhost",
    port=8118,
    database="scada_demo",
    user="postgres",
    password= getpass("Enter PostgreSQL password: ")
)

cursor = conn.cursor()

machines = ["Machine_A", "Machine_B", "Machine_C"]

while True:
    machine_id = random.choice(machines)
    temperature = round(random.uniform(40, 100), 2)
    pressure = round(random.uniform(1.0, 5.0), 2)
    motor_status = random.choice(["ON", "OFF"])

    if temperature > 80:
        alarm_status = "HIGH_TEMP"
    else:
        alarm_status = "NORMAL"

    cursor.execute("""
        INSERT INTO machine_data 
        (machine_id, temperature, pressure, motor_status, alarm_status)
        VALUES (%s, %s, %s, %s, %s)
    """, (machine_id, temperature, pressure, motor_status, alarm_status))

    conn.commit()

    print(machine_id, temperature, pressure, motor_status, alarm_status)

    time.sleep(2)