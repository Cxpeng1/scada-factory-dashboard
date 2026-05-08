CREATE TABLE machine_data (
    id SERIAL PRIMARY KEY,
    machine_id VARCHAR(20),
    temperature FLOAT,
    pressure FLOAT,
    motor_status VARCHAR(10),
    alarm_status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

drop table if exists machine_data;


SELECT current_database();