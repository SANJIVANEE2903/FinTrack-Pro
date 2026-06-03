class Transaction:
    def __init__(self, user_id, type, amount, category, description):
        self.user_id = user_id
        self.type = type
        self.amount = amount
        self.category = category
        self.description = description