SELECT
    c.category_name,
    COUNT(b.book_id) AS total_books
FROM categories c
JOIN books b
    ON c.category_id = b.category_id
GROUP BY c.category_name;

-- 2. Average price by category

SELECT
    c.category_name,
    ROUND(AVG(b.price_inr), 2) AS average_price_inr
FROM categories c
JOIN books b
    ON c.category_id = b.category_id
GROUP BY c.category_name;

-- 3. Top 10 most expensive books

SELECT
    title,
    price_inr
FROM books
ORDER BY price_inr DESC
LIMIT 10;

-- 4. Number of books by rating

SELECT
    rating,
    COUNT(*) AS total_books
FROM books
GROUP BY rating
ORDER BY rating;

-- 5. Most expensive book in each category

SELECT
    c.category_name,
    b.title,
    ROUND(b.price_inr, 2) AS price_inr
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
WHERE b.price_inr = (
    SELECT MAX(b2.price_inr)
    FROM books b2
    WHERE b2.category_id = b.category_id
);
-- 6. Average rating by category

SELECT
    c.category_name,
    ROUND(AVG(b.rating), 2) AS average_rating
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
GROUP BY c.category_name
ORDER BY average_rating DESC;

-- 7. Highest rated books

SELECT
    title,
    rating,
    ROUND(price_inr, 2) AS price_inr,
    category_id
FROM books
WHERE rating = 5
ORDER BY price_inr DESC;

-- 8. Books priced above overall average

SELECT
    title,
    ROUND(price_inr, 2) AS price_inr,
    rating
FROM books
WHERE price_inr > (
    SELECT AVG(price_inr)
    FROM books
)
ORDER BY price_inr DESC;

-- 9. Category with highest average price

SELECT
    c.category_name,
    ROUND(AVG(b.price_inr), 2) AS average_price
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
GROUP BY c.category_name
ORDER BY average_price DESC
LIMIT 1;