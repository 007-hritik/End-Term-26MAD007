CREATE TABLE books (
    book_id INT PRIMARY KEY,
    title VARCHAR(50) NOT NULL,
    genre VARCHAR(10) NOT NULL,
    price INT CHECK (price >= 0)
);

INSERT INTO books (book_id, title, genre, price) VALUES
(1, 'Python Basics', 'Tech', 450),
(2, 'Data Stories', 'Tech', 600),
(3, 'Gita Wisdom', 'Spiritual', 300),
(4, 'Mystery Lane', 'Fiction', 350),
(5, 'Space Facts', 'Science', 500),
(6, 'Cook Smart', 'Lifestyle', 250);

SELECT * FROM books;

CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    book_id INT,
    qty INT,
    sale_date DATE NOT NULL,
    city VARCHAR(10) NOT NULL,
    payment VARCHAR(10)
);

INSERT INTO sales (sale_id, book_id, qty, sale_date, city, payment) VALUES
(201, 1, 2, '2026-11-02', 'Jaipur', 'UPI'),
(202, 2, 1, '2026-11-02', 'Delhi', 'Card'),
(203, 1, 1, '2026-11-05', 'Jaipur', NULL),
(204, 4, 3, '2026-11-07', 'Mumbai', 'UPI'),
(205, 3, 2, '2026-11-08', 'Jaipur', 'Cash'),
(206, 5, 1, '2026-11-10', 'Delhi', 'UPI'),
(207, 2, 2, '2026-11-12', 'Mumbai', 'Card'),
(208, 4, 1, '2026-11-15', 'Delhi', NULL),
(209, 1, 1, '2026-11-18', 'Mumbai', 'UPI'),
(210, 5, 2, '2026-11-20', 'Jaipur', 'Card');

SELECT * FROM sales;

SELECT b.title
FROM books AS b
LEFT JOIN sales AS s ON s.book_id = b.book_id
WHERE s.sale_id IS NULL;


SELECT COALESCE(payment, 'unknown') AS payment_mode,
       COUNT(*) AS number_of_sales
FROM sales
GROUP BY COALESCE(payment, 'unknown')
ORDER BY number_of_sales DESC;