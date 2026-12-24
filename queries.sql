-- Total number of walks and total steps
SELECT COUNT(*), SUM(steps) FROM workouts;
-- Total steps and number of walks per day
SELECT date, SUM(steps), COUNT(*) FROM workouts GROUP BY date;
-- Best day (most total steps)
SELECT date, SUM(steps) FROM workouts GROUP BY date ORDER BY SUM(steps) DESC LIMIT 1;
-- Days that hit the 10,000-step goal
SELECT date, SUM(steps) FROM workouts GROUP BY date HAVING SUM(steps) >= 10000;