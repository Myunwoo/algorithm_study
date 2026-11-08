SELECT
    a1.user_id AS buyer_id
    , a1.join_date AS join_date
    , COUNT(a2.buyer_id) AS orders_in_2019
FROM
    Users a1
LEFT JOIN
    Orders a2
ON
    a1.user_id = a2.buyer_id
    AND YEAR(a2.order_date) = 2019
GROUP BY
    a1.user_id
    , a1.join_date