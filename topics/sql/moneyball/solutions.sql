-- Moneyball SQL — answer key.
-- Try each question in practice.ipynb before looking here.

-- Q1: 2016 standings, most wins first
SELECT teamID, name, W, L
FROM Teams
WHERE yearID = 2016
ORDER BY W DESC;

-- Q2: Top 10 salaries of 2016, with player names
SELECT p.nameFirst, p.nameLast, s.teamID, s.salary
FROM Salaries s
JOIN People p ON s.playerID = p.playerID
WHERE s.yearID = 2016
ORDER BY s.salary DESC
LIMIT 10;

-- Q3: Total payroll per team in 2016
SELECT teamID, SUM(salary) AS payroll
FROM Salaries
WHERE yearID = 2016
GROUP BY teamID
ORDER BY payroll DESC;

-- Q4: Payroll next to wins, 2016
SELECT t.teamID, t.name, t.W, SUM(s.salary) AS payroll
FROM Teams t
JOIN Salaries s ON t.yearID = s.yearID AND t.teamID = s.teamID
WHERE t.yearID = 2016
GROUP BY t.teamID, t.name, t.W
ORDER BY payroll DESC;

-- Q5: Cost per win, 2016 — cheapest wins first
WITH payrolls AS (
    SELECT yearID, teamID, SUM(salary) AS payroll
    FROM Salaries
    GROUP BY yearID, teamID
)
SELECT t.name, t.W, p.payroll, ROUND(p.payroll * 1.0 / t.W) AS cost_per_win
FROM Teams t
JOIN payrolls p ON t.yearID = p.yearID AND t.teamID = p.teamID
WHERE t.yearID = 2016
ORDER BY cost_per_win;

-- Q6: Payroll rank within each season; how often did the #1 payroll win the World Series?
WITH payrolls AS (
    SELECT yearID, teamID, SUM(salary) AS payroll
    FROM Salaries
    GROUP BY yearID, teamID
),
ranked AS (
    SELECT t.yearID, t.name, t.WSWin, p.payroll,
           RANK() OVER (PARTITION BY t.yearID ORDER BY p.payroll DESC) AS payroll_rank
    FROM Teams t
    JOIN payrolls p ON t.yearID = p.yearID AND t.teamID = p.teamID
)
SELECT yearID, name, payroll, payroll_rank
FROM ranked
WHERE WSWin = 'Y'
ORDER BY yearID;

-- Q7: Relative payroll (team payroll / that season's league average) vs. win %
WITH payrolls AS (
    SELECT yearID, teamID, SUM(salary) AS payroll
    FROM Salaries
    GROUP BY yearID, teamID
),
team_seasons AS (
    SELECT t.yearID, t.name,
           t.W * 1.0 / (t.W + t.L) AS win_pct,
           p.payroll / AVG(p.payroll) OVER (PARTITION BY t.yearID) AS rel_payroll
    FROM Teams t
    JOIN payrolls p ON t.yearID = p.yearID AND t.teamID = p.teamID
)
SELECT ROUND(CORR(rel_payroll, win_pct), 3) AS correlation,
       COUNT(*) AS team_seasons
FROM team_seasons;

-- Q8: Does money matter more in some eras? Correlation by decade
WITH payrolls AS (
    SELECT yearID, teamID, SUM(salary) AS payroll
    FROM Salaries
    GROUP BY yearID, teamID
),
team_seasons AS (
    SELECT t.yearID,
           t.W * 1.0 / (t.W + t.L) AS win_pct,
           p.payroll / AVG(p.payroll) OVER (PARTITION BY t.yearID) AS rel_payroll
    FROM Teams t
    JOIN payrolls p ON t.yearID = p.yearID AND t.teamID = p.teamID
)
SELECT (yearID / 10) * 10 AS decade,
       ROUND(CORR(rel_payroll, win_pct), 3) AS correlation,
       COUNT(*) AS team_seasons
FROM team_seasons
GROUP BY decade
ORDER BY decade;

-- Q9: Biggest overachievers — wins above what their payroll predicts
WITH payrolls AS (
    SELECT yearID, teamID, SUM(salary) AS payroll
    FROM Salaries
    GROUP BY yearID, teamID
),
team_seasons AS (
    SELECT t.yearID, t.name, t.W,
           t.W * 1.0 / (t.W + t.L) AS win_pct,
           t.W + t.L AS games,
           p.payroll / AVG(p.payroll) OVER (PARTITION BY t.yearID) AS rel_payroll
    FROM Teams t
    JOIN payrolls p ON t.yearID = p.yearID AND t.teamID = p.teamID
),
fit AS (
    SELECT REGR_SLOPE(win_pct, rel_payroll) AS slope,
           REGR_INTERCEPT(win_pct, rel_payroll) AS intercept
    FROM team_seasons
)
SELECT ts.yearID, ts.name, ts.W,
       ROUND(ts.rel_payroll, 2) AS rel_payroll,
       ROUND((f.intercept + f.slope * ts.rel_payroll) * ts.games, 1) AS expected_W,
       ROUND(ts.W - (f.intercept + f.slope * ts.rel_payroll) * ts.games, 1) AS wins_above_expected
FROM team_seasons ts
CROSS JOIN fit f
ORDER BY wins_above_expected DESC
LIMIT 10;

-- Q10: Most efficient franchises, 1985–2016 (total payroll / total wins)
WITH payrolls AS (
    SELECT yearID, teamID, SUM(salary) AS payroll
    FROM Salaries
    GROUP BY yearID, teamID
)
SELECT f.franchName,
       SUM(t.W) AS total_wins,
       ROUND(SUM(p.payroll) / 1e6) AS total_payroll_millions,
       ROUND(SUM(p.payroll) * 1.0 / SUM(t.W)) AS cost_per_win
FROM Teams t
JOIN payrolls p ON t.yearID = p.yearID AND t.teamID = p.teamID
JOIN TeamsFranchises f ON t.franchID = f.franchID
GROUP BY f.franchName
ORDER BY cost_per_win;
