-- 1. Total Number of Passengers
SELECT COUNT(*) AS Total_Passengers
FROM titanic;

-- 2. Passenger Count by Gender
SELECT Sex,
       COUNT(*) AS Passenger_Count
FROM titanic
GROUP BY Sex;

-- 3. Survival Count
SELECT Survived,
       COUNT(*) AS Survival_Count
FROM titanic
GROUP BY Survived;

-- 4. Average Fare by Passenger Class
SELECT Pclass,
       AVG(Fare) AS Average_Fare
FROM titanic
GROUP BY Pclass;

-- 5. Passenger Count by Age Group
SELECT Age_Group,
       COUNT(*) AS Passenger_Count
FROM titanic
GROUP BY Age_Group;

-- 6. Average Age by Gender
SELECT Sex,
       AVG(Age) AS Average_Age
FROM titanic
GROUP BY Sex;

-- 7. Total Revenue by Passenger Class
SELECT Pclass,
       SUM(Fare) AS Total_Revenue
FROM titanic
GROUP BY Pclass
ORDER BY Total_Revenue DESC;