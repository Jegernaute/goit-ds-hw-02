import sqlite3

def execute_query(sql: str) -> list:
    with sqlite3.connect('task_1.db') as con:
        cur = con.cursor()
        cur.execute(sql)
        con.commit()
        return cur.fetchall()

# ------------------------------------------------------
print("1. Завдання певного користувача з ід = 5:")
sql_1= """
SELECT * FROM tasks 
WHERE user_id = 5;
"""
print( execute_query(sql_1))

# ---------------------------------------------------------

print("2. Завдання зі статусом 'new':")
sql_2 = """
SELECT * FROM tasks 
WHERE status_id = (SELECT id FROM status WHERE name = 'new');
"""
print(execute_query(sql_2))

# ---------------------------------------------------------

print("\n3. Оновлення статусу завдання ID=1 на 'in progress':")
sql_3 = """
UPDATE tasks SET status_id = (SELECT id FROM status WHERE name = 'in progress')
WHERE id = 1;
"""

# ---------------------------------------------------------

print("\n4. Користувачі без завдань:")
sql_4 = """
SELECT fullname 
FROM users 
WHERE id NOT IN (SELECT user_id FROM tasks);
"""
print(execute_query(sql_4))

# ---------------------------------------------------------

print("\n5. Додавання нового завдання:")
sql_5 = """
INSERT INTO tasks (title, description, status_id, user_id) 
VALUES ('Task 1', 'Task description 1', 1, 1);
"""


# ---------------------------------------------------------

print("\n6. Всі незавершені завдання:")
sql_6 = """
SELECT * FROM tasks 
WHERE status_id NOT IN (SELECT id FROM status WHERE name = 'completed');
"""
print(execute_query(sql_6))

# ---------------------------------------------------------

print("\n7. Видалення завдання ID=11:")
sql_7 = """
DELETE FROM tasks WHERE id = 11;
"""


# ---------------------------------------------------------

print("\n8. Пошук користувачів за email (w%@example.com):")
sql_8 = """
SELECT * FROM users
WHERE email LIKE 'w%@example.com';
"""
print(execute_query(sql_8))

# ---------------------------------------------------------

print("\n9. Оновлення імені користувача ID=1:")
sql_9 = """
UPDATE users SET fullname = 'Dryan Smith' WHERE id = 1;
"""
print(execute_query(sql_9))

# ---------------------------------------------------------

print("\n10. Кількість завдань для кожного статусу:")
sql_10 = """
SELECT COUNT(id) AS total_task, status_id FROM tasks 
WHERE status_id IN (SELECT id FROM status WHERE name IN ('new', 'in progress', 'completed'))
GROUP BY status_id;
"""
print(execute_query(sql_10))

# ---------------------------------------------------------

print("\n11. Завдання користувачів з доменом @example.com:")
sql_11 = """
SELECT t.id, t.title, t.description, t.status_id, t.user_id, u.email 
FROM tasks AS t
JOIN users AS u ON u.id = t.user_id 
WHERE u.email LIKE '%@example.com';
"""
print(execute_query(sql_11))

# ---------------------------------------------------------

print("\n12. Завдання без опису:")
sql_12 = """
SELECT * FROM tasks 
WHERE description IS NULL OR description = '';
"""
print(execute_query(sql_12))

# ---------------------------------------------------------

print("\n13. Користувачі та їхні завдання 'in progress':")
sql_13 = """
SELECT u.id, u.fullname, u.email, t.id, t.title, t.description, t.status_id  
FROM tasks AS t
JOIN users AS u ON u.id = t.user_id 
WHERE status_id = (SELECT id FROM status WHERE name = 'in progress');
"""
print(execute_query(sql_13))

# ---------------------------------------------------------

print("\n14. Користувачі та кількість їхніх завдань:")
# Примітка: Я змінив порядок таблиць на "FROM users LEFT JOIN tasks",
# щоб показати навіть тих користувачів, у яких 0 завдань.
sql_14 = """
SELECT u.fullname, u.email, COUNT(t.id) AS total_task
FROM users AS u
LEFT JOIN tasks AS t ON u.id = t.user_id 
GROUP BY u.id;
"""
print(execute_query(sql_14))