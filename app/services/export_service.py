import csv
from app.database.connection import get_connection


class ExportService:

    @staticmethod
    def export_csv(user_id, filename="transactions.csv"):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT type, amount, category, description, date
            FROM transactions
            WHERE user_id = ?
        """, (user_id,))

        rows = cursor.fetchall()
        conn.close()

        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["Type", "Amount", "Category", "Description", "Date"])

            for r in rows:
                writer.writerow([r["type"], r["amount"], r["category"], r["description"], r["date"]])

        return filename