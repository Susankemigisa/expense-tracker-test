from datetime import datetime, timezone

VALID_CATEGORIES = ['food', 'transport', 'entertainment', 'utilities', 'health', 'other']


class ExpenseTracker:
    def __init__(self):
        self._transactions = []
        self._next_id = 1

    def add_expense(self, amount, category, description):
        pass

    def add_income(self, amount, source, description):
        pass

    def get_balance(self):
        pass

    def get_transactions(self, type=None):
        pass

    def get_summary(self):
        pass