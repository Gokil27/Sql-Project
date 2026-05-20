-- =========================================
-- E-COMMERCE DATABASE PROJECT
-- PostgreSQL Table Creation Queries
-- =========================================


-- 1. CUSTOMERS TABLE
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);



-- 2. ADMINS TABLE
CREATE TABLE admins (
    admin_id SERIAL PRIMARY KEY,
    admin_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);



-- 3. CATEGORIES TABLE
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    category_name VARCHAR(100) UNIQUE NOT NULL
);



-- 4. BRANDS TABLE
CREATE TABLE brands (
    brand_id SERIAL PRIMARY KEY,
    brand_name VARCHAR(100) UNIQUE NOT NULL
);



-- 5. PRODUCTS TABLE
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    description TEXT,
    price NUMERIC(10,2) NOT NULL,
    stock INTEGER NOT NULL CHECK(stock >= 0),
    category_id INTEGER,
    brand_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_category
        FOREIGN KEY(category_id)
        REFERENCES categories(category_id)
        ON DELETE SET NULL,

    CONSTRAINT fk_brand
        FOREIGN KEY(brand_id)
        REFERENCES brands(brand_id)
        ON DELETE SET NULL
);
select * from   products



-- 6. PRODUCT_IMAGES TABLE
CREATE TABLE product_images (
    image_id SERIAL PRIMARY KEY,
    product_id INTEGER NOT NULL,
    image_url TEXT NOT NULL,

    CONSTRAINT fk_product_image
        FOREIGN KEY(product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);



-- 7. ADDRESSES TABLE
CREATE TABLE addresses (
    address_id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    address_line TEXT NOT NULL,
    city VARCHAR(100),
    state VARCHAR(100),
    pincode VARCHAR(10),
    country VARCHAR(100),

    CONSTRAINT fk_customer_address
        FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)
        ON DELETE CASCADE
);



-- 8. CART TABLE
CREATE TABLE cart (
    cart_id SERIAL PRIMARY KEY,
    customer_id INTEGER UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_cart_customer
        FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)
        ON DELETE CASCADE
);



