CREATE DATABASE slot_booking;

USE slot_booking;

CREATE TABLE booking(
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
slot_time VARCHAR(50)
);