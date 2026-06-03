from app.database.connection import get_connection


class AnalyticsService:

    @staticmethod
    def get_monthly_summary(user_id):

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

        return {
            "income": income,
            "expense": expense,
            "savings": income - expense
        }

    @staticmethod
    def category_breakdown(user_id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT category, SUM(amount) as total
            FROM transactions
            WHERE type = 'expense' AND user_id = ?
            GROUP BY category
            ORDER BY total DESC
        """, (user_id,))

        data = cursor.fetchall()
        conn.close()

        return data

    @staticmethod
    def financial_score(user_id):

        data = AnalyticsService.get_monthly_summary(user_id)

        income = data["income"]
        expense = data["expense"]

        if income == 0:
            return {"score": 0, "savings_rate": 0}

        savings_rate = ((income - expense) / income) * 100

        if savings_rate >= 50:
            score = 90
        elif savings_rate >= 30:
            score = 75
        elif savings_rate >= 10:
            score = 60
        else:
            score = 40

        return {
            "score": score,
            "savings_rate": round(savings_rate, 2)
        }