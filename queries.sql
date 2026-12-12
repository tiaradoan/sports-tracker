-- Total number of walks and total steps
SELECT COUNT(*), SUM(steps) FROM workouts;
-- Total steps and number of walks per day
SELECT date, SUM(steps), COUNT(*) FROM workouts GROUP BY date;