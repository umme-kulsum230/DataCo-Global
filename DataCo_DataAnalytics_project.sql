drop DATABASE dataco_project;

CREATE DATABASE dataco_project;

USE dataco_project;

SHOW TABLES;

SELECT COUNT(*) FROM dataco_cleaned;

SELECT DATABASE();

SHOW TABLES FROM dataco_project;

DESCRIBE dataco_cleaned;

SHOW DATABASES;



USE dataco_project;

-- 1. Total number of rows
SELECT COUNT(*) AS total_rows
FROM dataco_cleaned;

-- 2. Count NULL values in every important column
SELECT
    SUM(customer_id IS NULL) AS null_customer_id,
    SUM(order_id IS NULL) AS null_order_id,
    SUM(order_zipcode IS NULL) AS null_order_zipcode,
    SUM(product_description IS NULL) AS null_product_description,
    SUM(order_date_dateorders IS NULL) AS null_order_date,
    SUM(shipping_date_dateorders IS NULL) AS null_shipping_date,
    SUM(order_item_total IS NULL) AS null_order_item_total,
    SUM(sales IS NULL) AS null_sales,
    SUM(delivery_status IS NULL) AS null_delivery_status,
    SUM(shipping_mode IS NULL) AS null_shipping_mode
FROM dataco_cleaned;

-- 3. Display rows where order_zipcode is NULL
SELECT *
FROM dataco_cleaned
WHERE order_zipcode IS NULL
LIMIT 10;

-- 4. Display rows where product_description is NULL
SELECT *
FROM dataco_cleaned
WHERE product_description IS NULL
LIMIT 10;

-- 5. Count rows where at least one of these columns is NULL
SELECT COUNT(*) AS rows_with_nulls
FROM dataco_cleaned
WHERE customer_id IS NULL
   OR order_id IS NULL
   OR order_zipcode IS NULL
   OR product_description IS NULL
   OR order_date_dateorders IS NULL
   OR shipping_date_dateorders IS NULL
   OR order_item_total IS NULL
   OR sales IS NULL
   OR delivery_status IS NULL
   OR shipping_mode IS NULL;

#1.Count distinct orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM dataco_cleaned;

#2.Count order items
SELECT COUNT(order_item_id) AS total_order_items
FROM dataco_cleaned;

#3.Sum total units
SELECT SUM(order_item_quantity) AS total_units
FROM dataco_cleaned;

#4.Find highest and lowest item/order sales
SELECT
    ROUND(MAX(order_item_total), 2) AS highest_item_sales,
    ROUND(MIN(order_item_total), 2) AS lowest_item_sales
FROM dataco_cleaned;

#5.Count orders by shipping mode
SELECT
    shipping_mode,
    COUNT(DISTINCT order_id) AS total_orders
FROM dataco_cleaned
GROUP BY shipping_mode
ORDER BY total_orders DESC;

#6.Count orders by region
SELECT
    order_region,
    COUNT(DISTINCT order_id) AS total_orders
FROM dataco_cleaned
GROUP BY order_region
ORDER BY total_orders DESC;

#7.Calculate sales by product category
SELECT
    category_name,
    ROUND(SUM(order_item_total), 2) AS total_sales
FROM dataco_cleaned
GROUP BY category_name
ORDER BY total_sales DESC;

#8.Calculate monthly order volume
SELECT
    DATE_FORMAT(
        STR_TO_DATE(order_date_dateorders, '%d-%m-%Y %H:%i'),
        '%Y-%m'
    ) AS order_month,
    COUNT(DISTINCT order_id) AS total_orders
FROM dataco_cleaned
GROUP BY order_month
ORDER BY order_month;

#9.Calculate late-order count by shipping mode
SELECT
    shipping_mode,
    COUNT(DISTINCT order_id) AS late_orders
FROM dataco_cleaned
WHERE delivery_status = 'Late delivery'
GROUP BY shipping_mode
ORDER BY late_orders DESC;

#10.Find top ten products by units
SELECT
    product_name,
    SUM(order_item_quantity) AS total_units
FROM dataco_cleaned
GROUP BY product_name
ORDER BY total_units DESC
LIMIT 10;

#11.Find top ten regions by sales
SELECT
    order_region,
    ROUND(SUM(order_item_total), 2) AS total_sales
FROM dataco_cleaned
GROUP BY order_region
ORDER BY total_sales DESC
LIMIT 10;

#12.Compare actual and scheduled shipping days by mode
SELECT
    shipping_mode,
    ROUND(AVG(days_for_shipping_real), 2) AS avg_actual_days,
    ROUND(AVG(days_for_shipment_scheduled), 2) AS avg_scheduled_days
FROM (
    SELECT
        order_id,
        shipping_mode,
        MAX(days_for_shipping_real) AS days_for_shipping_real,
        MAX(days_for_shipment_scheduled) AS days_for_shipment_scheduled
    FROM dataco_cleaned
    GROUP BY order_id, shipping_mode
) AS order_shipping
GROUP BY shipping_mode
ORDER BY avg_actual_days DESC;

