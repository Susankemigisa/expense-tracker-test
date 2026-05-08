import pytest
from src.expense_tracker import ExpenseTracker, VALID_CATEGORIES

# ---------------------------------------------------------------------------
# Pre-written tests — these must all pass with your implementation
# ---------------------------------------------------------------------------

class TestProvidedTests:
    def setup_method(self):
        self.tracker = ExpenseTracker()

    def test_balance_is_zero_with_no_transactions(self):
        assert self.tracker.get_balance() == 0

    def test_adds_expense_and_reflects_in_balance(self):
        self.tracker.add_expense(50, 'food', 'Lunch')
        assert self.tracker.get_balance() == -50

    def test_adds_income_and_reflects_in_balance(self):
        self.tracker.add_income(1000, 'salary', 'Monthly salary')
        assert self.tracker.get_balance() == 1000

    def test_balance_correct_with_mixed_transactions(self):
        self.tracker.add_income(2000, 'salary', 'Monthly salary')
        self.tracker.add_expense(300, 'utilities', 'Electricity bill')
        self.tracker.add_expense(80, 'food', 'Groceries')
        assert self.tracker.get_balance() == 1620

    def test_get_transactions_returns_all(self):
        self.tracker.add_income(500, 'freelance', 'Website project')
        self.tracker.add_expense(30, 'transport', 'Bus pass')
        assert len(self.tracker.get_transactions()) == 2

    def test_get_transactions_filters_by_expense_type(self):
        self.tracker.add_income(500, 'freelance', 'Website project')
        self.tracker.add_expense(30, 'transport', 'Bus pass')
        expenses = self.tracker.get_transactions('expense')
        assert len(expenses) == 1
        assert expenses[0]['type'] == 'expense'

    def test_get_summary_returns_correct_totals(self):
        self.tracker.add_income(1000, 'salary', 'Monthly salary')
        self.tracker.add_expense(200, 'food', 'Groceries')
        self.tracker.add_expense(100, 'transport', 'Monthly pass')
        summary = self.tracker.get_summary()
        assert summary['total_income'] == 1000
        assert summary['total_expenses'] == 300
        assert summary['balance'] == 700

    def test_get_summary_groups_expenses_by_category(self):
        self.tracker.add_expense(50, 'food', 'Lunch')
        self.tracker.add_expense(30, 'food', 'Dinner')
        self.tracker.add_expense(20, 'transport', 'Taxi')
        by_cat = self.tracker.get_summary()['expenses_by_category']
        assert by_cat['food'] == 80
        assert by_cat['transport'] == 20

    def test_raises_for_negative_amount(self):
        with pytest.raises(ValueError):
            self.tracker.add_expense(-10, 'food', 'Lunch')

    def test_raises_for_zero_amount(self):
        with pytest.raises(ValueError):
            self.tracker.add_expense(0, 'food', 'Lunch')

    def test_raises_for_non_numeric_amount(self):
        with pytest.raises((ValueError, TypeError)):
            self.tracker.add_expense('free', 'food', 'Lunch')

    def test_raises_for_invalid_category(self):
        with pytest.raises(ValueError):
            self.tracker.add_expense(10, 'vacation', 'Hotel')

    def test_raises_for_empty_description(self):
        with pytest.raises(ValueError):
            self.tracker.add_expense(10, 'food', '')

    def test_raises_for_whitespace_only_description(self):
        with pytest.raises(ValueError):
            self.tracker.add_expense(10, 'food', '   ')

    def test_raises_for_unknown_type_in_get_transactions(self):
        with pytest.raises(ValueError):
            self.tracker.get_transactions('salary')

    def test_each_transaction_gets_unique_id(self):
        self.tracker.add_expense(10, 'food', 'Coffee')
        self.tracker.add_expense(20, 'food', 'Lunch')
        t1, t2 = self.tracker.get_transactions()
        assert t1['id'] != t2['id']


