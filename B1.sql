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

SELECT genre, SUM(price) AS total_revenue
FROM books
GROUP BY genre
HAVING SUM(price) > 1000
ORDER BY total_revenue DESC;