-- 9. CART_ITEMS TABLE
CREATE TABLE cart_items (
    cart_item_id SERIAL PRIMARY KEY,
    cart_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK(quantity > 0),

    CONSTRAINT fk_cart
        FOREIGN KEY(cart_id)
        REFERENCES cart(cart_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_cart_product
        FOREIGN KEY(product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);



-- 10. ORDERS TABLE
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    address_id INTEGER NOT NULL,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    order_status VARCHAR(50) DEFAULT 'Pending',
    total_amount NUMERIC(10,2) NOT NULL,

    CONSTRAINT fk_order_customer
        FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_order_address
        FOREIGN KEY(address_id)
        REFERENCES addresses(address_id)
        ON DELETE CASCADE
);



-- 11. ORDER_ITEMS TABLE
CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    price NUMERIC(10,2) NOT NULL,

    CONSTRAINT fk_order
        FOREIGN KEY(order_id)
        REFERENCES orders(order_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_order_product
        FOREIGN KEY(product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);



-- 12. PAYMENTS TABLE
CREATE TABLE payments (
    payment_id SERIAL PRIMARY KEY,
    order_id INTEGER UNIQUE NOT NULL,
    payment_method VARCHAR(50),
    payment_status VARCHAR(50) DEFAULT 'Pending',
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_payment_order
        FOREIGN KEY(order_id)
        REFERENCES orders(order_id)
        ON DELETE CASCADE
);



-- 13. REVIEWS TABLE
CREATE TABLE reviews (
    review_id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    rating INTEGER CHECK(rating BETWEEN 1 AND 5),
    comment TEXT,
    review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_review_customer
        FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_review_product
        FOREIGN KEY(product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);



-- 14. WISHLIST TABLE
CREATE TABLE wishlist (
    wishlist_id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,

    CONSTRAINT fk_wishlist_customer
        FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_wishlist_product
        FOREIGN KEY(product_id)
        REFERENCES products(product_id)
        ON DELETE CASCADE
);


-- DATA INSERTION
-- =========================================
-- 1. CUSTOMERS 
-- =========================================

INSERT INTO customers
(customer_name,email,phone,password)
VALUES
('Gokil S','gokil1@gmail.com','9876500001','gokil@123'),
('Arun Kumar','arun2@gmail.com','9876500002','arun@123'),
('Priya Sharma','priya3@gmail.com','9876500003','priya@123'),
('Vignesh R','vignesh4@gmail.com','9876500004','vignesh@123'),
('Karthik M','karthik5@gmail.com','9876500005','karthik@123'),
('Rahul Dev','rahul6@gmail.com','9876500006','rahul@123'),
('Sneha R','sneha7@gmail.com','9876500007','sneha@123'),
('Ajay Kumar','ajay8@gmail.com','9876500008','ajay@123'),
('Divya S','divya9@gmail.com','9876500009','divya@123'),
('Naveen K','naveen10@gmail.com','9876500010','naveen@123'),
('Customer11','customer11@gmail.com','9876500011','pass11'),
('Customer12','customer12@gmail.com','9876500012','pass12'),
('Customer13','customer13@gmail.com','9876500013','pass13'),
('Customer14','customer14@gmail.com','9876500014','pass14'),
('Customer15','customer15@gmail.com','9876500015','pass15'),
('Customer16','customer16@gmail.com','9876500016','pass16'),
('Customer17','customer17@gmail.com','9876500017','pass17'),
('Customer18','customer18@gmail.com','9876500018','pass18'),
('Customer19','customer19@gmail.com','9876500019','pass19'),
('Customer20','customer20@gmail.com','9876500020','pass20');




-- =========================================
-- 2. WISHLIST
-- =========================================


INSERT INTO admins
(admin_name,email,password)
VALUES
('Admin One','admin1@gmail.com','admin123'),
('Admin Two','admin2@gmail.com','admin456'),
('Admin Three','admin3@gmail.com','admin789'),
('Inventory Manager','inventory@gmail.com','inventory@123'),
('Sales Manager','sales@gmail.com','sales@123');




-- =========================================
-- 3. CATEGORIES
-- =========================================

INSERT INTO categories(category_name) VALUES
('Electronics'),
('Mobiles'),
('Fashion'),
('Home Appliances'),
('Books'),
('Gaming'),
('Sports'),
('Furniture'),
('Beauty'),
('Accessories');


-- =========================================
-- 4. BRANDS
-- =========================================

INSERT INTO brands(brand_name) VALUES
('Samsung'),
('Apple'),
('Sony'),
('HP'),
('Dell'),
('Nike'),
('Adidas'),
('Puma'),
('LG'),
('Boat');

-- =========================================
-- 5. PRODUCTS (50 REALISTIC DATA)
-- =========================================

INSERT INTO products
(product_name,description,price,stock,category_id,brand_id)
VALUES
('Samsung Galaxy S24','Flagship Android mobile',75999.99,25,2,1),
('iPhone 15','Apple premium smartphone',89999.99,15,2,2),
('Sony Headphones','Noise cancellation headset',24999.50,40,1,3),
('HP Pavilion Laptop','16GB RAM laptop',68450.00,12,1,4),
('Dell Inspiron','Office laptop',55999.00,10,1,5),
('Nike Air Max','Running shoe',5499.90,50,3,6),
('Adidas Sneakers','Casual wear shoe',4299.75,45,3,7),
('Puma Sports Shoe','Gym training shoe',3899.60,30,3,8),
('LG Refrigerator','Double door fridge',45999.00,8,4,9),
('Boat Earbuds','Wireless earbuds',2999.00,100,7,10),
('Gaming Mouse','RGB gaming mouse',1499.00,60,6,10),
('Gaming Keyboard','Mechanical keyboard',3499.00,35,6,10),
('Smart Watch','Fitness tracking watch',6999.00,40,1,1),
('Bluetooth Speaker','Portable speaker',4999.00,55,1,3),
('Microwave Oven','Convection microwave',12499.00,20,4,9),
('Study Table','Wooden study table',8999.00,12,8,5),
('Office Chair','Comfort office chair',7499.00,18,8,5),
('Cricket Bat','Professional cricket bat',5999.00,14,7,8),
('Football','Leather football',1499.00,50,7,8),
('Hair Dryer','Salon style dryer',1999.00,33,9,9);




-- =========================================
-- 6. WISHLIST
-- =========================================


INSERT INTO product_images
(product_id,image_url)
VALUES
(1,'images/s24-front.jpg'),
(1,'images/s24-back.jpg'),
(2,'images/iphone15-front.jpg'),
(2,'images/iphone15-back.jpg'),
(3,'images/sony-headphone.jpg'),
(4,'images/hp-laptop.jpg'),
(5,'images/dell-laptop.jpg'),
(6,'images/nike-airmax.jpg'),
(7,'images/adidas-shoe.jpg'),
(8,'images/puma-shoe.jpg'),
(9,'images/lg-fridge.jpg'),
(10,'images/boat-earbuds.jpg'),
(11,'images/gaming-mouse.jpg'),
(12,'images/gaming-keyboard.jpg'),
(13,'images/smart-watch.jpg'),
(14,'images/bluetooth-speaker.jpg'),
(15,'images/microwave.jpg');


-- =========================================
-- 7. ADDRESSES
-- =========================================

INSERT INTO addresses
(customer_id,address_line,city,state,pincode,country)
VALUES
(1,'12 Gandhi Street','Chennai','Tamil Nadu','600001','India'),
(2,'45 Anna Nagar','Coimbatore','Tamil Nadu','641001','India'),
(3,'78 MG Road','Bangalore','Karnataka','560001','India'),
(4,'9 Beach Road','Hyderabad','Telangana','500001','India'),
(5,'21 Park Street','Mumbai','Maharashtra','400001','India'),
(6,'11 Lake View','Delhi','Delhi','110001','India'),
(7,'78 Main Road','Pune','Maharashtra','411001','India'),
(8,'56 Temple Street','Madurai','Tamil Nadu','625001','India'),
(9,'22 Green Park','Kochi','Kerala','682001','India'),
(10,'90 Ring Road','Jaipur','Rajasthan','302001','India');


-- =========================================
-- 8. CART
-- =========================================

INSERT INTO cart(customer_id) VALUES
(1),(2),(3),(4),(5),(6),(7),(8),(9),(10);


-- =========================================
-- 9. CART ITEMS
-- =========================================

INSERT INTO cart_items
(cart_id,product_id,quantity)
VALUES
(1,1,1),
(1,5,2),
(2,3,1),
(2,8,1),
(3,2,1),
(4,10,3),
(5,4,1),
(6,7,2),
(7,9,1),
(8,12,1),
(9,15,2),
(10,20,1);


-- =========================================
-- 10. ORDERS
-- =========================================

INSERT INTO orders
(customer_id,address_id,order_status,total_amount)
VALUES
(1,1,'Delivered',81499.89),
(2,2,'Shipped',29999.75),
(3,3,'Pending',89999.50),
(4,4,'Delivered',2397.00),
(5,5,'Cancelled',68450.00),
(6,6,'Delivered',45999.00),
(7,7,'Shipped',7499.00),
(8,8,'Pending',5999.00),
(9,9,'Delivered',1499.00),
(10,10,'Delivered',12499.00);


-- =========================================
-- 11. ORDER ITEMS
-- =========================================

INSERT INTO order_items
(order_id,product_id,quantity,price)
VALUES
(1,1,1,75999.99),
(1,5,1,5499.90),
(2,3,1,29999.75),
(3,2,1,89999.50),
(4,10,3,799.00),
(5,4,1,68450.00),
(6,9,1,45999.00),
(7,17,1,7499.00),
(8,18,1,5999.00),
(9,19,1,1499.00);


-- =========================================
-- 12. PAYMENTS
-- =========================================

INSERT INTO payments
(order_id,payment_method,payment_status)
VALUES
(1,'UPI','Paid'),
(2,'Credit Card','Paid'),
(3,'Debit Card','Pending'),
(4,'Cash On Delivery','Paid'),
(5,'UPI','Refunded'),
(6,'Net Banking','Paid'),
(7,'UPI','Paid'),
(8,'Credit Card','Pending'),
(9,'Debit Card','Paid'),
(10,'UPI','Paid');


-- =========================================
-- 13. REVIEWS
-- =========================================

INSERT INTO reviews
(customer_id,product_id,rating,comment)
VALUES
(1,1,5,'Excellent camera quality'),
(2,3,4,'Very good sound quality'),
(3,2,5,'Premium mobile experience'),
(4,10,4,'Worth the price'),
(5,4,3,'Good for office work'),
(6,9,5,'Cooling performance is amazing'),
(7,17,4,'Comfortable chair'),
(8,18,5,'Good bat for matches'),
(9,19,4,'Ball quality is good'),
(10,15,5,'Useful for kitchen');


-- =========================================
-- 14. WISHLIST
-- =========================================

INSERT INTO wishlist
(customer_id,product_id)
VALUES
(1,2),
(1,4),
(2,5),
(3,1),
(4,3),
(5,7),
(6,8),
(7,9),
(8,10),
(9,12),
(10,15);


-- QUERIES
-- Query 1
-- Show all customers with their order details

SELECT c.customer_id, c.customer_name, c.email, o.order_id, o.order_date, o.order_status, o.total_amount
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
ORDER BY o.total_amount DESC;


-- Query 2
-- Show customer orders with product, category, brand and payment details

SELECT c.customer_name, c.email, o.order_id, o.order_date, o.order_status, p.product_name, cat.category_name, b.brand_name, oi.quantity, oi.price, pay.payment_method, pay.payment_status
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
INNER JOIN products p ON oi.product_id = p.product_id
INNER JOIN categories cat ON p.category_id = cat.category_id
INNER JOIN brands b ON p.brand_id = b.brand_id
INNER JOIN payments pay ON o.order_id = pay.order_id
ORDER BY o.order_date DESC;


-- Query 3
-- Show all customers with their address, order and payment details

SELECT c.customer_name, c.phone, a.city, a.state, o.order_id, o.order_status, o.total_amount, pay.payment_method, pay.payment_status
FROM customers c
INNER JOIN addresses a ON c.customer_id = a.customer_id
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN payments pay ON o.order_id = pay.order_id
ORDER BY o.total_amount DESC;


-- Query 4
-- Display product details with category, brand and review information

SELECT p.product_name, p.price, p.stock, cat.category_name, b.brand_name, r.rating, r.comment, c.customer_name
FROM products p
INNER JOIN categories cat ON p.category_id = cat.category_id
INNER JOIN brands b ON p.brand_id = b.brand_id
INNER JOIN reviews r ON p.product_id = r.product_id
INNER JOIN customers c ON r.customer_id = c.customer_id
ORDER BY r.rating DESC;


-- Query 5
-- Show customer cart details with products and brands

SELECT c.customer_name, cart.cart_id, p.product_name, b.brand_name, ci.quantity, p.price, (ci.quantity * p.price) AS total_price
FROM customers c
INNER JOIN cart ON c.customer_id = cart.customer_id
INNER JOIN cart_items ci ON cart.cart_id = ci.cart_id
INNER JOIN products p ON ci.product_id = p.product_id
INNER JOIN brands b ON p.brand_id = b.brand_id
ORDER BY total_price DESC;


-- Query 6
-- Display complete order summary with customer, address and product details

SELECT o.order_id, o.order_date, o.order_status, c.customer_name, c.email, a.city, a.state, p.product_name, cat.category_name, oi.quantity, oi.price, pay.payment_status
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN addresses a ON o.address_id = a.address_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
INNER JOIN products p ON oi.product_id = p.product_id
INNER JOIN categories cat ON p.category_id = cat.category_id
INNER JOIN payments pay ON o.order_id = pay.order_id
ORDER BY o.order_date DESC;


-- Query 7
-- Show wishlist products with category and brand details

SELECT c.customer_name, p.product_name, p.price, cat.category_name, b.brand_name
FROM wishlist w
INNER JOIN customers c ON w.customer_id = c.customer_id
INNER JOIN products p ON w.product_id = p.product_id
INNER JOIN categories cat ON p.category_id = cat.category_id
INNER JOIN brands b ON p.brand_id = b.brand_id
ORDER BY p.price DESC;


-- Query 8
-- Find total sales amount generated by each category

SELECT cat.category_name, SUM(oi.quantity * oi.price) AS total_sales
FROM categories cat
INNER JOIN products p ON cat.category_id = p.category_id
INNER JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY cat.category_name
ORDER BY total_sales DESC;


-- Query 9
-- Find top customers based on total spending

SELECT c.customer_name, COUNT(o.order_id) AS total_orders, SUM(o.total_amount) AS total_spent
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_name
ORDER BY total_spent DESC
LIMIT 5;


-- Query 10
-- Show average rating of products with brand details

SELECT p.product_name, b.brand_name, ROUND(AVG(r.rating),2) AS average_rating, COUNT(r.review_id) AS total_reviews
FROM products p
INNER JOIN brands b ON p.brand_id = b.brand_id
INNER JOIN reviews r ON p.product_id = r.product_id
GROUP BY p.product_name, b.brand_name
ORDER BY average_rating DESC;


-- Query 11
-- Show all products with category and brand

SELECT p.product_name, p.price, cat.category_name, b.brand_name
FROM products p
INNER JOIN categories cat ON p.category_id = cat.category_id
INNER JOIN brands b ON p.brand_id = b.brand_id;


-- Query 12
-- Show customer orders with payment details

SELECT c.customer_name, o.order_id, o.order_status, o.total_amount, pay.payment_method, pay.payment_status
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN payments pay ON o.order_id = pay.order_id;


-- Query 13
-- Show all reviews with customer and product

SELECT c.customer_name, p.product_name, r.rating, r.comment
FROM reviews r
INNER JOIN customers c ON r.customer_id = c.customer_id
INNER JOIN products p ON r.product_id = p.product_id;


-- Query 14
-- Find products with stock less than 20

SELECT product_name, stock, price
FROM products
WHERE stock < 20;


-- Query 15
-- Find total number of orders by customer

SELECT c.customer_name, COUNT(o.order_id) AS total_orders
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_name
ORDER BY total_orders DESC;


-- Query 16
-- Show wishlist products with customer names

SELECT c.customer_name, p.product_name, p.price
FROM wishlist w
INNER JOIN customers c ON w.customer_id = c.customer_id
INNER JOIN products p ON w.product_id = p.product_id;


-- Query 17
-- Find total sales amount of each product

SELECT p.product_name, SUM(oi.quantity * oi.price) AS total_sales
FROM products p
INNER JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_name
ORDER BY total_sales DESC;


-- Query 18
-- Show cart products with quantity

SELECT c.customer_name, p.product_name, ci.quantity
FROM cart_items ci
INNER JOIN cart ct ON ci.cart_id = ct.cart_id
INNER JOIN customers c ON ct.customer_id = c.customer_id
INNER JOIN products p ON ci.product_id = p.product_id;


-- Query 19
-- Find average rating of each product

SELECT p.product_name, ROUND(AVG(r.rating),2) AS average_rating
FROM products p
INNER JOIN reviews r ON p.product_id = r.product_id
GROUP BY p.product_name
ORDER BY average_rating DESC;


-- Query 20
-- Show orders with address details

SELECT o.order_id, o.order_status, c.customer_name, a.city, a.state, a.country
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN addresses a ON o.address_id = a.address_id;


-- QUERY 21
-- Show products with category and stock


SELECT p.product_name, p.price, p.stock, c.category_name
FROM products p
INNER JOIN categories c
ON p.category_id = c.category_id
ORDER BY p.stock DESC;



-- QUERY 22
-- Show customer orders with payment method

SELECT c.customer_name, o.order_id, o.order_status,
o.total_amount, p.payment_method, p.payment_status
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id
INNER JOIN payments p
ON o.order_id = p.order_id;


-- QUERY 23
-- Show all products added in wishlist


SELECT c.customer_name, p.product_name, p.price
FROM wishlist w
INNER JOIN customers c
ON w.customer_id = c.customer_id
INNER JOIN products p
ON w.product_id = p.product_id
ORDER BY p.price DESC;


-- QUERY 24
-- Show cart details with total price


SELECT c.customer_name, p.product_name,
ci.quantity, p.price,
(ci.quantity * p.price) AS total_price
FROM cart_items ci
INNER JOIN cart ct
ON ci.cart_id = ct.cart_id
INNER JOIN customers c
ON ct.customer_id = c.customer_id
INNER JOIN products p
ON ci.product_id = p.product_id;


-- QUERY 25
-- Find top 5 expensive products

SELECT product_name, price, stock
FROM products
ORDER BY price DESC
LIMIT 5;

-- QUERY 26
-- Show products with reviews and ratings

SELECT p.product_name, c.customer_name,
r.rating, r.comment
FROM reviews r
INNER JOIN customers c
ON r.customer_id = c.customer_id
INNER JOIN products p
ON r.product_id = p.product_id
ORDER BY r.rating DESC;


-- QUERY 27
-- Find total orders placed by each customer

SELECT c.customer_name,
COUNT(o.order_id) AS total_orders
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_name
ORDER BY total_orders DESC;


-- QUERY 28
-- Show category wise product count


SELECT c.category_name,
COUNT(p.product_id) AS total_products
FROM categories c
INNER JOIN products p
ON c.category_id = p.category_id
GROUP BY c.category_name
ORDER BY total_products DESC;


-- QUERY 29
-- Show order details with product names

SELECT o.order_id, c.customer_name,
p.product_name, oi.quantity, oi.price
FROM orders o
INNER JOIN customers c
ON o.customer_id = c.customer_id
INNER JOIN order_items oi
ON o.order_id = oi.order_id
INNER JOIN products p
ON oi.product_id = p.product_id;

-- QUERY 30
-- Show payment details with customer names

SELECT c.customer_name, o.order_id,
p.payment_method, p.payment_status,
o.total_amount
FROM payments p
INNER JOIN orders o
ON p.order_id = o.order_id
INNER JOIN customers c
ON o.customer_id = c.customer_id;