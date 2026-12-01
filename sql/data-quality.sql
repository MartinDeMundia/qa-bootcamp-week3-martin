
--1. every order belongs to a customer that exists.
SELECT o.*
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
WHERE c.id IS NULL;


-- 2. no two customers share an email address.
SELECT c.*
FROM customers c
WHERE c.email IN (
    SELECT email
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1
);


-- 3. Every order item has a quantity of at least 1.
SELECT *
FROM order_items
WHERE quantity < 1;


-- 4. no product has negative stock.
SELECT *
FROM products
WHERE stock < 0;


-- 5. every order has at least one item.
SELECT o.*
FROM orders o
WHERE NOT EXISTS (
    SELECT 1
    FROM order_items oi
    WHERE oi.order_id = o.id
);

-- 6. order total equals sum of quantity multiplied by unit price.
SELECT
    o.id AS order_id,
    o.total AS recorded_total,
    COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS calculated_total
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id, o.total
HAVING ABS(
    o.total - COALESCE(SUM(oi.quantity * oi.unit_price), 0)
) > 0.01;