import mysql.connector

class DBUtils:
    def __init__(self, host="localhost", user="root", password="yourpassword", database="orangehrm"):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor(dictionary=True)

    def fetch_employee(self, first_name, last_name):
        query = "SELECT * FROM hs_hr_employee WHERE emp_firstname=%s AND emp_lastname=%s"
        self.cursor.execute(query, (first_name, last_name))
        return self.cursor.fetchone()

    def close(self):
        self.cursor.close()
        self.conn.close()
