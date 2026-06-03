from app.database.connection import get_connection


class TransactionService:

    @staticmethod
    def add_transaction(user_id, t_type, amount, category, description):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transactions
            (user_id, type, amount, category, description)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, t_type, amount, category, description))

        conn.commit()
        conn.close()

    @staticmethod
    def get_balance(user_id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT SUM(amount) FROM transactions
            WHERE user_id = ? AND type = 'income'
        """, (user_id,))
        income = cursor.fetchone()[0] or 0

        cursor.execute("""
            SELECT SUM(amount) FROM transactions
            WHERE user_id = ? AND type = 'expense'
        """, (user_id,))
        expense = cursor.fetchone()[0] or 0

        conn.close()

        return income - expense

    @staticmethod
    def get_transactions(user_id, search=""):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            SELECT * FROM transactions
            WHERE user_id = ?
        """
        params = [user_id]

        if search:
            query += " AND category LIKE ?"
            params.append(f"%{search}%")

        query += " ORDER BY date DESC"

        cursor.execute(query, params)
        rows = cursor.fetchall()

        conn.close()
        return rows