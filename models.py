import sqlite3
from datetime import datetime

def create_table():
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tickets
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  subject TEXT NOT NULL,
                  notes TEXT NOT NULL,
                  status TEXT NOT NULL,
                  created_at TEXT NOT NULL)''')
    conn.commit()
    conn.close()

def add_ticket(subject, notes, status):
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    c.execute('INSERT INTO tickets (subject, notes, status, created_at) VALUES (?, ?, ?, ?)',
              (subject, notes, status, created_at))
    conn.commit()
    conn.close()

def get_all_tickets():
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('SELECT * FROM tickets')
    tickets = c.fetchall()
    conn.close()
    return tickets

def update_ticket(ticket_id, status):
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('UPDATE tickets SET status = ? WHERE id = ?', (status, ticket_id))
    conn.commit()
    conn.close()

def delete_ticket(ticket_id):
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('DELETE FROM tickets WHERE id = ?', (ticket_id,))
    conn.commit()
    conn.close()