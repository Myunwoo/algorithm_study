(SELECT
    b.name as results
FROM
    MovieRating a
JOIN
    Users b
ON
    a.user_id = b.user_id
GROUP BY
    a.user_id
ORDER BY
    COUNT(*) DESC
    , b.name
LIMIT 1)
UNION ALL
(SELECT
    b.title as results
FROM
    MovieRating a
JOIN
    Movies b
ON
    a.movie_id = b.movie_id
WHERE
    YEAR(a.created_at) = 2020
    AND MONTH(a.created_at) = 2
GROUP BY
    a.movie_id
ORDER BY
    AVG(rating) DESC
    , b.title
LIMIT 1)