-- Database design for the sports tracker

CREATE TABLE workouts (
    id INTEGER PRIMARY KEY, -- similar to static count++
    sport TEXT NOT NULL,
    name TEXT NOT NULL,
    steps INTEGER NOT NULL,
    distance_km REAL NOT NULL,
    duration_mins INTEGER NOT NULL,
    calories_burned REAL NOT NULL,
    date TEXT NOT NULL
);

-- Sample data
INSERT INTO workouts (sport, name, steps, distance_km, duration_mins, calories_burned, date)
VALUES ('walking', 'Walk home', 5000, 2, 30, 100, '2026-12-03');

INSERT INTO workouts (sport, name, steps, distance_km, duration_mins, calories_burned, date)
VALUES ('walking', 'Walk to school', 10000, 5, 60, 200, '2026-12-04');