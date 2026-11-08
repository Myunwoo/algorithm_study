
SELECT
    a3.name as Department
    , a1.name as Employee
    , a1.salary as Salary
FROM
    Employee a1
JOIN (
    SELECT
        departmentId
        , MAX(salary) as maxSalary
    FROM
        Employee
    GROUP BY
        departmentId
) a2
ON
    a1.departmentId = a2.departmentId
    AND a1.salary = a2.maxSalary
JOIN
    Department a3
ON
    a1.departmentId = a3.id