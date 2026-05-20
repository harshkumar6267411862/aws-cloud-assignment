-- Mandatory JOIN Query: Get all employees in a team
SELECT e.name, t.team_name
FROM employees e
JOIN employee_teams et ON e.id = et.employee_id
JOIN teams t ON t.id = et.team_id
WHERE t.id = 1;

-- Reverse JOIN Query: Get all teams for an employee
SELECT t.team_name, e.name
FROM teams t
JOIN employee_teams et ON t.id = et.team_id
JOIN employees e ON e.id = et.employee_id
WHERE e.id = 1;

-- Aggregation Query: Find number of reports uploaded per team
SELECT t.team_name, COUNT(r.id) AS total_reports
FROM teams t
LEFT JOIN reports r ON t.id = r.team_id
GROUP BY t.id, t.team_name;
