-- ===========================================
-- 1. Database: SmartVoiceAssistant
-- ===========================================
CREATE DATABASE IF NOT EXISTS SmartVoiceAssistant;
USE SmartVoiceAssistant;

-- ===========================================
-- 2. Users Table
-- Stores user info and authentication
-- ===========================================
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===========================================
-- 3. Voice Commands Logs Table
-- Logs user commands, assistant responses, timestamps
-- ===========================================
CREATE TABLE IF NOT EXISTS command_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    command TEXT NOT NULL,
    response TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- ===========================================
-- 4. Reminders Table
-- Stores user reminders
-- ===========================================
CREATE TABLE IF NOT EXISTS reminders (
    reminder_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    task TEXT NOT NULL,
    remind_time DATETIME NOT NULL,
    is_done BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- ===========================================
-- 5. Frequently Asked Commands Table
-- Optional table for NLP/ML analytics
-- ===========================================
CREATE TABLE IF NOT EXISTS faq_commands (
    faq_id INT AUTO_INCREMENT PRIMARY KEY,
    command TEXT NOT NULL UNIQUE,
    intent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===========================================
-- 6. Stored Procedure: Add User
-- ===========================================
DELIMITER $$
CREATE PROCEDURE add_user(IN uname VARCHAR(50), IN uemail VARCHAR(100))
BEGIN
    IF NOT EXISTS (SELECT * FROM users WHERE username=uname OR email=uemail) THEN
        INSERT INTO users (username, email) VALUES (uname, uemail);
    END IF;
END$$
DELIMITER ;

-- ===========================================
-- 7. Stored Procedure: Log Command
-- ===========================================
DELIMITER $$
CREATE PROCEDURE log_command(
    IN uid INT, IN ucommand TEXT, IN uresponse TEXT
)
BEGIN
    INSERT INTO command_logs (user_id, command, response)
    VALUES (uid, ucommand, uresponse);
END$$
DELIMITER ;

-- ===========================================
-- 8. Stored Procedure: Add Reminder
-- ===========================================
DELIMITER $$
CREATE PROCEDURE add_reminder(
    IN uid INT, IN task TEXT, IN remind_time DATETIME
)
BEGIN
    INSERT INTO reminders (user_id, task, remind_time)
    VALUES (uid, task, remind_time);
END$$
DELIMITER ;

-- ===========================================
-- 9. Stored Procedure: Mark Reminder as Done
-- ===========================================
DELIMITER $$
CREATE PROCEDURE complete_reminder(IN rid INT)
BEGIN
    UPDATE reminders SET is_done = TRUE WHERE reminder_id = rid;
END$$
DELIMITER ;

-- ===========================================
-- 10. View: Top Commands
-- ===========================================
CREATE OR REPLACE VIEW top_commands AS
SELECT command, COUNT(*) AS usage_count
FROM command_logs
GROUP BY command
ORDER BY usage_count DESC
LIMIT 10;

-- ===========================================
-- 11. Query: Reminders Due Now
-- ===========================================
SELECT r.reminder_id, u.username, r.task
FROM reminders r
JOIN users u ON r.user_id = u.user_id
WHERE r.remind_time <= NOW() AND r.is_done = FALSE;

-- ===========================================
-- 12. Query: User Activity Summary
-- ===========================================
SELECT u.username, COUNT(c.log_id) AS commands_used
FROM users u
LEFT JOIN command_logs c ON u.user_id = c.user_id
GROUP BY u.username
ORDER BY commands_used DESC;

-- ===========================================
-- 13. NLP Integration Table (Optional)
-- ===========================================
CREATE TABLE IF NOT EXISTS nlp_features (
    feature_id INT AUTO_INCREMENT PRIMARY KEY,
    log_id INT NOT NULL,
    feature_key VARCHAR(100),
    feature_value VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (log_id) REFERENCES command_logs(log_id) ON DELETE CASCADE
);

-- ===========================================
-- 14. Example Queries for Analytics
-- ===========================================
-- Most active users
SELECT u.username, COUNT(c.log_id) AS total_commands
FROM users u
JOIN command_logs c ON u.user_id = c.user_id
GROUP BY u.username
ORDER BY total_commands DESC
LIMIT 5;

-- Most used words in commands (basic)
SELECT LOWER(SUBSTRING_INDEX(SUBSTRING_INDEX(command, ' ', n.n), ' ', -1)) AS word,
       COUNT(*) AS count
FROM command_logs
JOIN (SELECT 1 n UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4 UNION ALL SELECT 5) n
GROUP BY word
ORDER BY count DESC
LIMIT 10;

-- Pending Reminders
SELECT * FROM reminders WHERE is_done = FALSE ORDER BY remind_time ASC;