# ---------------------------------------------------------------------------
# Your tests — add at least 5 tests below
# ---------------------------------------------------------------------------

class TestMyTests:
    def setup_method(self):
        self.tracker = ExpenseTracker()

    # TODO: write your tests here
    # Think about cases like:
    #  - What happens with decimal amounts (e.g. 9.99)?
    #  - What does get_summary look like when there are no transactions?
    #  - What if None is passed as an argument?
    #  - Are transactions returned in the order they were added?
    #  - Does filtering by 'income' only return income transactions?


# ---------------------------------------------------------------------------
# Additional tests
# ---------------------------------------------------------------------------

class TestMyTests:
    def setup_method(self):
        self.tracker = ExpenseTracker()

    def test_decimal_amounts_are_handled_correctly(self):
        """Floating-point amounts should work and balance correctly."""
        self.tracker.add_income(100.50, 'freelance', 'Design work')
        self.tracker.add_expense(9.99, 'food', 'Coffee')
        assert round(self.tracker.get_balance(), 2) == 90.51

    def test_summary_is_zeroed_with_no_transactions(self):
        """get_summary on an empty tracker should return all zeros and no categories."""
        summary = self.tracker.get_summary()
        assert summary['total_income'] == 0
        assert summary['total_expenses'] == 0
        assert summary['balance'] == 0
        assert summary['expenses_by_category'] == {}

    def test_none_passed_as_amount_raises_value_error(self):
        """None is not a number and must be rejected."""
        with pytest.raises((ValueError, TypeError)):
            self.tracker.add_expense(None, 'food', 'Lunch')

    def test_none_passed_as_source_raises_value_error(self):
        with pytest.raises(ValueError):
            self.tracker.add_income(100, None, 'Some income')

    def test_transactions_are_returned_in_insertion_order(self):
        """get_transactions should preserve the order items were added."""
        self.tracker.add_expense(10, 'food', 'Coffee')
        self.tracker.add_income(200, 'salary', 'Payday')
        self.tracker.add_expense(5, 'transport', 'Bus')
        txns = self.tracker.get_transactions()
        assert [t['type'] for t in txns] == ['expense', 'income', 'expense']

    def test_filter_by_income_returns_only_income(self):
        """Filtering by 'income' must exclude all expenses."""
        self.tracker.add_income(500, 'salary', 'Monthly')
        self.tracker.add_expense(50, 'food', 'Dinner')
        self.tracker.add_income(100, 'freelance', 'Side job')
        incomes = self.tracker.get_transactions('income')
        assert len(incomes) == 2
        assert all(t['type'] == 'income' for t in incomes)

    def test_expenses_by_category_excludes_unused_categories(self):
        """Only categories with actual expenses should appear in the summary."""
        self.tracker.add_expense(40, 'health', 'Gym')
        by_cat = self.tracker.get_summary()['expenses_by_category']
        assert set(by_cat.keys()) == {'health'}

    def test_transaction_has_required_fields(self):
        """Every transaction must carry id, type, amount, description, created_at."""
        self.tracker.add_expense(15, 'other', 'Misc')
        t = self.tracker.get_transactions()[0]
        for field in ('id', 'type', 'amount', 'description', 'created_at'):
            assert field in t, f"Missing field: {field}"

    def test_ids_are_sequential_and_start_at_one(self):
        self.tracker.add_expense(10, 'food', 'Snack')
        self.tracker.add_income(50, 'salary', 'Pay')
        self.tracker.add_expense(5, 'transport', 'Bus')
        ids = [t['id'] for t in self.tracker.get_transactions()]
        assert ids == [1, 2, 3]

    def test_boolean_amount_is_rejected(self):
        """bool is a subclass of int in Python; True == 1 but it should still be rejected."""
        with pytest.raises((ValueError, TypeError)):
            self.tracker.add_expense(True, 'food', 'Trick')