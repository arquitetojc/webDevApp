/* 
Written by: Jose-Claudio.Oliveira
Course: CST8260 | Database Sys & Concepts
Date: 24 Nov 2026
*/

-- (1a) SELECT DISTINCT flightnum, departure, dep_time, airline FROM flights;
-- (1b) SELECT DISTINCT t5.flightnum, t3.name, t5.dep_time, t5.airline FROM flights AS t5 INNER JOIN airports AS t3 ON t5.departure = t3.code;
-- (1c) CREATE VIEW departure_details AS SELECT DISTINCT t5.flightnum, t3.name, t5.dep_time, t5.airline FROM flights AS t5 INNER JOIN airports AS t3 ON t5.departure = t3.code;
-- (1d) Refreshing Flights shows the new View
-- (1e) SELECT * FROM departure_details;
-- (1f) Theorical answer.
-- (1g)
/*
CREATE OR REPLACE VIEW arrival_info as
SELECT DISTINCT(flightnum), name, dep_time, airline
FROM flights
JOIN airports  
ON arrival = code;
*/
-- (1h) SELECT * FROM arrival_info;
-- (1i) Theorical answer.

/* ==== */

-- (2a) CREATE VIEW aircraft_info AS SELECT code, name FROM aircrafts;
-- (2b) INSERT INTO aircrafts (code, name, category) VALUES ('TST', 'TEST Craft', 'T');
-- (2c) SELECT * FROM aircraft_info WHERE code = 'TST';
-- (2d) DELETE FROM aircraft_info WHERE code = 'TST';
-- (2e) Theorical answer.

/* ===== */

-- (3a)
/*
INSERT INTO airports (code, name, city, state, country, latitude, longitude, utc_offset, dst)
VALUES ('TST', 'Test Airport', 'Testville', 'ON', 'CA', 45.4215, -75.6972, -5.0, 'N');
*/
-- (3b) SELECT * FROM airports WHERE code = 'TST';
-- (3c) CREATE VIEW airport_info AS SELECT code, name, city, CONCAT('(', latitude, ',', longitude, ')') AS Coordinates FROM airports;
-- (3d) Theorical answer.
-- (3e) SELECT * FROM airport_info WHERE code = 'TST';
-- (3f)
/*
UPDATE airport_info
SET coordinates = "(45.3226, -75.6692)"
WHERE code = 'TST';
*/
-- (3g) Theorical answer.

/* ===== */

-- (4a) SELECT 'Wednesday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%4%';
-- (4b)
/*
SELECT 'Sunday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%1%'
UNION
SELECT 'Monday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%2%'
UNION
SELECT 'Tuesday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%3%'
UNION
SELECT 'Wednesday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%4%'
UNION
SELECT 'Thursday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%5%'
UNION
SELECT 'Friday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%6%'
UNION
SELECT 'Saturday' AS DAY, COUNT(*) AS NumFlights FROM flights WHERE day_op LIKE '%7%'
ORDER BY NumFlights DESC;
*/
-- (4c) Theorical answer.
-- (4d) SELECT t1.name AS aircraft_name, t1.code AS aircraft_code, t5.departure, t5.arrival FROM flights AS t5 INNER JOIN aircrafts AS t1 ON t5.aircraft = t1.code;
-- (4e)
SELECT t1.name AS aircraft_name, t1.code AS aircraft_code, t5.departure, t3.name AS 'Left', t5.arrival, t3i.name AS 'Landing In' 
FROM flights AS t5 INNER JOIN aircrafts AS t1 ON t5.aircraft = t1.code INNER JOIN airports AS t3 on t5.departure = t3.code INNER JOIN airports AS t3i on t5.arrival = t3i.code;