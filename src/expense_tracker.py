from datetime import datetime, timezone

VALID_CATEGORIES = ['food', 'transport', 'entertainment', 'utilities', 'health', 'other']


class ExpenseTracker:
    def __init__(self):
        self._transactions = []
        self._next_id = 1

        # ------------------------------------------------------------------
    # Validation helpers — called early in every public method
    # ------------------------------------------------------------------

    def _validate_amount(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise ValueError(f"amount must be a number, got {type(amount).__name__!r}")
        if amount <= 0:
            raise ValueError(f"amount must be positive, got {amount}")

    def _validate_string(self, value, field_name):
        if not isinstance(value, str):
            raise ValueError(f"{field_name} must be a string, got {type(value).__name__!r}")
        if not value.strip():
            raise ValueError(f"{field_name} must not be empty or whitespace-only")

    def _make_transaction(self, **fields):
        transaction = {'id': self._next_id, **fields, 'created_at': datetime.now(timezone.utc)}
        self._next_id += 1
        return transaction

    def add_expense(self, amount, category, description):
        self._validate_amount(amount)
        if not isinstance(category, str) or category not in VALID_CATEGORIES:
            raise ValueError(
                f"category must be one of {VALID_CATEGORIES}, got {category!r}"
            )
        self._validate_string(description, 'description')
        self._transactions.append(
            self._make_transaction(
                type='expense',
                amount=float(amount),
                category=category,
                description=description,
            )
        )

    def add_income(self, amount, source, description):
        self._validate_amount(amount)
        self._validate_string(source, 'source')
        self._validate_string(description, 'description')
        self._transactions.append(
            self._make_transaction(
                type='income',
                amount=float(amount),
                source=source,
                description=description,
            )
        )

    def get_balance(self):
        if not self._transactions:
            return 0
        income = sum(t['amount'] for t in self._transactions if t['type'] == 'income')
        expenses = sum(t['amount'] for t in self._transactions if t['type'] == 'expense')
        return income - expenses

    def get_transactions(self, type=None):
        if type is not None and type not in ('expense', 'income'):
            raise ValueError(
                f"type must be 'expense', 'income', or None, got {type!r}"
            )
        if type is None:
            return list(self._transactions)
        return [t for t in self._transactions if t['type'] == type]

    def get_summary(self):
        total_income = sum(t['amount'] for t in self._transactions if t['type'] == 'income')
        total_expenses = sum(t['amount'] for t in self._transactions if t['type'] == 'expense')
        expenses_by_category = {}
        for t in self._transactions:
            if t['type'] == 'expense':
                cat = t['category']
                expenses_by_category[cat] = expenses_by_category.get(cat, 0) + t['amount']
        return {
            'total_income': total_income,
            'total_expenses': total_expenses,
            'balance': total_income - total_expenses,
            'expenses_by_category': expenses_by_category,
        }