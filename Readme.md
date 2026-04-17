1. Database & Table Basics

CREATE DATABASE mydb;
USE mydb;
CREATE TABLE users (id INTEGER, name TEXT);
DROP TABLE users;
ALTER TABLE users ADD COLUMN age INTEGER;
ALTER TABLE users RENAME TO customers;
ALTER TABLE users DROP COLUMN age;
TRUNCATE TABLE users;


2. Insert Data

INSERT INTO users VALUES (1, 'Irfan');
INSERT INTO users (id, name) VALUES (2, 'Alex');
INSERT INTO users SELECT * FROM old_users;


3. Select Queries

SELECT * FROM users;
SELECT name FROM users;
SELECT DISTINCT name FROM users;
SELECT * FROM users WHERE id = 1;
SELECT * FROM users WHERE id > 2;
SELECT * FROM users WHERE name LIKE 'I%';
SELECT * FROM users WHERE id BETWEEN 1 AND 5;
SELECT * FROM users WHERE id IN (1, 2, 3);
SELECT * FROM users ORDER BY name ASC;
SELECT * FROM users ORDER BY id DESC;
SELECT * FROM users LIMIT 5;


4. Update & Delete

UPDATE users SET name = 'John' WHERE id = 1;
DELETE FROM users WHERE id = 2;
DELETE FROM users;


5. Joins

SELECT * FROM A INNER JOIN B ON A.id = B.id;
SELECT * FROM A LEFT JOIN B ON A.id = B.id;
SELECT * FROM A RIGHT JOIN B ON A.id = B.id;
SELECT * FROM A FULL JOIN B ON A.id = B.id;



6. Aggregate Functions

SELECT COUNT(*) FROM users;
SELECT SUM(id) FROM users;
SELECT AVG(id) FROM users;
SELECT MIN(id) FROM users;
SELECT MAX(id) FROM users;



7. Grouping

SELECT name, COUNT(*) FROM users GROUP BY name;
SELECT name, COUNT(*) FROM users GROUP BY name HAVING COUNT(*) > 1;



8. SQLite-specific commands

.tables
.schema users
PRAGMA table_info(users);
.read file.sql
.mode column
.headers on