#13.Rank regions by late rate
WITH region_delivery AS (
    SELECT
        order_region,
        COUNT(DISTINCT order_id) AS total_orders,
        COUNT(DISTINCT CASE
            WHEN delivery_status = 'Late delivery'
            THEN order_id
        END) AS late_orders
    FROM dataco_cleaned
    GROUP BY order_region
)
SELECT
    order_region,
    total_orders,
    late_orders,
    ROUND(
        100.0 * late_orders / total_orders,
        2
    ) AS late_delivery_rate,
    DENSE_RANK() OVER (
        ORDER BY 100.0 * late_orders / total_orders DESC
    ) AS region_rank
FROM region_delivery
ORDER BY region_rank;

#14.Calculate month-over-month growth
WITH monthly_orders AS (
    SELECT
        DATE_FORMAT(
            STR_TO_DATE(order_date_dateorders, '%d-%m-%Y %H:%i'),
            '%Y-%m'
        ) AS order_month,
        COUNT(DISTINCT order_id) AS total_orders
    FROM dataco_cleaned
    GROUP BY order_month
),
order_growth AS (
    SELECT
        order_month,
        total_orders,
        LAG(total_orders) OVER (
            ORDER BY order_month
        ) AS previous_month_orders
    FROM monthly_orders
)
SELECT
    order_month,
    total_orders,
    previous_month_orders,
    total_orders - previous_month_orders AS order_growth
FROM order_growth
ORDER BY order_month;

#15.Find the top five products per region
WITH product_region AS (
    SELECT
        order_region,
        product_name,
        SUM(order_item_quantity) AS total_units
    FROM dataco_cleaned
    GROUP BY order_region, product_name
),
ranked_products AS (
    SELECT
        order_region,
        product_name,
        total_units,
        DENSE_RANK() OVER (
            PARTITION BY order_region
            ORDER BY total_units DESC
        ) AS product_rank
    FROM product_region
)
SELECT
    order_region,
    product_name,
    total_units,
    product_rank
FROM ranked_products
WHERE product_rank <= 5
ORDER BY order_region, product_rank;

#16.Find customers who have placed more orders than the average customer
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS total_orders
    FROM dataco_cleaned
    GROUP BY customer_id
),
average_orders AS (
    SELECT
        AVG(total_orders) AS avg_customer_orders
    FROM customer_orders
)
SELECT
    customer_id,
    total_orders
FROM customer_orders
WHERE total_orders > (
    SELECT avg_customer_orders
    FROM average_orders
)
ORDER BY total_orders DESC;

#17.Identify the top 10 customers contributing the highest sales
SELECT
    customer_id,
    customer_fname,
    customer_lname,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(order_item_total), 2) AS total_sales
FROM dataco_cleaned
GROUP BY
    customer_id,
    customer_fname,
    customer_lname
ORDER BY total_sales DESC
LIMIT 10;

#18.Calculate each region's percentage contribution to total late deliveries
WITH region_late AS (
    SELECT
        order_region,
        COUNT(DISTINCT order_id) AS late_orders
    FROM dataco_cleaned
    WHERE delivery_status = 'Late delivery'
    GROUP BY order_region
)
SELECT
    order_region,
    late_orders,
    ROUND(
        100.0 * late_orders / SUM(late_orders) OVER (),
        2
    ) AS late_delivery_contribution_pct
FROM region_late
ORDER BY late_delivery_contribution_pct DESC;

#19.Find the difference between each month's sales and the previous month's sales
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(
            STR_TO_DATE(order_date_dateorders, '%d-%m-%Y %H:%i'),
            '%Y-%m'
        ) AS sales_month,
        ROUND(SUM(order_item_total), 2) AS total_sales
    FROM dataco_cleaned
    GROUP BY sales_month
),
sales_comparison AS (
    SELECT
        sales_month,
        total_sales,
        LAG(total_sales) OVER (
            ORDER BY sales_month
        ) AS previous_month_sales
    FROM monthly_sales
)
SELECT
    sales_month,
    total_sales,
    ROUND(previous_month_sales, 2) AS previous_month_sales,
    ROUND(total_sales - previous_month_sales, 2) AS sales_difference
FROM sales_comparison
ORDER BY sales_month;

#20.Calculate month-over-month sales growth percentage
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(
            STR_TO_DATE(order_date_dateorders, '%d-%m-%Y %H:%i'),
            '%Y-%m'
        ) AS sales_month,
        ROUND(SUM(order_item_total), 2) AS total_sales
    FROM dataco_cleaned
    GROUP BY sales_month
),
sales_growth AS (
    SELECT
        sales_month,
        total_sales,
        LAG(total_sales) OVER (
            ORDER BY sales_month
        ) AS previous_month_sales
    FROM monthly_sales
)
SELECT
    sales_month,
    total_sales,
    ROUND(previous_month_sales, 2) AS previous_month_sales,
    ROUND(
        100.0 * (total_sales - previous_month_sales)
        / NULLIF(previous_month_sales, 0),
        2
    ) AS sales_growth_percentage
FROM sales_growth
ORDER BY sales_month;