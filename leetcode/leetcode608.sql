SELECT
    a.id AS id
    , CASE
        WHEN a.p_id IS NULL THEN 'Root'
        WHEN COUNT(b.id) = 0 THEN 'Leaf'
        ELSE 'Inner'
    END AS type
FROM
    Tree a
LEFT JOIN
    Tree b
ON
    a.id = b.p_id
GROUP BY
    a.id