-- people
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL);

-- walks, each one belongs to a user
CREATE TABLE workouts (
    id INTEGER PRIMARY KEY,
    sport TEXT NOT NULL,
    name TEXT NOT NULL,
    steps INTEGER NOT NULL,
    distance_km REAL NOT NULL,
    duration_mins INTEGER NOT NULL,
    calories_burned REAL NOT NULL,
    date TEXT NOT NULL,
    user_id INTEGER REFERENCES users(id));

-- sample data
INSERT INTO users (name) VALUES ('TD'), ('AB'), ('CD');

INSERT INTO workouts (sport, name, steps, distance_km, duration_mins, calories_burned, date, user_id) VALUES
('walking', 'Walk home', 5500, 2.0, 30, 100, '2026-12-03', 1),
('walking', 'Walk to school', 10000, 5.0, 60, 200, '2026-12-04', 1),
('walking', 'Park walk', 8000, 6.0, 70, 300, '2026-12-20', 2),
('walking', 'School walk', 3000, 3.0, 60, 200, '2026-12-19', 3);