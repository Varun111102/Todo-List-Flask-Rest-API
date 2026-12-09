CREATE DATABASE todo_db;
USE todo_db;

CREATE TABLE IF NOT EXISTS tasks(
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    done BOOLEAN DEFAULT fALSE
);

INSERT INTO tasks (title, done) VALUES ("Learn SQL with Flask",TRUE);

SELECT * FROM todo_db.tasks;