WITH payments_summary AS (
    SELECT
        p.order_id,
        SUM(p.amount) AS total_amount_paid
    FROM payments AS p
    GROUP BY p.order_id
)
SELECT
    c.first_name || ' ' || c.last_name AS customer_name,
    pr.name AS product_name,
    oi.quantity,
    oi.unit_price AS price,
    COALESCE(ps.total_amount_paid, 0) AS total_amount_paid,
    o.order_date
FROM customers AS c
JOIN orders AS o
    ON o.customer_id = c.customer_id
JOIN order_items AS oi
    ON oi.order_id = o.order_id
JOIN products AS pr
    ON pr.product_id = oi.product_id
LEFT JOIN payments_summary AS ps
    ON ps.order_id = o.order_id
ORDER BY
    c.first_name,
    c.last_name,
    o.order_date,
    pr.name;

