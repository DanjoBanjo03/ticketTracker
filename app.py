from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import re
from datetime import datetime


app = Flask(__name__)
from models import create_table
create_table()

@app.route('/')
def index():
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('SELECT * FROM tickets')
    tickets = c.fetchall()
    conn.close()
    return render_template('index.html', tickets=tickets)

@app.route('/add', methods=['POST'])
def add():
    subject = request.form['subject']
    if not re.fullmatch(r"\d{6}", subject):
        return "Error: Subject must be exactly 6 digits", 400
    notes = request.form['notes']
    status = request.form['status']
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('INSERT INTO tickets (subject, notes, status, created_at) VALUES (?, ?, ?, ?)',
              (subject, notes, status, created_at))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/update/<int:ticket_id>', methods=['POST'])
def update(ticket_id):
    new_status = request.form['status']
    update_ticket(ticket_id, new_status)
    return redirect(url_for('index'))

@app.route('/delete/<int:ticket_id>', methods=['POST'])
def delete(ticket_id):
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('DELETE FROM tickets WHERE id = ?', (ticket_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

def update_ticket(ticket_id, status):
    conn = sqlite3.connect('tickets.db')
    c = conn.cursor()
    c.execute('UPDATE tickets SET status = ? WHERE id = ?', (status, ticket_id))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    app.run(debug=True)