-- CREATE TABLE users (
--     id INTEGER PRIMARY KEY, 
--     name TEXT, 
--     email TEXT, 
--     age INTEGER, 
--     created_at DATETIME DEFAULT CURRENT_TIMESTAMP
--     );

-- ALTER TABLE users ADD COLUMN status TEXT;
-- ALTER TABLE users ADD COLUMN id INTEGER PRIMARY KEY; -- not allowed

-- DROP TABLE users;
-- ALTER TABLE users DROP COLUMN name;

-- INSERT INTO users( name, email, age) 
-- VALUES ('noor', 'nor11@gmail.com', 11), ('abhi', 'abhi3@gmail.com', 32), ('simran', 'sim32@gmail.com', 22);


-- SELECT * FROM users WHERE name='noor';

-- SELECT * FROM users LIMIT 3;

-- UPDATE users SET email = 'irfan11@gmail.com' WHERE id = 1;

-- DELETE FROM users WHERE id = 1;

-- CREATE TABLE posts (
--     id INTEGER PRIMARY KEY,
--     user_id INTEGER REFERENCES users(id), -- foreign key
--     title TEXT NOT NULL,
--     body TEXT NOT NULL
-- );

-- INSERT INTO posts (user_id, title, body)
-- VALUES (2, 'MY first post', 'about my self...');




-- SELECT * FROM posts
-- JOIN users ON posts.user_id = users.id;    -- Join two table



-- SELECT * FROM posts;
-- SELECT * FROM users;