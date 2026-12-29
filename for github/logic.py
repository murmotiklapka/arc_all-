from config import DATABASE
import sqlite3

class DatabaseManager:
    def __init__(self, database):
        self.database = database

    def get_all_items(self, value, column):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT name FROM Items WHERE {column} = ?", (value,))
            result = cursor.fetchall()
            return result

    def get_all_arcs(self):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM ARCs")
            result = cursor.fetchall()
            return result

    def get_all_categories(self):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute("SELECT category_name FROM Items_Categories")
            return [row[0] for row in cursor.fetchall()]

    def get_all_rarities(self):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute("SELECT rarity_name FROM Items_Rarity")
            return [row[0] for row in cursor.fetchall()]

    def get_items_by_2_collums(self, collum_1, collum_2, value1, value2):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT name FROM Items WHERE {collum_1} = ? AND {collum_2} = ?", (value1, value2))
            result = cursor.fetchall()
            return result

    def get_value_by_name(self, name, column):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT {column} FROM Items WHERE name LIKE ?", (f"%{name}%",))
            return [row[0] for row in cursor.fetchall()]

    def get_value_by_name_column(self, name, column):
        conn = sqlite3.connect(self.database)
        with conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT {column} FROM ARCs WHERE name LIKE ?", (f"%{name}%",))
            return [row[0] for row in cursor.fetchall()]
        
if __name__ == "__main__":
    db_manager = DatabaseManager(DATABASE)
