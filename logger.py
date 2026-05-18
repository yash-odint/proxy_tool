import json
from datetime import datetime
import sqlite3

class Logger:
    def __init__(self):
        self.connection_url = "./db/proxy.db"
        self.connection = self.get_connection(self.connection_url)
        self.init_db()
        
    def init_db(self):
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                       timestamp TEXT,
                       method TEXT,
                        url TEXT,
                       request_headers TEXT,
                       request_body TEXT,
                       response_code INT,
                       response_headers TEXT,
                       response_body TEXT,
                       duration_ms INT
                    );
                       """)
        self.connection.commit()

    def get_connection(self, connection_url):
        return sqlite3.connect(connection_url)

    def save_transaction(
            self, 
            method, 
            url, 
            request_headers, 
            request_body, 
            response_status, 
            response_headers, 
            response_body, 
            duration_ms
                        ):
        cursor = self.connection.cursor()
        insert_data = (datetime.now().isoformat(), method, url, json.dumps(request_headers), request_body, response_status, json.dumps(response_headers), response_body, duration_ms)
        insert_query = "INSERT INTO logs (timestamp, method, url, request_headers, request_body, response_code, response_headers, response_body, duration_ms) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)"

        cursor.execute(insert_query, insert_data)
        self.connection.commit()