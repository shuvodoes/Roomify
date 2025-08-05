import sqlite3

DB_NAME = 'roommatch_users.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            university TEXT NOT NULL,
            major TEXT NOT NULL,
            year_of_study TEXT NOT NULL,
            lifestyle TEXT NOT NULL,
            budget INTEGER NOT NULL,
            role TEXT NOT NULL,
            agreed_terms INTEGER NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def add_user(fullname, email, password, university, major, year_of_study, lifestyle, budget, role, agreed_terms):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT INTO users (fullname, email, password, university, major, year_of_study, lifestyle, budget, role, agreed_terms)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (fullname, email, password, university, major, year_of_study, ','.join(lifestyle), budget, role, int(agreed_terms)))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print('Database initialized.')