CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

CREATE TABLE IF NOT EXISTS books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    price FLOAT NOT NULL,
    borrow_count INT DEFAULT 0,
    available_quantity INT DEFAULT 0
);

INSERT INTO books (title, author, category, price, borrow_count, available_quantity) VALUES
('Lập Trình Python Cơ Bản', 'Nguyễn Văn An', 'Công Nghệ', 120000.0, 45, 3),
('FastAPI Web Architecture', 'Trần Thị Bình', 'Công Nghệ', 250000.0, 12, 15),
('MySQL & SQLAlchemy Masterclass', 'Lê Hoàng Cường', 'Cơ Sở Dữ Liệu', 180000.0, 88, 2);
