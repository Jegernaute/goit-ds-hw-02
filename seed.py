import faker
from random import randint, choice
import sqlite3


NUMBER_USERS = 5
possible_statuses =['new', 'in progress', 'completed']
NUMBER_TASKS = 10

def generate_fake_data(number_users, possible_statuses, number_tasks) -> tuple:
    fake_users = []
    fake_statuses = []
    fake_tasks = []



    fake_data = faker.Faker()

    for _ in range(number_users):
        fake_users.append((fake_data.name(),fake_data.email()))

    for status in possible_statuses:
        fake_statuses.append((status,))

    for _ in range(number_tasks):
        title = fake_data.sentence(nb_words=6)
        description = fake_data.text()
        status_id = randint(1,len(possible_statuses))
        user_id = randint(1, number_users)
        fake_tasks.append((title, description, status_id, user_id))

    return fake_users, fake_statuses, fake_tasks

def insert_dat_to_db(users, statuses, tasks) -> None:
    with sqlite3.connect('task_1.db') as con:
        cur = con.cursor()

        sql_to_users = """INSERT INTO users(fullname, email) 
                               VALUES (?, ?)"""
        cur.executemany(sql_to_users, users)

        sql_to_statuses = """INSERT INTO status(name) 
                               VALUES (?)"""
        cur.executemany(sql_to_statuses, statuses)

        sql_to_tasks = """INSERT INTO tasks(title, description, status_id, user_id) 
                                       VALUES (?,?,?,?)"""
        cur.executemany(sql_to_tasks, tasks)

        con.commit()

if __name__ == "__main__":
    users, statuses, tasks = generate_fake_data(NUMBER_USERS, possible_statuses, NUMBER_TASKS)
    insert_dat_to_db(users, statuses, tasks)





